# Target G reading map

Read from the five public statements toward their inputs. The labels G-001 through G-012 are stable atlas unit IDs. The prose gives informal readings of the cited declarations. A line count measures source size. Each weekly packet identifies its individual steps and records their editions. [Target pins](../README.md) · [Weekly packets](../../weekly/README.md) · [Upstream last-step table](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md#L9-L26).

[G-001](#g-001) uses [G-005](#g-005). [G-005](#g-005) brings together [G-002](#g-002), [G-004](#g-004), [G-006](#g-006), [G-007](#g-007) and [G-008](#g-008). [G-002](#g-002) and [G-004](#g-004) use the remainder of [G-003](#g-003). [G-006](#g-006) combines A ([G-009](#g-009)), B ([G-010](#g-010)) and C ([G-012](#g-012)). C in turn uses the twisted determinant inequality ([G-011](#g-011)) on the target lattice of [G-007](#g-007). The links below locate those calls.

### G-001

**Public statements and reflection.** [W49 packet](../../weekly/2026-W49/PACKET.md). The half-plane statement is the input to both reflections. The zeta statement gives Mathlib’s RH and the primitive-character statement specializes the general strip result.

| Lean declaration | Pinned source range | Code lines in range |
|---|---|---:|
| `RiemannZetaZerosOnLine`, `DirichletLNonvanishingRightOfHalf`, `DirichletLZerosOnLine`, `PrimitiveDirichletLZerosOnLine` | [Statements.lean:3–16](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L3-L16) | 11 |
| `riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`, `LFunction_eq_zero_re_of_isPrimitive` | [Main.lean:5–22](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L5-L22) | 6 |
| `New.zeros_on_line` | [New/Main.lean:28–42](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L28-L42) | 12 |
| `New.zeta_zeros_on_line` | [New/Main.lean:47–65](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L47-L65) | 16 |

### G-002

**One-sided criterion.** [W50 judging packet G-013](../../weekly/2026-W50/PACKET.md). Take β > 1/2, a positive multiple q₀ of 8, and a class d₀ coprime to q₀ with d₀ ≡ 7 modulo 8. A one-sided bound for every prime in that class excludes a zero at ρ ≠ 1 with Re ρ > β for each character modulo q₀. The pole calculation for the transform enters from G-003.

| Lean declaration | Pinned source range | Code lines in range |
|---|---|---:|
| `New.LFunction_ne_zero_of_primeRemainder_le` | [New/Reduction/Zeros/Criterion.lean:37–91](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L37-L91) | 49 |

### G-003

**The prime remainder and its poles.** The weighted sums define the remainder. The residue supplied to the criterion is expressed through the orders of the entire L-functions for the characters and their quadratic twists.

| Lean declaration | Pinned source range | Code lines in range |
|---|---|---:|
| `New.lambdaKResidueClass`, `New.lambdaKSum`, `New.logDerivMean`, `New.primeRemainder` | [New/Reduction/Zeros/PrimeError.lean:45–66](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L45-L66) | 8 |
| `New.isPolar_primeRemainder` | [New/Reduction/Zeros/PrimeError.lean:414–441](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L414-L441) | 27 |

### G-004

**Prime number theorem at the second cutoff.** For an odd prime d coprime to the nonzero modulus q, the absolute remainder is eventually bounded by the inverse of every natural power of log y. G-005 uses this at q₀ and at 1.

| Lean declaration | Pinned source range | Code lines in range |
|---|---|---:|
| `[Fact d.Prime]`, `[NeZero q]` | [New/Reduction/Zeros/PrimeNumberTheorem.lean:36–36](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L36) | 1 |
| `New.eventually_abs_primeRemainder_le` | [New/Reduction/Zeros/PrimeNumberTheorem.lean:217–228](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L217-L228) | 11 |
| `New.eventually_abs_primeRemainder_exp_le (applications)` | [New/Reduction/OneSidedBound.lean:95–105](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L95-L105) | 11 |

### G-005

**One-sided bound and the half-plane conclusion.** The main inequality and the identity for the total remainder in G-007 bound the value at the first cutoff. The argument uses G-004 at the second cutoff and data from G-008. New.grh applies G-002 at the induced modulus 18480q, then returns to χ.

| Lean declaration | Pinned source range | Code lines in range |
|---|---|---:|
| `New.Data.primeRemainder_le` | [New/Reduction/OneSidedBound.lean:33–67](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L33-L67) | 33 |
| `New.eventually_exists_data_scales` | [New/Reduction/OneSidedBound.lean:74–91](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L74-L91) | 16 |
| `New.eventually_primeRemainder_le_rpow` | [New/Reduction/OneSidedBound.lean:200–235](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L200-L235) | 35 |
| `New.grh` | [New/Reduction/OneSidedBound.lean:239–267](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L239-L267) | 23 |

### G-006

**Main inequality.** For data D, m times the total remainder is bounded above by f a (log b)⁵. The proof uses B at line 94, the two parts of A at lines 101 and 126, and C at line 134.

| Lean declaration | Pinned source range | Code lines in range |
|---|---|---:|
| `New.star_inequality` | [New/Reduction/MainInequality.lean:87–156](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L156) | 60 |

### G-007

**Prime sums and the target lattice.** The remainder identity in G-005 separates the contributions at the two cutoffs. The target lattice uses the twist maps and their integral forms. Its volume is the chain determinant.

| Lean declaration | Pinned source range | Code lines in range |
|---|---|---:|
| `New.Data.totalRemainder_eq` | [New/Reduction/PrimeSums.lean:177–182](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L177-L182) | 6 |
| `New.Data.targetLattice` | [New/Reduction/IntegralTargetForms.lean:64–83](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/IntegralTargetForms.lean#L64-L83) | 19 |
| `New.Data.volume_targetLattice`, `New.Data.injective_lift_targetLattice` | [New/Reduction/IntegralTargetForms.lean:108–116](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/IntegralTargetForms.lean#L108-L116) | 6 |

### G-008

**Data and scales.** The data package records the scales, ranks, primes and arithmetic constraints used by the main inequality. Existence for every sufficiently large integer x supplies G-005 with the necessary parameters.

| Lean declaration | Pinned source range | Code lines in range |
|---|---|---:|
| `New.Data` | [New/Reduction/Data/AdmissibleData.lean:77–165](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L77-L165) | 45 |
| `New.eventually_exists_data` | [New/Reduction/Data/Existence.lean:898–923](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L898-L923) | 25 |

### G-009

**Theorem A.** The short integral ramified forms span the source. For a family in the images of the indicated translates of integral forms, the lattice index has the stated uniform bound.

| Lean declaration | Pinned source range | Code lines in range |
|---|---|---:|
| `New.Data.span_short_integralRamified_eq_top` | [New/Reduction/ShortAndEnough.lean:254–286](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L254-L286) | 28 |
| `New.Data.indexLe_normalizedPoincare` | [New/Reduction/ShortAndEnough.lean:373–379](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L373-L379) | 6 |

### G-010

**Theorem B.** There is a set of translates with controlled cardinality times source dimension. Together their images span at least (1 − 4/b²) times the target dimension.

| Lean declaration | Pinned source range | Code lines in range |
|---|---|---:|
| `New.Data.enough_forms` | [New/Reduction/ShortAndEnough.lean:448–453](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L448-L453) | 6 |

### G-011

**The twist identity and its inequality.** The proof factors the Gram determinant with a twist chosen for each prime (lines 491–498) and applies the height bound in the product formula. Its exported conclusion is the nonnegativity inequality used by G-012.

| Lean declaration | Pinned source range | Code lines in range |
|---|---|---:|
| `New.TwistedLattice.covolume_add_index_nonneg` | [New/Reduction/Lattices/TwistedLattice.lean:477–508](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L477-L508) | 30 |

### G-012

**Theorem C.** For an independent family occupying the required share of the target, the covolume bound plus twice the index bound is at least the stated multiple of the target dimension. Lines 239–242 apply G-011 after choosing twists and a completion to a basis.

| Lean declaration | Pinned source range | Code lines in range |
|---|---|---:|
| `New.Data.integral_forms_long` | [New/Determinant/Twist/LongForms.lean:214–248](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L214-L248) | 32 |

## Reading the upstream qualifications

- **Seesaw.** The existential scalar belongs to ℂˣ. The equality allows the composite lift applied to a form to vanish. [Guide, seesaw](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md#L57) · [New.Data.seesaw_identity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/SeesawIdentity.lean#L624-L628).
- **Exchange around a square.** The numerator κ is existential. The statement gives nonvanishing for the denominator c and leaves the value and nonvanishing of κ open. [Guide, square](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md#L61) · [New.Exchange.one_square_identity_of_isEdgeFamily](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/OneSquare.lean#L965-L996).
- **Galois compatibility.** For each positive tolerance, the coefficient bound holds eventually in the specified Frobenius filter. At a split place the local condition is annihilation by the Hecke polynomial. The guide describes the limits of this formulation, including the absence of a constructed Weil–Deligne representation. [Guide, Galois input](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md#L30) · [New.GaloisRep.Attached and IsCompatibleAt](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/AttachedRepresentations.lean#L62-L87).
- **Global automation.** Lib/Speed changes instance priorities and simp rules. The guide reports a test with the file emptied on Lean 4.33.1. The weekly target pins Lean 4.35.0. Statements.lean imports Mathlib directly. [Guide, global settings](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md#L139-L147) · [Settings and New.isEmpty_iff_isVoid](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Speed.lean#L13-L77) · [Public definitions import](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L1).

## Counting convention

Each table entry counts physical lines with source code in the cited interval. Different rows can point to the same source. For the two whole-tree totals and the counting script see the [target register](../README.md).
