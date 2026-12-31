# MR-0005 · 深开域上的忠实求值 / Faithful evaluation on deep open chambers

[成果目录 · Register](../../README.md) · [核验数据 · Evidence](evidence.json) · MR-0005-v4 · [初版记录 / Original entry](https://github.com/ltlittlekk/math-results/tree/MR-0005-v1/results/MR-0005)

## 成果声明

**Goldbach 公开收录的证明归 [@chiyahoho](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/72c7eb6b4848b41fa58e2678b8c98f5f846bcd34)。** 贺家乐（Jiale He，@ltlittlekk）使用 OpenAI Codex 提交的另一份 Lean 4 证明通过了平台编译和内核重放。该题在本次核验结束前已有收录解答，我方获得 0 分。此条记录不主张首解或共同署名。

高度分层的 Laurent 级数能否在同一个开域内绝对收敛，并保留足够多的求值点来区分不同的 Laurent 多项式？这条引理给出一个充分条件。

取 $u\in\mathbb R^n$，考察复环面上的级数
$$F_g(x)=\sum_i c_{gi}x^{m_{gi}},\qquad m_{gi}\in\mathbb Z^n.$$
记 $k=h_g(i)\in\mathbb N$。每个高度层有限，项数至多 $C_g q^k$，且
$$|c_{gi}|\le A_gB^k,\qquad \|m_{gi}\|_1\le D_g+Lk,\qquad u\cdot m_{gi}\ge k-D_g.$$
其中 $C_g,q$ 为自然数，$q\ge1$，$A_g,B,D_g,L$ 非负。对指定的 $g_0$，再要求 $u\cdot m_{g_0i}\ge k$，零层各项权重为零，且该层系数之和非零。

存在统一阈值，使得对每个超过它的实数 $t$，所有 $F_g$ 在非空开域 $\Omega_t$ 上逐点绝对收敛，其中
$$\Omega_t=\{x\in(\mathbb C^\times)^n:\ |\log |x_j|+tu_j|<1\ \text{对每个 } j\}.$$
该域内存在非空开集 $U_t$，使得 $F_{g_0}$ 处处非零。对任意非零 Laurent 多项式 $p$，存在 $x\in U_t$ 使 $p(x)F_{g_0}(x)\ne0$。所有多项式共用一个开集，求值点允许随多项式改变。

## Statement

Goldbach published the proof by **@chiyahoho**. Jiale He (@ltlittlekk) used OpenAI Codex to submit a separate Lean 4 proof. It passed compilation and kernel replay after a solution had already been selected. This submission earned zero points. We claim no priority or co-authorship of the published proof.

Under the bounds above, one threshold works for the entire family. For every sufficiently large real $t$, all series converge absolutely at every point of the nonempty open set $\Omega_t$. On a nonempty open subset $U_t$, the distinguished series has no zeros. The usual evaluation homomorphisms on the complex Laurent polynomial algebra satisfy
$$\forall p\ne0\;\exists x\in U_t,\quad p(x)F_{g_0}(x)\ne0.$$
The open subset is fixed before choosing $p$.

The bound on each summand has geometric rate $B\exp(L-t)$, so $qB\exp(L-t)<1$ controls the sum over positive heights. For $g_0$ the stronger weight inequality makes the prefactor independent of $t$. Near $x_j=\exp(-tu_j)$, the contribution from height zero stays bounded away from zero. The tail can therefore be made smaller than that contribution throughout a suitable open neighborhood.

## 论文 · Research note

**[Zero-free rays and faithful sampling for height-filtered Laurent series](paper/He-Yu-Zero-free-rays.pdf)**

**Jiale He（贺家乐） · Yihan Yu（余亦寒）**

[Hexagon 2612.13498v1](https://hexagonmath.org/abs/2612.13498v1) · [正式 PDF](https://hexagonmath.org/pdf/2612.13498v1) · [GitHub 存档 PDF](paper/2612.13498v1.pdf) · [公开源码包](https://hexagonmath.org/src/2612.13498v1) · [BibTeX](paper/citation.bib)

2026-12-31 19:23:23 UTC，Hexagon 已公开预印本。许可为 [HEX 1.0](https://hexagonmath.org/licenses/nonexclusive-distrib/1.0/)，分类 math.CV。平台[公开元数据](https://hexagonmath.org/api/v1/works/2612.13498)列出的署名顺序和摘要与定稿一致。此项记录预印本发布，不代表同行评审。

Hexagon published version 1 on 31 December 2026 (UTC). The public ZIP contains the same TeX file as [the GitHub manuscript](https://github.com/ltlittlekk/math-results/tree/MR-0005-v2/results/MR-0005/paper). The two PDFs render identically at 144 dpi in grayscale except for the identifier added to the first page. This publication is a preprint.

[GitHub PDF · 5 页](paper/He-Yu-Zero-free-rays.pdf) · [TeX](paper/main.tex) · [文件摘要 / Checksums](evidence.json)

在上述高度界下，先合并相同指数的系数。对任意可数族，只要每个级数都留下非零项，固定一组允许的半径后，几乎每组相位都能使所有级数在整条收敛半射线上同时非零。即使把各相位分别乘以任意单位根，结论仍成立。这里的深度满足 $t>\log\max\{1,qBe^L\}$。相位独立于深度、级数和网格阶数。

已知乘子的取值时，指数落在 $[-d,d]^n$ 内的 Laurent 多项式恰好需要 $(2d+1)^n$ 个加权标量样本即可恢复。稳定性估计针对缩放后的系数，常数允许依赖乘子、网格和半射线起点。论文给出零层系数和为零但结论仍成立的例子，也给出不可数族的反例。

For any fixed admissible radii, almost every phase vector works for all depths above the displayed threshold, every torsion rotation and every member of a countable family with nonempty support after cancellation. One phase vector therefore yields exact recovery on grids of minimal cardinality. The stability estimate uses scaled coefficients and a fixed multiplier and grid.

**核验范围 / Scope.** 双作者署名属于本文。Goldbach 题面对应命题 4.1 的定性结论。定理 1.1、推论 3.1 与显式界是本文的手证，未经 Lean 核验。本文主要由 AI 生成，制稿时尚无人核读并理解。原平台的收录归属与计分不变。

The byline applies to the paper. Goldbach's published proof covers the qualitative statement of Proposition 4.1. The ray theorem, sampling corollary and explicit estimates have no claimed Lean verification. The text is primarily AI-generated. No part had been checked and understood by a human at preparation. The platform attribution and scoring remain unchanged.

**复现 / Build.** 在 `paper/` 目录用 pdfLaTeX 编译两遍。Run the following command twice in `paper/`.

```sh
pdflatex -no-shell-escape -halt-on-error main.tex
```

## 核验路径 · Verification

| 时间 · UTC | 事件 · Event |
| --- | --- |
| 2026-12-31 16:58:59 | [Goldbach 公开记录](https://www.goldbach.tech/api/v1/tasks/L-langlands-bridges-v3-eisenstein-open-chamber-faithfulness)收录 @chiyahoho 的[证明源码](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/72c7eb6b4848b41fa58e2678b8c98f5f846bcd34/lean/Conjectures/LanglandsBridges/V3EisensteinOpenChamberFaithfulness.lean)。Goldbach selected @chiyahoho’s proof. |
| 2026-12-31 16:59:25 | 我方第二稿核验结束，结算 0 分。Our separate entry finished verification and received zero points. |

第一行可从平台公开记录及源码核对。第二行由贡献者报告。证据文件中的两份我方源码摘要供将来比对，仅凭摘要无法复现证明。时间差为 26 秒，指两条记录的完成时间之差。

The first row links to the public record. The second is contributor-reported. The two digests of our drafts allow later comparison. The 26 seconds measure the difference between completion times only.

## 问题出处 · Provenance

[题面](https://www.goldbach.tech/problems/langlands-bridges/api/task?lemma=L-langlands-bridges-v3-eisenstein-open-chamber-faithfulness)将这条引理列为[刘济豪论文 v3](https://jihaoliu.org/abs/2612.0205v3/) 第 3.7 命题第一步（第 39–40 页）中忠实求值的替代充分条件。实际旗坐标的构造与论文其余论证均在这条引理的范围之外。

Goldbach describes this result as an alternative sufficient condition for Step 1 of Proposition 3.7 in Jihao Liu’s manuscript, version 3, pp. 39–40. The construction of flag coordinates and verification of the remaining arguments are separate problems.

我方第二稿使用了以下社区成果。Our second draft adapts the following community contributions.

- @uctpexx-hs · [高度分层估计 / Height-shell dominance](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb23fb0d89bfd3ac80ec34cb3b546d9234b0a9fe/lean/Conjectures/LanglandsBridges/BridgeV3EisensteinHeightShellDominance.lean)
- @a-cold-bird · [开集上的单项式分离 / Separation of monomials on open sets](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/f8b7da5a27276e437e15162f5b2ed17835551155/lean/Conjectures/LanglandsBridges/DanusChamberRegularPoint.lean)，沿用 @allezgavin 的[坐标变换方法 / Coordinate argument](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6fed83494ca7bbdb8eb0f1744b1b3644f38971cf/lean/Conjectures/LanglandsBridges/TorusTestModuleSpecialization.lean)

## 版本与更正 · Revision history

- 2026-12-31 · MR-0005-v4 · 存档 Hexagon 正式 PDF。Archived the published PDF of Hexagon v1.
- 2026-12-31 · MR-0005-v3 · 增加 Hexagon 公开记录、文件摘要和 BibTeX。Added the public Hexagon record, file checks and citation. The paper remains at v1.
- 2026-12-31 · MR-0005-v2 · 增加贺家乐、余亦寒的论文、源码与摘要。平台记录未变。Added the paper by Jiale He and Yihan Yu with source and checksums. No change to platform credit.
- 2026-12-31 · MR-0005-v1 · 首次登记。Initial record.
