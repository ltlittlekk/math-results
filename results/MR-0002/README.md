# MR-0002 · CP01 补偿比 / Compensation ratio

[目录 · Index](../../README.md) · [时间与校验值 · Evidence](evidence.json) · MR-0002-v1

## 成果声明

**Goldbach 验收的是 [@sariabell 的证明](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/095edec4bafccc5148cb04ff12359f3947b6bc9d)。** 贺家乐（Jiale He，@ltlittlekk）与 OpenAI Codex 的独立证明在本地通过 Lean 4 检查。任务在我方提交前已关闭，我方没有平台验收、卡片或积分。

按 [CP01 题面](https://www.goldbach.tech/api/v1/tasks/L-triangle-log-saving-cp01) 的记号，对所有充分大的整数 $n$，有 $K(n)>0$，且

$$
2008 < \frac{21000T(n)-9000U(n)}{K(n)} < 2009.
$$

原题只要求充分大的偶数。本地结果还给出了该比值的极限，数值约为 2008.244。这里仅讨论 CP01，未要求反射端 $n-x$ 为素数。

## Statement

Goldbach credited **@sariabell**. Jiale He (@ltlittlekk), working with OpenAI Codex, independently proved the statement in Lean 4 locally. The local result covers all sufficiently large integers and establishes convergence of the displayed ratio. The task closed before our submission. We claim no platform credit or priority.

## 核验路径 · Verification

时间均为 2026-12-30 UTC。标明“本地”的时间取自我方工作记录，不能用于认定公开优先权。

| UTC | 记录 · Record |
| --- | --- |
| 20:19:34 | 本地手证存档 · Local proof note recorded |
| 20:39:36 | 本地六个辅助模块存档 · Six local helper modules recorded |
| 20:39:44 | Goldbach 验收 @sariabell 的解答 · Goldbach verified @sariabell’s solution |
| 22:05:25 | 本地整题联合检查通过 · Local integrated check passed |
| 22:21:57 | 本地 19 个文件从空输出目录编译完成 · Clean local build of 19 files completed |

[公开验收源码](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/095edec4bafccc5148cb04ff12359f3947b6bc9d/lean/Conjectures/TriangleLogSaving/Cp01.lean)属于平台所列贡献者。[校验值](evidence.json)分别标明公开入口和本地材料。后者仅供将来比对，无法凭摘要复现证明。

The linked source is the accepted contributor’s work. The local timestamps are self-reported. The digests identify unpublished materials for future comparison.

## 问题出处 · Provenance

Goldbach Proofs · Triangle Log Saving · [L-triangle-log-saving-cp01](https://www.goldbach.tech/api/v1/tasks/L-triangle-log-saving-cp01) · `Conjectures.TriangleLogSaving.Cp01`.

## 版本与更正 · Revision history

- 2026-12-30 · MR-0002-v1 · 首次登记，区分平台验收与本地证明。Initial record separating platform credit from the local proof.
