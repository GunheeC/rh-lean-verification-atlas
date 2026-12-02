# Weekly M1 statement comparison · 2 December 2026

The comparisons below refer to the readable G edition at `72fead102f663d5c7a407964a13dc0cf9d977207`. The tables compare seven and eight primary reading statements with the packet source and the local Lean output. Both linked type pages also include every other inspected declaration. Before this run both type pages contained pending notices. Hashes in the tables abbreviate the SHA-256 of the fully explicit type to 12 hexadecimal digits. The complete hashes, quantified types, axiom lists and direct constants are in the weekly JSON receipts. *provenance: ai*

## 2026-W49

Edition `e61e0962e319e8a3d39d751305a243e684725b5daddd4f869d8a9cf3fbe1ecbf`. M1 inspected 64 declarations and replayed 22 named defining modules. Its type/value lists contain 4,285 direct constant entries and 28 distinct project constants. [Type output](../../../weekly/2026-W49/M1_TYPES.md) · [Commands and receipt](../../../weekly/2026-W49/MACHINE.md) · [Input inventory](../../../weekly/2026-W49/machine_inputs.json). *provenance: ai*

| Packet step | Declaration and source line | Type hash | Comparison of the mathematical qualifiers (AI) |
|---|---|---|---|
| S1, S6 | [`riemannHypothesis`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L5) | `7024d428ede1` | The disclosed proposition is Mathlib’s RH convention. The source definition and W49 S1 exclude the negative even integers and the argument 1. |
| S1, S6 | [`riemannZeta_eq_zero_re`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L8) | `c4289ef1b6c7` | The export prints the named zeta predicate. S1 gives the explicit quantifiers. |
| S3, S6 | [`LFunction_ne_zero_of_half_lt_re`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L13) | `38d825e6e974` | The definition in Statements.lean requires a nonzero modulus, strict right half-plane and the disjunction excluding the principal character at 1. |
| S4, S6 | [`LFunction_eq_zero_re`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L17) | `f9206e89ef88` | The range is the open critical strip and the character is arbitrary. |
| S4, S6 | [`LFunction_eq_zero_re_of_isPrimitive`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L21) | `04d99e7edacf` | The definition adds primitivity, then quantifies over the point in the open strip. |
| S8–S10 | [`New.zeros_on_line`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L28) | `1a6cbd1d5e96` | Lean inserts the included section hypothesis at lines 21–23. The reflection proof in the packet explicitly assumes it. |
| S11–S13 | [`New.zeta_zeros_on_line`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L47) | `72b113a00619` | The same section hypothesis is the input of the zeta reflection argument. |

W49 S7 compares source-level challenge stubs. S14 compares the G and O source editions. This M1 ran the solution modules of G. The cover and its PDF retain the original editorial status. The live status and reader eligibility are recorded in the week’s metadata. *provenance: ai*

## 2026-W50

Edition `33940b2a3bc0001417beb6689497871af14e4fce2b7f8ebd65ec83bef666e792`. M1 inspected 31 declarations and replayed 24 named defining modules. Its type/value lists contain 2,964 direct constant entries and 44 distinct project constants. [Type output](../../../weekly/2026-W50/M1_TYPES.md) · [Commands and receipt](../../../weekly/2026-W50/MACHINE.md) · [Input inventory](../../../weekly/2026-W50/machine_inputs.json). *provenance: ai*

| Packet step | Declaration and source line | Type hash | Comparison of the mathematical qualifiers (AI) |
|---|---|---|---|
| S1 | [`New.zero_density_quadTwist`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean#L732) | `76e5b03b00f5` | The residue-class condition covers every prime in the class. The big-O exponent is 1−δ/2 and the exceptional height parameter in IsBadPrime is 1/2+9δ. |
| S2 | [`New.exists_entireL_quadTwist_ne_zero`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean#L796) | `7d9a470a1879` | The prime is chosen after H and β, then works for every character and every point with Re s ≥ β and |Im s| ≤ H. The class is a unit. |
| S3 | [`New.mem_integrableExpSet_of_summable_taylor`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Landau.lean#L47) | `14e0af2c596c` | The real random variable is measurable and everywhere nonpositive. Germ agreement, σ ≤ z and summability at σ are explicit assumptions. |
| S3 | [`New.exists_Ioi_subset_integrableExpSet_of_analyticAt`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Landau.lean#L160) | `f7ffd979c2fe` | The initial ray lies in the interior of convergence. Analyticity and right-neighborhood germ agreement produce some b < a whose open ray lies in the convergence set. |
| S4 | [`New.IsPolar.landau`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Landau.lean#L217) | `d11590b786e5` | The signs concern real x > β. Under IsPolar, β > 0 and eventual domination, r vanishes for complex ρ satisfying Re ρ > β. |
| S5 | [`New.entireL_ne_zero`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L131) | `759ecedf7ef5` | The character and its nonzero modulus are section parameters. The conclusion concerns the regularized entireL when Re s ≥ 1. |
| S6 | [`New.analyticOrderNatAt_entireL_eq_zero_iff`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L172) | `c9a801819282` | For each point the natural analytic order is zero exactly when the regularized entireL value is nonzero. |
| S6, S7 | [`New.LFunction_ne_zero_of_primeRemainder_le`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L37) | `6bb004b1728c` | The modulus is nonzero and divisible by 8. The class is 7 mod 8 and coprime to the modulus. For each prime in this class the remainder bound is eventual. Given ρ ≠ 1 and Re ρ > β > 1/2 the ordinary character L-function is nonzero. |

The nine source excerpts contain eight distinct project statements. The criterion occurs in two steps. Eighteen further direct, named project inputs discovered in this run have been added to the W50 inventory, including the quadratic character, its prime instance and generated proof auxiliaries. The W49 inventory gained twelve project constants and one pinned Aesop lemma. Each addition records its caller and its role. *provenance: ai*

## Superseded W50 edition

The round brief’s 42 declarations belong to W50 at atlas `7725d493d704`, edition `c02e27f976a2c0bcad47e6fa6f1c4d328d796a984e31eaf0e3c95503d9023793`. W50’s current seven-step reading plan names 31 declarations, with nine names in common. A separate query inspected all 42 archived names. Its original inventory omitted 28 direct inputs. The supplementary scope in the [archived receipt](M1_W50_archived.json.gz) names those constants. The receipt records the actual transcript for each of the 26 defining modules and identifies replays shared with current W49 or W50 on the same pinned installation. It does not change the historical packet’s status. *provenance: ai*
