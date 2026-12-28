"""Offline checks for the public register. Requires Python 3.9+."""

import argparse
from collections import Counter
from datetime import date, datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
ID = r"MR-[0-9]{4,}"
LINK = re.compile(r"\]\(([^)]+)\)")


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding="utf-8")


def check_record(folder, index):
    key = folder.name
    data = json.loads(read(folder / "evidence.json"))
    page = read(folder / "README.md")
    check(re.fullmatch(ID, key) and data["id"] == key, f"{key}: ID mismatch")
    check(index.count(f"[{key}](results/{key}/README.md)") == 1, f"{key}: index")
    version = data["version"]
    check(type(version) is int and version > 0, f"{key}: version")
    date.fromisoformat(data["recorded_on"])
    for field in ("subject", "contributor", "decision"):
        check(data[field].strip(), f"{key}: empty {field}")
    for heading in ("成果声明", "Statement", "核验路径", "问题出处", "版本与更正"):
        check(f"\n## {heading}" in page, f"{key}: missing {heading}")
    history = page.split("\n## 版本与更正", 1)[1]
    tags = re.findall(rf"\b{key}-v([0-9]+)\b", history)
    check(set(map(int, tags)) == set(range(1, version + 1)), f"{key}: revision history")
    check(data["sources"], f"{key}: missing sources")
    for url in data["sources"].values():
        check(url.startswith("https://") and url in LINK.findall(page), f"{key}: {url}")
    if "goldbach" in data:
        g = data["goldbach"]
        links = data["sources"]
        stamp = datetime.fromtimestamp(g["verified_at_unix"], tz=timezone.utc)
        check(stamp.strftime("%Y-%m-%dT%H:%M:%SZ") == data["verified_at"], f"{key}: UTC")
        check(stamp.strftime("%Y-%m-%d %H:%M:%S UTC") in page, f"{key}: displayed time")
        check(links["task"].endswith("=" + g["task_id"]), f"{key}: task")
        check(links["verification"].endswith("/" + g["task_id"]), f"{key}: verdict")
        check(re.fullmatch(r"\w+(\.\w+)+", g["module"]), f"{key}: module")
        for field in ("statement_utf8_sha256", "entry_sha256", "manifest_sha256"):
            check(re.fullmatch("[a-f0-9]{64}", g[field]), f"{key}: {field}")
        for field in ("commit", "theorem", "manifest", "origin"):
            check(re.search(r"/(commit|blob)/[a-f0-9]{40}(/|$)", links[field]),
                  f"{key}: unpinned {field}")
        prefix = links["commit"].replace("/commit/", "/blob/") + "/"
        entry = "lean/" + g["module"].replace(".", "/") + ".lean"
        check(links["theorem"].split("#")[0] == prefix + entry, f"{key}: entry")
    return data


def compare(data, tree, manifest, task):
    g = data["goldbach"]
    raw = Path(manifest).read_bytes()
    check(sha256(raw).hexdigest() == g["manifest_sha256"], "manifest digest")
    doc = json.loads(raw)
    check(doc["task_id"] == g["task_id"] and doc["claim"] == g["kind"], "task or claim")
    check(doc["statement_utf8_sha256"] == g["statement_utf8_sha256"], "statement digest")
    if task:
        obj = json.loads(read(task))
        digest = sha256(obj["statement"].encode("utf-8")).hexdigest()
        check(obj["id"] == g["task_id"] and digest == g["statement_utf8_sha256"],
              "task statement mismatch")
    folder = Path(tree) / "lean" / g["module"].replace(".", "/")
    entry = folder.with_suffix(".lean")
    check(sha256(entry.read_bytes()).hexdigest() == g["entry_sha256"], "entry digest")
    expected = Counter((f["bytes"], f["sha256"]) for f in doc["files"])
    actual = Counter()
    for path in [entry, *folder.rglob("*.lean")]:
        raw = path.read_bytes()
        actual[len(raw), sha256(raw).hexdigest()] += 1
    check(sum(actual.values()) == g["lean_files"] and actual == expected, "Lean files mismatch")
    print(f"OK: {g['lean_files']} Lean files match the pinned manifest")


def github_bytes(url):
    """Read only public, pinned files or public JSON. Ignore local curl settings."""
    check(re.fullmatch(r"https://(?:raw\.githubusercontent\.com|api\.github\.com)/[\w./-]+",
                       url), "unexpected GitHub URL")
    cmd = ["curl", "-q", "-fsS", "--max-time", "30", "--retry", "1", url]
    result = subprocess.run(cmd, stdout=subprocess.PIPE)
    check(result.returncode == 0, f"cannot read {url}")
    return result.stdout


