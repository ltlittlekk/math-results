# MR-0003 · LC10 的布尔编码分离 / Boolean recoding for LC10

[成果目录 · Register](../../README.md) · [证据与摘要 · Evidence](evidence.json) · MR-0003-v1

## 成果声明

贺家乐（Jiale He，@ltlittlekk）使用 OpenAI Codex 完成了 [Goldbach LC10](https://www.goldbach.tech/problems/triangle-log-saving/api/task?lemma=L-triangle-log-saving-lc10) 的 Lean 4 证明。对题中指定的同一张矩阵，两种输入表示的成本相差超过 $2\times10^{33}$ 倍。

| 模型 | 非常数项数 |
| --- | --- |
| 直接读出共同素因子集 | 严格大于 $9\times10^{38}$ |
| 行和列分别重编码，再读出交集 | 至多 $419747$ |

取 $N=82\,990\,547\,640$、$k=3^{20}$、$D=9\,218\,586$。列 $0\le j<k$ 的三行为 $x=N/4+1+2(j+ki)$，其中 $i=0,1,2$。仅保留三行都满足 $N/4\le x<N/2$、$N-x$ 为素数、$x$ 非平方且最小素因子立方大于 $N$ 的列。矩阵问任意两行是否具有不超过 $D$ 的共同素因子，允许两行相同。

两种模型都用实系数多项式 $f(T)=\sum_{U\subseteq T}a_U$，要求它对所有输入都取 0 或 1，在实际输入上给出正确答案。成本只计 $U\ne\varnothing$ 且 $a_U\ne0$ 的项数。重编码允许任意有限维度。此结论只涉及该固定问题。

## Statement

For the fixed matrix in LC10, a globally Boolean real multilinear polynomial on the original common-prime coordinates requires more than $9\times10^{38}$ nonconstant monomials. With separate encodings of rows and columns into a common finite universe, at most $419747$ nonconstant monomials suffice. The polynomial is evaluated on the intersection of the two codes. Booleanity is required on the entire cube in both models.

The lower bound uses an empty intersection, 9,000 singleton intersections, interpolation on 42 layers and a covering argument. The upper bound uses at most 209,874 distinct nonempty sets of visible prime factors and a Boolean selector. This is a finite representation result. It does not resolve the Goldbach conjecture.

## 核验路径 · Verification

- [Goldbach 正式记录](https://www.goldbach.tech/api/v1/tasks/L-triangle-log-saving-lc10) · 2026-12-30 23:01:24 UTC · 整题通过，结算 216 分 / Verified proof, 216 points
- [上游固定提交 · Public commit](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/86c8a27edfc267c7e19d212f1e88bcdfb42f6862) · [Lean 4 入口 · Theorem](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/86c8a27edfc267c7e19d212f1e88bcdfb42f6862/lean/Conjectures/TriangleLogSaving/Lc10.lean) · [证明模块 · Modules](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/86c8a27edfc267c7e19d212f1e88bcdfb42f6862/lean/Conjectures/TriangleLogSaving/Lc10)
- 贡献者 `@ltlittlekk` · OpenAI Codex · `gpt-6` · Lean 4

2026-12-30 UTC，两个官方接口均显示验收完成。[全站任务接口](https://www.goldbach.tech/api/v1/tasks/L-triangle-log-saving-lc10)的实时评级为 UR 67，[研究台接口](https://www.goldbach.tech/problems/triangle-log-saving/api/task?lemma=L-triangle-log-saving-lc10)的实时评级为 SSR 65。两处均已关闭预测标记。评级记录以查询当日为准。

Both endpoints marked the task as solved. At registration, the global API reported UR 67 and the desk API reported SSR 65. Both were live ratings.

## 问题出处 · Provenance

题目由研究台账号 @Amaori 发布。题面列出 DA01、DC、DN 路线，交集表示参考李忠恕的 LeafBridgeDec27.lean 和 LeafRealDec27.lean，背景见布衣《布衣素数矩阵·统一理论与研究成果总纲》第一版 §9.3。贡献范围为 LC10 的证明。

The [task statement and source notes](https://www.goldbach.tech/api/v1/tasks/L-triangle-log-saving-lc10) identify the problem, its author and the preceding work. The contribution recorded here is the proof of LC10.

## 版本与更正 · Revision history

- 2026-12-30 · MR-0003-v1 · 首次登记。Initial record.
