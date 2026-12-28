# MR-0001 · 手稿归属与公开时间线
## Manuscript attribution and publication timeline

[成果声明 · Statement](README.md) · [证据数据 · Evidence](evidence.json) · [首版登记 · First record](https://github.com/ltlittlekk/math-results/tree/MR-0001-v1) · `MR-0001-v2`

**二次反例手稿先留证，三次反例证明先公开。** 2026 年 12 月 27 日，ltlittlekk 在 02:53 UTC 公布了三份手稿的 SHA-256 摘要。Davis 与 OpenAI Codex 的独立三次构造至迟在 06:46 已可阅读。09:07 公开的二次手稿全部匹配早先的摘要。Davis 在 [Issue #3153](https://github.com/1337isnot1337/solved-conjectures/issues/3153#issuecomment-8121765473) 说明了比对结果，并通过 [PR #3409](https://github.com/1337isnot1337/solved-conjectures/pull/3409) 将更正写入成果目录。

**The quadratic manuscripts have the earlier digest record. The cubic draft was publicly readable first.** On 27 December 2026, ltlittlekk released three manuscripts at 09:07 UTC. All three match the digests posted at 02:53. Cinna Davis and OpenAI Codex developed their cubic construction independently and made a complete draft available by 06:46. Davis recorded the comparison in the issue and incorporated it into the catalogue.

> The earlier digests document a quadratic refutation manuscript predating our draft. We make no claim of priority for the disproof.

— Cinna Davis ([@1337isnot1337](https://github.com/1337isnot1337)), [归属更新 · Attribution update](https://github.com/1337isnot1337/solved-conjectures/issues/3153#issuecomment-8121765473) · [合并版本原文 · Pinned text, line 29](https://github.com/1337isnot1337/solved-conjectures/blob/131e3caefbca8f15fecb9089609c9582b7f8ab48/results/mendes-france-pisot-cantor/SOURCES.md#L29)

该声明确认二次反例手稿早于Davis 与 OpenAI Codex 的草稿。Davis 与 OpenAI Codex 未主张该反驳的优先权。摘要可核对稿件是否相同，数学正确性须另行检验。上述记录只比较这两项工作的时间。

The comparison concerns the two drafts. The digests establish file identity. They do not establish correctness or worldwide priority. The [merged result page](https://github.com/1337isnot1337/solved-conjectures/blob/131e3caefbca8f15fecb9089609c9582b7f8ab48/results/mendes-france-pisot-cantor/README.md#L31) and [source comparison](https://github.com/1337isnot1337/solved-conjectures/blob/131e3caefbca8f15fecb9089609c9582b7f8ab48/results/mendes-france-pisot-cantor/SOURCES.md#L19-L31) preserve the distinction between the two constructions.

## 时间线 · Chronology

下表用 UTC。Git 提交时间、GitHub 推送时间和 PR 合并时间分别列出。推送依据[单题库活动](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/activity)和[成果库活动](https://github.com/ltlittlekk/math-results/activity)。[数据文件](evidence.json)保存活动编号、时间及对应版本。

All times are UTC. A commit can predate its push or the merge event recorded by GitHub. The data file preserves the activity IDs and timestamps. The comment’s creation time applies to the thread entry. Its current wording includes later edits.

### 2026-12-27 UTC

| UTC | 记录 · Record | 事件 | Event |
| --- | --- | --- | --- |
| 02:53:24 | [01baf67f](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/commit/01baf67f97d6fab96a307727235969e17954a547) | 单题库 v1 提交含说明和三份原稿的 SHA-256 摘要。 | The first commit contains a notice and three manuscript digests. |
| 02:53:48 | [v1](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/blob/01baf67f97d6fab96a307727235969e17954a547/EVIDENCE-v1.json) | 首次推送公开了说明和哈希，原稿仍未公开。 | GitHub records the first push. The texts are still private. |
| 06:33:22 | [#3153](https://github.com/1337isnot1337/solved-conjectures/issues/3153) | Davis 开题，说明已查到较早的摘要记录。 | Davis opens the issue and notes the earlier digest record. |
| 06:45:44 | [28e9f05](https://github.com/1337isnot1337/solved-conjectures/commit/28e9f05eb06fd51b41ac1d9174141e5b8017a011) | 三次反例草稿的四份文件提交。 | The cubic draft is committed in four files. |
| 06:46:18 | [草稿 · Draft](https://github.com/1337isnot1337/solved-conjectures/issues/3153#issuecomment-8114150314) | 至迟此时，完整的三次候选证明已可读取。 | The complete cubic draft is publicly readable by this time. |
| 06:53:05 | [复核 · Review](https://github.com/1337isnot1337/solved-conjectures/issues/3153#issuecomment-8114261980) | Davis 报告内部通读结果。 | Davis reports the internal review. |
| 06:55:34 | [#3166](https://github.com/1337isnot1337/solved-conjectures/pull/3166) | 三次构造进入发布流程。 | The publication PR opens. |
| 07:00:15 | [f4823b3](https://github.com/1337isnot1337/solved-conjectures/commit/f4823b379b38478542517884541b4f6407f671ba) | 三次构造的合并提交时间。 | Git records the merge commit for the cubic construction. |
| 07:00:16 | [#3166](https://github.com/1337isnot1337/solved-conjectures/pull/3166) | GitHub 记录 PR 合并。 | GitHub records the merge in the PR’s `merged_at` field. |
| 07:11:19 | [网站 · Site](https://github.com/1337isnot1337/solved-conjectures/issues/3153#issuecomment-8114566972) | Davis 确认三次证明网页已上线。 | Davis reports that the proof pages are live. |
| 07:41:25 | [v2](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/blob/ce2efce77d291c02fdb6b64b0764885ce944ed07/EVIDENCE-v2.json) | 发布 Lean 反驳文件的摘要，待核验。 | The Lean file digests are posted before verification. |
| 08:02:06 | [v3](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/blob/91aeb19aca4cdb680d8f24cf9066b9de5a4fa4ae/EVIDENCE-v3.json) | 调整署名位置后发布新版摘要。 | An updated manifest records the relocation of credit notices. |
| 08:40:02 | [Goldbach](https://www.goldbach.tech/api/v1/tasks/L-book-problems-book-152-problem-10-61) | 平台验收对 10.61 全称命题的 Lean 反驳。 | Goldbach verifies the Lean refutation of Problem 10.61. |
| 08:44:29 | [5416217](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/54162174da76d7c8eb5545c8cae47d3e819a8598) | 官方源码提交收录 106 份 Lean 文件。 | The official commit contains 106 Lean files. |
| 08:58:57 | [MR-0001-v1](https://github.com/ltlittlekk/math-results/tree/MR-0001-v1) | 成果总库首次公开登记。 | The public register records the result. |
| 09:07:39 | [2e2f71b](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/commit/2e2f71b229980e3a561afce926bfb8ff20dd172d) | 单题库加入原稿、研究说明与复现文件。 | The evidence commit includes the manuscripts, note and replay files. |
| 09:07:45 | [原稿 · Files](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/blob/2e2f71b229980e3a561afce926bfb8ff20dd172d/manuscripts/README.md) | GitHub 记录原稿推送，三份文件均与 v1 匹配。 | The three manuscripts are pushed. All match v1. |
| 09:48:57 | [Hexagon](https://hexagonmath.org/api/v1/works/2612.09213v1) | 平台创建预印本 v1 记录。 | Hexagon creates the v1 record. |
| 10:08:31.848 | [2612.09213v1](https://hexagonmath.org/abs/2612.09213v1) | Jiale He 的二次构造预印本公开。 | Hexagon publishes Jiale He’s preprint on the quadratic construction. |
| 13:43:45 | [d37f387](https://github.com/1337isnot1337/solved-conjectures/commit/d37f387d026f468d493b84308ae72f3a6e307921) | Davis 更新研究分支上的归属说明。 | Davis revises the attribution on the research branch. |
| 13:44:09 | [#3153](https://github.com/1337isnot1337/solved-conjectures/issues/3153#issuecomment-8121765473) | Davis 发布归属更新，之后有编辑。 | Davis posts the attribution update, subsequently edited. |
| 13:48:24 | [#3409](https://github.com/1337isnot1337/solved-conjectures/pull/3409) | Davis 发起归属更正。 | Davis opens the attribution PR. |
| 13:53:54 | [131e3ca](https://github.com/1337isnot1337/solved-conjectures/commit/131e3caefbca8f15fecb9089609c9582b7f8ab48) | 归属更正的合并提交，保留原三次证明。 | The correction commit preserves the cubic proof. |
| 13:53:55 | [#3409](https://github.com/1337isnot1337/solved-conjectures/pull/3409) | GitHub 记录归属更正并入主分支。 | GitHub records the merge into the main branch. |
| 14:04:25 | [Pages](https://github.com/1337isnot1337/1337isnot1337.github.io/actions/runs/52119546842) | 含归属更正的网站部署成功。 | The deployment with the attribution update succeeds. |
| 18:46:45 | [#3153](https://github.com/1337isnot1337/solved-conjectures/issues/3153#issuecomment-8121765473) | 所存评论版本的最后编辑时间，正文已列 Hexagon 论文。 | The recorded revision of the comment cites the Hexagon preprint. |

### 2026-12-28 UTC

| UTC | 记录 · Record | 事件 | Event |
| --- | --- | --- | --- |
| 02:46:38 | [#3153](https://github.com/1337isnot1337/solved-conjectures/issues/3153#issuecomment-8137097792) | ltlittlekk 致谢并请求在成果页和来源页补上实名与论文引用。 | ltlittlekk thanks Davis and requests author credit and the preprint citation on both pages. |

## 三份原稿 · Manuscript verification

按[首次留证清单](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/blob/01baf67f97d6fab96a307727235969e17954a547/EVIDENCE-v1.json)的编号，直接读取[公开版本](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/blob/2e2f71b229980e3a561afce926bfb8ff20dd172d/manuscripts/README.md)的原始字节，保留换行。三项的字节数和 SHA-256 全部一致。第二份给出固定二次底数的候选反例。第一份提供有限阶逼近，第三份包含复核和另一种极限论证。

The table pairs each initial manifest entry with the released file, preserving line endings. All three lengths and hashes match. General22 develops the finite-order approximation, Coupling22 gives the proposed fixed-base argument, and Review22 checks the proof and gives an alternative limit argument.

| v1 | 原稿 · File | 字节 · Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `manuscript-001` | [General22.md](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/blob/2e2f71b229980e3a561afce926bfb8ff20dd172d/manuscripts/General22.md) | 11456 | `6b436a16bba31fc4a6f84c037a47318c560af52b9e5a17f90a520b2333a81ea1` |
| `manuscript-002` | [Coupling22.md](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/blob/2e2f71b229980e3a561afce926bfb8ff20dd172d/manuscripts/Coupling22.md) | 28896 | `426586addc7c9eeff0b57f476b1230dbaea8dd722fd0fbf217356e9df16535df` |
| `manuscript-003` | [Review22.md](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/blob/2e2f71b229980e3a561afce926bfb8ff20dd172d/manuscripts/Review22.md) | 8094 | `144cad3f4da470fab2e63ab1aa5b96b535ed7be761159ba326369ba23fbecdc1` |

## 复核范围 · How to verify

- [Goldbach](https://www.goldbach.tech/api/v1/tasks/L-book-problems-book-152-problem-10-61) 验收原题反驳。指定 Pell 指数 4096 的加强另行以 Lean 检查。三次构造有独立的[书面证明](https://github.com/1337isnot1337/solved-conjectures/tree/f4823b379b38478542517884541b4f6407f671ba/results/mendes-france-pisot-cantor)。
- Goldbach verified the refutation of the universal assertion. The explicit Pell example with exponent 4096 was checked separately in Lean. The cubic construction has its own written proof.
- GitHub 评论可以编辑。下列联网检查读取固定提交中的清单、三份原稿和两份归属文件，再核对 GitHub API 返回的两条评论及 PR 正文。正文取解码后 `body` 字符串的 UTF-8 字节，不增删换行。正文后续变更会触发差异提示。此时可回查[固定提交](https://github.com/1337isnot1337/solved-conjectures/commit/131e3caefbca8f15fecb9089609c9582b7f8ab48)。
- The online check compares six files at pinned commits and three GitHub bodies. Each body digest covers the UTF-8 bytes of the decoded JSON `body` string with no newline changes. Edits can change a live digest. The pinned commit remains available for comparison.

```sh
python tools/check.py
python tools/check.py --attribution
```

### 引用 · Citation

Jiale He. [*Uniformly distributed power sequences from quadratic Pisot Cantor sets*](https://hexagonmath.org/abs/2612.09213v1). Hexagon 2612.09213v1, 27 December 2026. [元数据与文件摘要 · Metadata and file hashes](https://hexagonmath.org/api/v1/works/2612.09213v1).