def check_attribution(folder, data, online):
    record = data["attribution"]
    doc = read(folder / "TIMELINE.md")
    quote, = re.findall(r"^> (.+)$", doc, re.M)
    rows = []
    day = ""
    for line in doc.splitlines():
        if re.fullmatch(r"### \d{4}-\d\d-\d\d UTC", line):
            day = line[4:14]
        if re.match(r"^\| \d\d:", line):
            time = line.split("|")[1].strip()
            link, = LINK.findall(line)
            rows.append((f"{day}T{time}Z", link))
    events = record["events"]
    check(rows == [(e["at"], e["source"]) for e in events], "timeline mismatch")
    times = [datetime.fromisoformat(t.replace("Z", "+00:00")) for t, _ in rows]
    check(all(x < y for x, y in zip(times, times[1:])), "chronological order")
    index = {e["event"]: e["at"] for e in events}
    check(len(index) == len(events), "duplicate event")
    check(index["goldbach_verified"] == data["verified_at"] and
          index["correction_pr_merged"] == record["merged_at"] and
          index["hexagon_v1_published"] == data["preprint"]["published_at"], "event dates")
    files = {x["role"]: x for x in record["files"]}
    check(len(files) == 6 and len(record["github_bodies"]) == 3, "attribution inventory")
    for role, info in files.items():
        check(re.search(r"/[0-9a-f]{40}/", info["url"]), f"unpinned file {role}")
        if role.startswith("davis-"):
            check(record["merge_commit"] in info["url"], "correction revision")
        if role.startswith("manuscript-"):
            path = info["url"].rsplit("/", 1)[1]
            row, = [line for line in doc.splitlines() if line.startswith(f"| `{role}` |")]
            check(f"/{path}) | {info['bytes']} | `{info['sha256']}` |" in row,
                  f"{role} differs from evidence data")
    print(f"OK: {len(events)} timeline entries and manuscript table")
    if not online:
        return

    raw = {}
    for role, info in files.items():
        content = github_bytes(info["url"])
        check(len(content) == info["bytes"] and sha256(content).hexdigest() == info["sha256"],
              f"{role} file mismatch")
        raw[role] = content
    manifest = json.loads(raw["manifest"])
    check(manifest["task_id"] == data["goldbach"]["task_id"] and
          manifest["statement_utf8_sha256"] == data["goldbach"]["statement_utf8_sha256"],
          "v1 task mismatch")
    check(len(manifest["files"]) == 3, "v1 manuscript count")
    for number, row in enumerate(manifest["files"], 1):
        check(row["alias"] == f"manuscript-{number:03d}", "unexpected manuscript alias")
        info = files[row["alias"]]
        check(all(info[k] == row[k] for k in ("bytes", "sha256")), "v1 digest mismatch")
    check(quote.encode() in raw["davis-sources"], "quote absent from the merge")
    print("OK: three v1 manuscripts, original manifest and two pinned attribution files")
    for item in record["github_bodies"]:
        obj = json.loads(github_bytes(item["url"]))
        body = obj["body"].encode("utf-8")
        check(obj["user"]["login"] == item["login"] and obj["created_at"] == item["created_at"],
              f"author or time mismatch at {item['url']}")
        check(sha256(body).hexdigest() == item["body_sha256"],
              f"live text changed at {item['url']}. Compare the pinned attribution files.")
        if item["role"] in ("statement", "correction"):
            check(quote.encode() in body, "quote absent from comment or PR")
        if item["role"] == "correction":
            check(obj["merged_at"] == record["merged_at"] and
                  obj["merge_commit_sha"] == record["merge_commit"], "merge mismatch")
    print("OK: two public comments and attribution PR, including the merge revision")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", nargs=3, metavar=("ID", "SOURCE_ROOT", "MANIFEST"))
    parser.add_argument("--task", type=Path, help="optional public task JSON for --compare")
    parser.add_argument("--attribution", action="store_true",
                        help="use curl to compare public GitHub files and attribution texts")
    args = parser.parse_args()
    if args.task and not args.compare:
        parser.error("--task requires --compare")
    index = read(ROOT / "README.md")
    folders = [p for p in (ROOT / "results").iterdir() if p.is_dir()]
    check(folders, "empty register")
    records = {p.name: check_record(p, index) for p in folders}
    for folder in folders:
        if "attribution" in records[folder.name]:
            check_attribution(folder, records[folder.name], args.attribution)
    for path in [ROOT / "README.md", ROOT / "TEMPLATE.md", *ROOT.glob("results/*/*.md")]:
        prose = re.sub(r"^```.*?^```$", "", read(path), flags=re.M | re.S)
        for url in LINK.findall(prose):
            if not url.startswith("https://"):
                target = (path.parent / url.split("#")[0]).resolve()
                check(target.is_relative_to(ROOT) and target.is_file(), f"{path.name}: {url}")
    print(f"OK: {len(records)} record(s) and local links")
    if args.compare:
        key, tree, manifest = args.compare
        compare(records[key], tree, manifest, args.task)


if __name__ == "__main__":
    try:
        main()
    except (KeyError, TypeError, ValueError, OSError) as error:
        raise SystemExit(f"Check failed: {error}") from error
