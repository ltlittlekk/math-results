# MR-0001 · Bugeaud 10.61

[返回目录 · Index](../../README.md) · [手稿归属与时间线 · Attribution and timeline](TIMELINE.md) · [核验数据 · Evidence data](evidence.json) · `MR-0001-v2`

**Goldbach 已验收整题反驳 · Verified refutation** ·
2026-12-27 08:40:02 UTC · [@ltlittlekk](https://github.com/ltlittlekk) · Lean 4

## 成果声明

1967 年，Mendès France 提出了一个关于 Cantor 集的问题。对任意 Pisot 数 $\alpha>2$ 和任意 $\xi\in C(\alpha)$，序列 $(\xi\alpha^n)_{n\ge1}$ 是否一定不模一均匀分布？

**答案是否定的。** 存在一个 Pisot 数 $\alpha>2$ 和一个点 $\xi\in C(\alpha)$，使序列 $(\xi\alpha^n)_{n\ge1}$ 模一均匀分布。同一对 $(\alpha,\xi)$ 对所有闭区间 $[c,d]\subseteq[0,1]$ 同时满足下列频率极限。

## Statement

In 1967, Mendès France asked whether uniform distribution modulo one fails for every point of the Cantor set associated with every Pisot number greater than two.

**The answer is no.** There exist a Pisot number $\alpha>2$ and a point $\xi\in C(\alpha)$ such that $(\xi\alpha^n)_{n\ge1}$ is uniformly distributed modulo one. The same pair satisfies the limit below for every closed interval $[c,d]\subseteq[0,1]$.

```math
C(\alpha)=\left\{(\alpha-1)\sum_{k=1}^{\infty}\varepsilon_k\alpha^{-k}
\ \middle|\ \varepsilon_k\in\{0,1\}\right\}.
```

```math
\lim_{N\to\infty}\frac{1}{N}
\#\left\{1\le n\le N:\operatorname{frac}(\xi\alpha^n)\in[c,d]\right\}=d-c.
```

这里 $\operatorname{frac}(x)=x-\lfloor x\rfloor$。这是存在性结论，未断言每个底数都有这样的点，也未断言几乎处处成立。

Here $\operatorname{frac}(x)$ denotes the fractional part. The result is existential. It makes no assertion for every base or for almost every point.

## 核验路径 · Verification

| 公开来源 · Public source | 核对内容 · What to check |
| --- | --- |
| [Goldbach 题面与裁决 · Task](https://www.goldbach.tech/problems/book-problems/api/task?lemma=L-book-problems-book-152-problem-10-61) | `resolved = true`, `proved = false`, `refutation.status = verified`, `refutation.handle = ltlittlekk` |
| [Goldbach 验收时间 · Verification time](https://www.goldbach.tech/api/v1/tasks/L-book-problems-book-152-problem-10-61) | `status = refuted`, `verified_proof.verified_at = 1798360802` (Unix seconds) |
| [Lean 主定理 · Theorem](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/54162174da76d7c8eb5545c8cae47d3e819a8598/lean/Conjectures/Cuts/Refute9d23e16de781e80561548adf.lean#L5-L13) | 定理目标是完整题面的否定。The target negates the entire task statement. |
| [官方源码提交 · Source commit](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/54162174da76d7c8eb5545c8cae47d3e819a8598) | `Kind = refute` · `Contributor = @ltlittlekk` · `Model = gpt-6.3-astra` · `Harness = codex (unknown)` |
| [单题证据清单 · Manifest v3](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/blob/91aeb19aca4cdb680d8f24cf9066b9de5a4fa4ae/EVIDENCE-v3.json) | 题面摘要及 106 个 Lean 文件的字节数与 SHA-256 均相符。The statement digest and all 106 file sizes and SHA-256 hashes match. |

源码于 08:44:29 UTC 提交。上方验收时间取自 Goldbach。文件比对只核对版本，形式化验收以平台记录为准。复核方法见[本地检查](../../TEMPLATE.md)。

The source commit is dated 08:44:29 UTC. The earlier verification time comes from Goldbach. The file comparison establishes version identity. Goldbach records the formal verdict. See the [local checks](../../TEMPLATE.md) for reproduction.

## 手稿归属 · Manuscript attribution

Cinna Davis 在 [Issue #3153 的归属更新](https://github.com/1337isnot1337/solved-conjectures/issues/3153#issuecomment-8121765473) 中确认，Jiale He（ltlittlekk） 后来公开的[三份二次反例手稿](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/blob/2e2f71b229980e3a561afce926bfb8ff20dd172d/manuscripts/README.md)与先前的[首版 SHA-256 摘要](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/blob/01baf67f97d6fab96a307727235969e17954a547/EVIDENCE-v1.json)全部匹配。二次手稿留证在先。Davis 与 OpenAI Codex 独立完成了三次构造，并先公开了完整草稿。

[PR #3409](https://github.com/1337isnot1337/solved-conjectures/pull/3409) 将这项更正写入[成果页](https://github.com/1337isnot1337/solved-conjectures/blob/131e3caefbca8f15fecb9089609c9582b7f8ab48/results/mendes-france-pisot-cantor/README.md#L31)和[来源对照](https://github.com/1337isnot1337/solved-conjectures/blob/131e3caefbca8f15fecb9089609c9582b7f8ab48/results/mendes-france-pisot-cantor/SOURCES.md#L19-L31)。参见[原文、完整时间线及三份摘要](TIMELINE.md)。

Cinna Davis verified all three digests and credited the earlier quadratic manuscripts. Davis and OpenAI Codex independently developed a cubic construction and made their argument readable before the quadratic manuscripts were released. The [timeline](TIMELINE.md) distinguishes the digest announcement, release of the texts and formal verification.

## 预印本 · Preprint

Jiale He. [*Uniformly distributed power sequences from quadratic Pisot Cantor sets*](https://hexagonmath.org/abs/2612.09213v1). Hexagon 2612.09213v1, 27 December 2026.

论文披露了 OpenAI Codex 的参与。附录的显式界及 Pell 指数 4096 的例子另行以 Lean 核对，超出上述平台验收范围。Hexagon 公开的是预印本。

The preprint discloses the role of OpenAI Codex. The explicit bound and the example with Pell exponent 4096 were checked separately in Lean. The Goldbach verdict covers the refutation of the original universal assertion.

## 问题出处 · Provenance

- Michel Mendès France, *Nombres normaux. Applications aux fonctions pseudo-aléatoires*, Journal d’Analyse Mathématique **20** (1967), 1–56, Problème 1, p. 41.
- Yann Bugeaud, *Distribution Modulo One and Diophantine Approximation*, Cambridge University Press, 2012, Chapter 10, Problem 10.61, p. 222.
- The Formal Conjectures Authors, [书目与问题沿革 · Bibliography and background](https://github.com/google-deepmind/formal-conjectures/blob/3bc39c3ca064f803f3c959ece04039846e6b3b33/FormalConjectures/Books/BugeaudDistributionModuloOne/Problem10_61.lean#L19-L49), [`Bugeaud61.problem_10_61`](https://github.com/google-deepmind/formal-conjectures/blob/3bc39c3ca064f803f3c959ece04039846e6b3b33/FormalConjectures/Books/BugeaudDistributionModuloOne/Problem10_61.lean#L85-L91).

## 版本与更正 · Revision history

- 2026-12-28 · `MR-0001-v2` · 补录 Davis 的归属更正、原稿比对、预印本与时间线。原题结论及验收范围不变。Added attribution, manuscript checks, preprint and chronology. The claim and verification scope are unchanged.
- 2026-12-27 · [`MR-0001-v1`](https://github.com/ltlittlekk/math-results/tree/MR-0001-v1) · 首次登记。Initial record.

本条不主张全球优先权或期刊发表。This entry makes no claim of worldwide priority or journal publication.
