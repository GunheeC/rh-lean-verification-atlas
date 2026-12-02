# 2026-W49 · Weekly log

**1 December 2026.** The owner adopted weekly GitHub updates on three tracks: rewriting the argument, documenting it in English and Korean, and checking the pinned Lean development and kernel. The owner handles publication and supplies every personal verdict and time entry. [Three-track plan](../../docs/plan/THREE_TRACKS.md) · [한국어](LOG.ko.md)

| Track | This week's evidence |
|---|---|
| T1 · Mathematical argument | Seven AI-drafted statement nodes cover the five public goals, the one-sided reduction, the main inequality, Theorems A–C and the twist. The legacy map indexes 217 O units and the 14 W49 and 9 W50 steps; it records unresolved correspondences. Mathematical judgments and judgments about edition anchors are separate. [Skeleton map](../../skeleton/legacy_map.json) |
| T2 · Documentation | The blueprint now renders the skeleton and its provenance. The first observation records **0 judged nodes and 0 logged human hours**. No median or finish year is available. The new forms accept actual minutes with each verdict. [Blueprint](../../site/blueprint/index.html) · [Feasibility assumptions](../../docs/feasibility/FEASIBILITY.md) · [Indicators](../../progress/indicators.json) |
| T3 · Machine and kernel | M0 passed for G at `72fead10`: 60 cited range instances in W49 and 19 in W50, plus four pinned top files for each packet. M1 awaits the owner's build, so the five-statements W49 packet stays **draft**. Monthly M2 and K1 have no run or measurements yet. The K2 benchmark proposal has supporting material; submission remains with the owner. [W49 machine receipt](MACHINE.md) · [W50 machine receipt](../2026-W50/MACHINE.md) · [Kernel ledger](kernel.json) |

The ten-year question will be revisited at the March and December 2027 gates. Human reading begins after the packet passes M1 and the owner releases it. [Live gate criteria](../../progress/GATES.md) · [Statements packet](PACKET.md)

## Outside news

- [https://leanprover-community.github.io/blog/posts/riemann-hypothesis/](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
- [https://hexagonmath.org/2611.01389v1](https://hexagonmath.org/2611.01389v1)

## 1 December · Round 14

**provenance: ai** · The reduction draft now follows the argument from fixed admissible data through the second prime-number estimate and the reflection step. The second layer lists the expertise each branch requires. [Paper II](../../papers/II/paper_II.pdf) · [Parts I–II comparison](../../skeleton/evidence/rubinstein_divergences.md) · [Fields](../../skeleton/FIELDS.md) · [Lib source table](../../progress/lib_matching.md)

## 2 December · Measured scope and packets ready to judge

**provenance: ai** · W49 and the rebuilt W50 are released for owner judging. W49's M1 checked 64 declarations and replayed their 22 defining modules. W50 checked 31 declarations and 24 modules. Its superseded 42-declaration edition has a separate retrospective receipt. The two current forms contain 21 blank reading steps. [W49 types](M1_TYPES.md) · [W50 types](../2026-W50/M1_TYPES.md) · [Packet statement comparisons](../../targets/G/checks/M1_PACKET_COMPARISON.md)

**provenance: ai** · The five public theorems reach 19,164 New constants. The proposed partition assigns those constants to 428 reading units with 10–20 named theorems each. Time per unit still requires owner or reader observations. The per-checker K1 record gives the host, input, limits and outcomes from this build. [Dependency graph](../../progress/proof_dag/README.md) · [Definition exposure](../../skeleton/evidence/definition_exposure.md) · [Measured feasibility inputs](../../docs/feasibility/FEASIBILITY.md) · [K1](../../targets/G/checks/K1.md)
