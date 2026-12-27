"""Offline checks for the public register. Requires Python 3.9+."""

import argparse
from collections import Counter
from datetime import date, datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re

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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", nargs=3, metavar=("ID", "SOURCE_ROOT", "MANIFEST"))
    parser.add_argument("--task", type=Path, help="optional public task JSON for --compare")
    args = parser.parse_args()
    if args.task and not args.compare:
        parser.error("--task requires --compare")
    index = read(ROOT / "README.md")
    folders = [p for p in (ROOT / "results").iterdir() if p.is_dir()]
    check(folders, "empty register")
    records = {p.name: check_record(p, index) for p in folders}
    for path in [ROOT / "README.md", ROOT / "TEMPLATE.md", *ROOT.glob("results/*/README.md")]:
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
