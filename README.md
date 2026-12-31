# 数学成果声明 · Mathematical results

这里登记 [@ltlittlekk](https://github.com/ltlittlekk) 已有公开证据的数学成果。每项声明列出结论的适用范围、独立核查入口和历次更正。

This register documents mathematical results attributed to [@ltlittlekk](https://github.com/ltlittlekk). Each entry states the precise claim, links to public evidence and records any corrections.

## 成果目录 · Results

| 编号 · ID | 问题 · Problem | 结论 · Outcome | 核验日期 · UTC |
| --- | --- | --- | --- |
| [MR-0001](results/MR-0001/README.md) | Bugeaud 10.61 · Pisot 数与 Cantor 集上的轨道 / Pisot orbits on Cantor sets | Goldbach 已验收整题反驳 / Verified refutation | 2026-12-27 |
| [MR-0002](results/MR-0002/README.md) | CP01 · 补偿比 / Compensation ratio | @ltlittlekk 本地 Lean 证明，Goldbach 验收归 @sariabell / Local proof only, platform credit to @sariabell | 2026-12-30 |
| [MR-0003](results/MR-0003/README.md) | LC10 · 布尔编码分离 / Boolean recoding | Goldbach 整题验收，216 分 / Verified proof, 216 points | 2026-12-30 |
| [MR-0004](results/MR-0004/README.md) | GW05 · 645 点距离重建 / Distance reconstruction | Goldbach 整题验收，221 分 / Verified proof, 221 points | 2026-12-30 |
| [MR-0005](results/MR-0005/README.md) | 深开域上的忠实求值 / Faithful evaluation · [He & Yu · Hexagon 2612.13498v1](https://hexagonmath.org/abs/2612.13498v1) | Goldbach 收录 @chiyahoho，我方重放通过，0 分。论文加强为手证 / Published proof by @chiyahoho, separate replay passed, 0 points. Analytic extensions in the note | 2026-12-31 |
| [MR-0006](results/MR-0006/README.md) | 刘济豪论文 T000293 · 截断投影与有限取值 / Cutoff and finite evaluation | 工程模块通过并合入，39 分 / Accepted project module, 39 points | 2026-12-31 |

**MR-0001**　存在大于 2 的 Pisot 数 $\alpha$ 和相应 Cantor 集中的一点 $\xi$，使 $(\xi\alpha^n)_{n\ge 1}$ 模一均匀分布。

For some Pisot number $\alpha>2$ and some point $\xi$ of the corresponding Cantor set, $(\xi\alpha^n)_{n\ge 1}$ is uniformly distributed modulo one.

[完整声明与证据 · Statement and evidence](results/MR-0001/README.md) · [Goldbach](https://www.goldbach.tech/problems/book-problems/api/task?lemma=L-book-problems-book-152-problem-10-61) · [Lean 4](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/54162174da76d7c8eb5545c8cae47d3e819a8598)

### MR-0001 · 手稿归属与预印本 / Attribution and preprint

在 [PR #3409](https://github.com/1337isnot1337/solved-conjectures/pull/3409) 中，Cinna Davis 确认 Jiale He（ltlittlekk） 的二次反例手稿早于 Davis 与 OpenAI Codex 的三次构造草稿。三份原稿均与早先公布的 SHA-256 匹配。Davis 与 OpenAI Codex 先公开了三次构造的完整草稿。

Cinna Davis confirmed that Jiale He’s three manuscripts on quadratic Pisot bases match the digests posted before the independent cubic draft by Davis and OpenAI Codex. The cubic draft was publicly readable first.

[双方时间线与核验 · Timeline and checks](results/MR-0001/TIMELINE.md) · [Davis 原文 · Pinned statement](https://github.com/1337isnot1337/solved-conjectures/blob/131e3caefbca8f15fecb9089609c9582b7f8ab48/results/mendes-france-pisot-cantor/SOURCES.md#L19-L31) · [Jiale He · Hexagon 2612.09213v1](https://hexagonmath.org/abs/2612.09213v1)

## 引用与维护 · Citation and maintenance

引用时请写明编号及版本标签，例如 `MR-0001-v2`。编号保持不变，更正记录随条目保存。平台验收仅指所链接的形式化命题。本库不主张全球优先权或期刊发表。

Cite the ID and version tag, for example `MR-0001-v2`. IDs remain stable across revisions. Platform verification applies to the linked formal statement. This register makes no claim of worldwide priority or journal publication.

[登记模板与更正规则 · Template and corrections](TEMPLATE.md) · [本地检查 · Local checks](tools/check.py) · `python tools/check.py`
