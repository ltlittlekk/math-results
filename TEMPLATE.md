# 登记与更正 · Adding and correcting a record

1. 顺序分配未用过的 `MR-NNNN` 编号。在 `results/MR-NNNN/` 下建 `README.md` 和 `evidence.json`，在[总目录](README.md)增加一行。
   Assign the next unused ID. Add both files in the record directory and link the statement from the index.
2. 只登记能公开核实的结论。明确量词、条件、署名及工具。把实时裁决与固定提交分开，时间用 UTC。
   State the exact claim, assumptions, credit and tools. Separate live decisions from pinned sources. Use UTC throughout.
3. 更正时保留编号，提升版本号，注明旧说法、依据与影响。撤回时在目录及条目开头标注，保留历史。每版使用新标签 `MR-NNNN-vN`。
   Keep the ID and increment the version. Explain the previous wording, evidence and effect. Mark withdrawals in both the index and the entry. Preserve earlier tags.

## 声明模板 · README.md

```markdown
# MR-NNNN · 问题名称 / Problem title

[目录 · Index](../../README.md) · [数据 · Evidence](evidence.json) · MR-NNNN-v1

## 成果声明
原问题、精确结论、条件与范围。

## Statement
Question, precise result, assumptions and scope.

## 核验路径 · Verification
核验方、结论、日期、署名、工具及公开来源。
Verifier, decision, date, credit, tools and public links.

## 问题出处 · Provenance
书目与题面版本。References and statement version.

## 版本与更正 · Revision history
- YYYY-MM-DD · MR-NNNN-v1 · 首次登记。Initial record.
```

## 数据模板 · evidence.json

```json
{
  "id": "MR-NNNN",
  "version": 1,
  "recorded_on": "YYYY-MM-DD",
  "subject": "Problem title",
  "contributor": "@handle",
  "decision": "Publicly documented outcome",
  "sources": {
    "statement": "https://example.org/statement",
    "evidence": "https://example.org/evidence"
  }
}
```

把 `sources` 内的链接逐项写入声明。平台专有字段可另加，示例见 [MR-0001](results/MR-0001/evidence.json)。

Include each source link in the statement. Add platform-specific fields when useful, as in [MR-0001](results/MR-0001/evidence.json).

## 本地检查 · Local checks

在仓库根目录用 Python 3.9 或更高版本运行。默认离线检查编号、索引、版本、证据字段及相对链接。

Run from the repository root with Python 3.9 or later. This offline check covers IDs, index entries, versions, evidence fields and relative links.

```sh
python tools/check.py
```

要复核 [MR-0001](results/MR-0001/README.md)，取声明中固定提交的源码目录和 v3 清单原件，保留原始字节和换行。第一个路径下应有 `lean/`。可选的最后一个文件是 Goldbach 题面接口的 JSON 响应。

To reproduce the file comparison, use the pinned source tree containing `lean/` and the raw v3 manifest. Preserve original bytes and line endings. Optionally supply the public Goldbach task JSON to check the exact UTF-8 statement.

```sh
python tools/check.py --compare MR-0001 path/to/goldbach-proofs path/to/EVIDENCE-v3.json --task path/to/task.json
```

这个命令核对清单、主文件及同名目录下全部 Lean 文件的大小与摘要。它不运行 Lean。
This checks the manifest, entry file and all Lean files in the matching module directory by size and digest. It does not run Lean.

若登记了[手稿归属](results/MR-0001/TIMELINE.md)，默认检查还会比对时间表和原稿摘要表。安装 curl 后，用 `python tools/check.py --attribution` 联网读取公开的 GitHub 文件、评论及 PR 正文。检查无需登录。评论可编辑，后续变更应对照当时合并的文件查明。

For entries with [attribution evidence](results/MR-0001/TIMELINE.md), the offline check also compares the timeline and digest table with the data file. Use `python tools/check.py --attribution` with curl to compare public files, comments and the PR body without authentication. If a live body changes, consult the pinned files at the merge revision.
