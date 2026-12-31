# MR-0006 · 截断投影与有限取值 / Cuspidal cutoff and finite evaluation

[目录 · Index](../../README.md) · [数据 · Evidence](evidence.json) · MR-0006-v1

## 成果声明

贺家乐（Jiale He，@ltlittlekk）使用 OpenAI Codex 在 Lean 4 中证明了 Goldbach 工程题 **liuxiv/T000293** 的两条抽象引理。题目取自刘济豪论文定理 4.4 证明中的函数域部分。

**截断与平移**

记 $[h=d]f$ 为高度 $h=d$ 上的截断，$S$ 为子空间 $U$ 中函数的全部截断所张成的空间。若 $T_gf(x)=a_g f(s_gx)$，高度差 $\delta_g=h\circ s_g-h$ 的像有限，并且对每个 $f\in U$，各片 $[\delta_g=b]T_gf$ 都属于 $U$，则 $T_g S\subseteq S$。关键恒等式是

$$
T_g([h=d]f)=\sum_{b\in\mathrm{im}(\delta_g)}[h=d-b]\bigl([\delta_g=b]T_g f\bigr).
$$

在题设的带标量伴随关系、不变性和直和分解条件下，投影 $P$ 在指定子空间 $E$ 上满足 $P(T_gf)=T_g(Pf)$，且 $Pf=0$ 当且仅当 $B(S,f)=0$。

**给定水平上的维数**

对有限族协变映射 $F_i$，若有序差分算子逐因子与作用交换，生成元满足的方程就能传到整个循环空间。假设这些映射联合分离向量，且在每个分量中，指定的有限点集 $D_i$ 能检测满足方程的 $J$ 不变尖点向量。那么联合取值在循环空间的 $J$ 不变子空间 $W$ 上单射，且

$$\dim_k W\leq \sum_i |D_i|.$$

这里没有假定整个循环空间有限维。具体的高度分解、伴随公式、尖点空间和有限检测定理仍须实例化。这项工作只覆盖上述两个步骤。

## Statement

Jiale He (@ltlittlekk), assisted by OpenAI Codex, formalized two abstract lemmas in Lean 4. In `Liuxiv.CuspidalCutoffAdmissibility.equivariance`, a finite height-difference decomposition proves stability of the cutoff span. Under the stated adjoint, stability and splitting hypotheses, the projection commutes with translations on the specified subspace, where its kernel is the right annihilator of the tests.

In `Liuxiv.CuspidalCutoffAdmissibility.admissible`, ordered difference equations propagate from a cyclic generator to its span. For any subgroup $J$, joint separation and finite detection on each component give an injective evaluation map on the $J$-fixed vectors and the dimension bound above. The concrete automorphic inputs and the remaining steps of Theorem 4.4 are outside the scope of this module.

## 核验路径 · Verification

- 2026-12-31 UTC · `@lovelytoady` 于 18:40:48 批准，18:42:17 合入。Independent review by `@lovelytoady`, followed by merge into `main`.
- [Goldbach 工程台 · Project board](https://www.goldbach.tech/api/v1/projects/liuxiv) 中查找 `T000293`。开发者为 `ltlittlekk`，核验标记为 `accepted`，开发得分 39。The board records an accepted project contribution worth 39 development points.
- [PR #17095](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/17095) · [合入提交 · Merge commit](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/5cf2fb9f0fad2c967c10cd00dcd122e11cd51310) · [Lean 4 源码 · Source](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5cf2fb9f0fad2c967c10cd00dcd122e11cd51310/lean/Conjectures/Liuxiv/CuspidalCutoffAdmissibility.lean)
- 在合入版本的 `lean/` 目录复现 / Reproduce from `lean/` at the merge commit with Lean 4.36.0 and Mathlib fc4f59e5 · `lake build Conjectures.Liuxiv.CuspidalCutoffAdmissibility`

## 问题出处 · Provenance

[刘济豪论文 · Jihao Liu, v1](https://jihaoliu.org/abs/2612.0205v1/)，定理 4.4 的证明，第 36–37 页。工程题的假设、量词和结论见[固定题面 · Pinned task specification](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/50d0ba279ff690325e663f277a89eea8559f63bf/research/projects/liuxiv/tasks/T000293.json)。The contribution covers the two abstract steps specified in the task.

## 版本与更正 · Revision history

- 2026-12-31 · MR-0006-v1 · 首次登记。Initial record.
