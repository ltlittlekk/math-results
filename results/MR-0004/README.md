# MR-0004 · 645 点距离重建 / Recovering a 645-point set from distances

[成果目录 · Register](../../README.md) · [证据与摘要 · Evidence](evidence.json) · MR-0004-v1

## 成果声明

贺家乐（Jiale He，@ltlittlekk）使用 OpenAI Codex 完成了 [Goldbach GW05](https://www.goldbach.tech/problems/triangle-log-saving/api/task?lemma=L-triangle-log-saving-gw05) 的 Lean 4 证明。题目由 @Amaori 提出。

只知道一组整数中每个正距离出现了多少次，能否还原这些整数？GW05 给出一个有两种答案的例子。允许整体平移和镜像后，原表仍有恰好两种重建。指定的 215 个点中任选一个，按题目规则移动，再计算所有距离，改后的表就能唯一重建。

取 $N=32\,000\,000$，$m=524\,288$ 和整数区间 $I=[N/4,N/2)$。令 $A$ 为区间内的素数，$B$ 为其中使 $N-x$ 是素数的点，$U$ 为其中使 $N-x$ 的最小素因子大于 61 的点。记 $a=5\,259\,540$，$b=16\,660$，$c=a+b$。证明给出 215 点集 $X$，使

$$K=X\cup(X+c),\qquad S=K\cup(X+a),\qquad T=K\cup(X+b).$$

- 两表各有 645 点，都包含于 $B$，并集有 860 点。$S$ 不含素数，$T$ 含 44 个素数。
- 两表在模 $2m$ 的各个剩余类中点数相同，与 $A$ 的指定偏移读数也相同。对每个 $x\in X$，$A$ 中与 $x+b$ 模 $m$ 同余的点只能是 $x+b$。
- 对原表 $S$，所有等势自然数集的重建恰好落入 $S,T$ 两个全等类。对每个 $x\in X$，把 $x+a$ 换为 $x+b$ 之后，改后表的距离读数只确定一个全等类。
- 任取非空 $W\subseteq U$ 且 $W$ 与两表均不交，同时将 $W$ 加入两表后，至少有一个正距离的出现次数不同。

## Statement

Two 645-point integer sets have the same multiset of positive pairwise distances. Up to translation and reflection, they are the only two reconstructions among sets of the same size. For each of 215 specified moves from $x+a$ to $x+b$ in $S$, the modified set is uniquely recoverable from its own distances.

Both sets lie in $B$, yet they contain zero and 44 primes respectively. Their residue counts modulo $2m$ agree. Their pair counts with $A$ at offsets $jm$ agree for odd $j$ and for $0<8|j|m\le N$. Membership agrees pointwise at both offsets $\pm m$ from each prime in $A$. No common nonempty extension disjoint from both sets and contained in $U$ preserves the distance equality.

The proof uses six fixed points to restrict the possible locations. Counting directed differences in one residue class modulo three and summing those differences then distinguishes the single-point moves. The result concerns the specified finite construction.

## 核验路径 · Verification

- 2026-12-30 23:08:11 UTC · [Goldbach 整题验收 / Verified theorem](https://www.goldbach.tech/api/v1/tasks/L-triangle-log-saving-gw05) · 221 分 / 221 points
- [公开提交 / Source commit](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/90472829a31b8534afaac5fa089803c0ca111784) · [入口 / Theorem](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/90472829a31b8534afaac5fa089803c0ca111784/lean/Conjectures/TriangleLogSaving/Gw05.lean) · [辅助证明 / Modules](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/90472829a31b8534afaac5fa089803c0ca111784/lean/Conjectures/TriangleLogSaving/Gw05)
- 贡献者 @ltlittlekk · OpenAI Codex · gpt-6 · Lean 4

登记时全站任务接口为 UR 67，研究台接口为 SSR 65，两处均为已结算后的实时评级。At registration the global task API showed UR 67 and the desk API showed SSR 65. Neither was a projection.

## 问题出处 · Provenance

[GW05 题面](https://www.goldbach.tech/api/v1/tasks/L-triangle-log-saving-gw05)列出 GV02、GV09 为前序问题。共同补点部分使用已验收的 [GW06](https://www.goldbach.tech/api/v1/tasks/L-triangle-log-saving-gw06)。本条目登记 GW05 的证明。

The statement credits @Amaori and identifies GV02 and GV09 as preceding questions. The proof uses the verified GW06 theorem on common extensions.

## 版本与更正 · Revision history

- 2026-12-30 · MR-0004-v1 · 首次登记。Initial record.
