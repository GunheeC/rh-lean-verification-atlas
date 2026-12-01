# 2026-W53 · The main inequality for an admissible datum

Draft pending M1 before owner judging. The editorial reading budget is 3–4 hours. The Lean excerpts reproduce declaration headers from pinned G; M1 type output belongs in the [machine record](M1_TYPES.md).
*provenance: ai*

RH.1.4 uses RH.2 at the integer cutoff. This week fixes an admissible datum and compares an upper bound for a Gram determinant with the lower bound for that same family. Track the index coefficient and the dimension lost when choosing independent vectors. [Target G map](../../targets/G/MAP.md)
*provenance: ai*

Pinned G source `72fead102f663d5c7a407964a13dc0cf9d977207` · Atlas skeleton revision `7725d493d7046052b2f4e2ee22c6cc022a260b42`.
*provenance: ai*

## Inputs and background

Assume the admissible datum and its scale inequalities. A supplies short spanning forms and an index bound; B bounds the translate count while retaining most of the target dimension; C supplies a lower bound for a sufficiently large independent family. Their hypotheses are given separately in the steps. Their proofs lie outside this packet. [Admissible data](../../skeleton/nodes/RH.2.D.json) · [Twisted lattice](../../skeleton/nodes/RH.2.T.json)
*provenance: ai*

<!-- step G-016-S1 -->

## G-016-S1 · The main inequality

Node [RH.2](../../skeleton/nodes/RH.2.json) · assembly · drafted
*provenance: ai*

**Statement.** Fix parameters P and an admissible datum D : Data P. Write m for its number of lifts, f for the number of infinite places, a for the long order, b for the weight scale and R for its signed total remainder. Then mR ≤ fa(log b)⁵. This is a bound for the supplied datum. Constructing D at the required cutoffs is a separate existence step. (`New.star_inequality`, `grh/src/New/Reduction/MainInequality.lean:82–88`; `New.Data.totalRemainder`, `grh/src/New/Reduction/PrimeSums.lean:71–73`.)
*provenance: ai*

**Proof sketch.** Use B to choose few translates whose images fill at least (1−4/b²) of the target dimension d. A(a) supplies a spanning set of short integral source forms. Select a basis of size n from their translated images. Let H be the main amount, E=fa(log b)⁴ and I=10 log(1+2b²) fa(log b)³. Hadamard and A(b) give bounds n(H−mR+E) on the log squared covolume and dI on the index. C bounds their combination below by d(H−3E), with coefficient two on the index. Since n≤d and H+E≥0, this comparison gives n·mR≤d(4E+2I). The scale bounds give d/2≤n, d>0 and |2(4E+2I)|≤fa(log b)⁵. Division by n finishes. A, B and C are statement inputs here. (`New.star_inequality`, `grh/src/New/Reduction/MainInequality.lean:89–156`.)
*provenance: ai*

`New.star_inequality` · [grh/src/New/Reduction/MainInequality.lean:87–88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L88)
*provenance: ai*

```lean
theorem star_inequality {P : Parameters} (D : Data P) :
    D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5
```

**Question.** Read the binder D : Data P in the pinned statement. Which quantities in mR ≤ fa(log b)⁵ depend on that supplied D? What separate existence statement would be needed to use the bound at an arbitrarily prescribed sufficiently large integer cutoff?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-016-S2 -->

## G-016-S2 · Subtract the expected contribution at two cutoffs

Node [RH.2.6](../../skeleton/nodes/RH.2.6.json) · computation · drafted
*provenance: ai*

**Statement.** For D use R for the total remainder and Rq(z) for the normalized prime remainder. Write A=|Φa|, B=|Φb| and q=q₀; x and x₁ are the two cutoffs and a is the long order. Then R=a[B(Rq(x)−Rq(x₁))+A R₁(x₁)]. (`New.Data.sum_aPlaces_primeSum`, `grh/src/New/Reduction/PrimeSums.lean:132–182`)
*provenance: ai*

**Proof sketch.** Interchange the finite place and integer sums. Apply the normalized identity at (1,x₁), (q,x) and (q,x₁); cq cancels in the difference. The remaining main term is a[A(log x₁+c₁)+B(log x−log x₁)/φ(q)]. The mean of log κ contributes the same term after multiplying the expected value by A, since f=Aφ(q). Subtract to get the displayed equality. (`New.Data.sum_aPlaces_primeSum`, `grh/src/New/Reduction/PrimeSums.lean:132–182`)
*provenance: ai*

`New.Data.totalRemainder_eq` · [grh/src/New/Reduction/PrimeSums.lean:177–180](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L177-L180)
*provenance: ai*

```lean
lemma totalRemainder_eq :
    D.totalRemainder =
      D.a * (#D.bPlaces * (primeRemainder P.d P.q₀ D.x - primeRemainder P.d P.q₀ D.x₁) +
        #D.aPlaces * primeRemainder P.d 1 D.x₁)
```

`New.Data.card_aPlaces_mul_mainPrimeSum` · [grh/src/New/Reduction/PrimeSums.lean:165–168](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L165-L168)
*provenance: ai*

```lean
lemma card_aPlaces_mul_mainPrimeSum :
    #D.aPlaces * D.mainPrimeSum =
      D.a * (#D.aPlaces * (D.logX₁ + (logDerivMean P.d 1 1).re) +
        #D.bPlaces * ((D.logX - D.logX₁) / P.q₀.totient))
```

**Question.** Using q=q₀ and the two cutoff values x,x₁, expand R/a with its multiplicities |Φa| and |Φb|. Where does subtraction at x₁ remove the q-dependent constant, and which main term is cancelled by |Φa| times the expected value?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-016-S3 -->

## G-016-S3 · Theorem A. Short integral forms and their index

Node [RH.2.A](../../skeleton/nodes/RH.2.A.json) · appeal-to-input · statement-only
*provenance: ai*

**Statement.** Write H for the main amount, R for the total remainder and b for the weight. Integral ramified source forms whose untwisted lifts under every translated normalized Poincaré map have squared norm at most exp(H−mR+fa(log b)⁴) at every complex automorphism span the source. For any finite set t of translates, if every member of a finite target family comes from an integral source form under one of these translates, its logarithmic index is at most 2|t|·dim(source)·fa(log b)³.
*provenance: ai*

**Use as an input.** A(a) supplies the span of the set of integral ramified forms that are short simultaneously for every translate and complex automorphism. A(b) charges 2|t| dim(source)·fa(log b)³ for a finite family from the translated images of integral ramified forms. In New.star_inequality the first statement is used at grh/src/New/Reduction/MainInequality.lean:98–109, the second at lines 120–129. Read both as inputs here.
*provenance: ai*

`New.Data.span_short_integralRamified_eq_top` · [grh/src/New/Reduction/ShortAndEnough.lean:254–257](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L254-L257)
*provenance: ai*

```lean
theorem span_short_integralRamified_eq_top :
    span ℂ {φ ∈ D.integralRamified | ∀ (s : D.chosenGL) (σ : ℂ ≃+* ℂ),
      (D.Θ 1 (D.normalizedPoincare s φ)).normSqAt σ ≤
        exp (D.mainAmount - D.m * D.totalRemainder + D.f * D.a * D.logB ^ 4)} = ⊤
```

`New.Data.indexLe_normalizedPoincare` · [grh/src/New/Reduction/ShortAndEnough.lean:373–375](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L373-L375)
*provenance: ai*

```lean
theorem indexLe_normalizedPoincare (t : Finset D.chosenGL) {n : ℕ} {y : Fin n → D.targetForms}
    (hy : ∀ i : Fin n, ∃ s ∈ t, y i ∈ D.normalizedPoincare s '' D.integralRamified) :
    D.targetLattice.IndexLe y (#t * finrank ℂ D.ramifiedSourceForms * (2 * D.errorUnit))
```

**Question.** Keep the two quantifier patterns apart. Which single source set must satisfy all size tests in A(a)? In A(b) may the chosen translate depend on the family member, and which factor then pays for the number of translates?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-016-S4 -->

## G-016-S4 · Theorem B. A few translates nearly span

Node [RH.2.B](../../skeleton/nodes/RH.2.B.json) · appeal-to-input · statement-only
*provenance: ai*

**Statement.** The target dimension d is positive. For weight b there exists a finite set t of translates such that |t|·dim(source) ≤ 5d·log(1+2b²), while the sum of the images of the corresponding Poincaré maps has dimension at least (1−4/b²)d.
*provenance: ai*

**Use as an input.** B supplies one t with a lower bound on the span and an upper bound on the count times the ramified source dimension. New.star_inequality unpacks both bounds with positivity of the target dimension at grh/src/New/Reduction/MainInequality.lean:91–94. It uses that same t for basis extraction at lines 104–113 and for the index at lines 120–129.
*provenance: ai*

`New.Data.enough_forms` · [grh/src/New/Reduction/ShortAndEnough.lean:448–452](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L448-L452)
*provenance: ai*

```lean
theorem enough_forms :
    0 < D.targetDim ∧
    ∃ t : Finset D.chosenGL,
      #t * finrank ℂ D.ramifiedSourceForms ≤ 5 * D.targetDim * log (1 + 2 * D.b ^ 2) ∧
      (1 - 4 / D.b ^ 2) * D.targetDim ≤ finrank ℂ ↥(⨆ s ∈ t, (D.normalizedPoincare s).range)
```

**Question.** Write the positivity, upper count and lower dimension clauses of B. Which two inequalities must hold for the same finite set t? If two different sets separately met the two inequalities, which later estimate on the selected family would lose its justification?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-016-S5 -->

## G-016-S5 · Select independent translated images

Node [RH.2.1](../../skeleton/nodes/RH.2.1.json) · assembly · drafted
*provenance: ai*

**Statement.** Fix admissible data D. Let X be its ramified source, d its target dimension and b its weight scale. A(a) supplies a spanning set S of short integral vectors in X. For the finite set t of group elements given by B, there are n independent vectors in the union of the images of S, one image for each translate in t, with (1−4/b²)d ≤ n ≤ d. (`New.star_inequality`, `grh/src/New/Reduction/MainInequality.lean:89–113`)
*provenance: ai*

**Proof sketch.** The span of a union of linear images of S is the sum of their spans. Each span is the entire range of the associated map because S spans X. Select a basis of this sum from the union itself. Its size is the dimension bounded below by B, and independence gives the upper bound in the ambient target. (`New.star_inequality`, `grh/src/New/Reduction/MainInequality.lean:89–113`)
*provenance: ai*

`New.star_inequality` · [grh/src/New/Reduction/MainInequality.lean:87–88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L88)
*provenance: ai*

```lean
theorem star_inequality {P : Parameters} (D : Data P) :
    D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5
```

**Question.** Prove that the span of the union of the translated images of the short set equals the sum of the full ranges in B. Why choose a basis from this union itself? Identify the properties of its members that an arbitrary basis of that span need not retain.
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-016-S6 -->

## G-016-S6 · Theorem C. A lower bound for long integral forms

Node [RH.2.C](../../skeleton/nodes/RH.2.C.json) · appeal-to-input · statement-only
*provenance: ai*

**Statement.** Let d be the target dimension, H the main amount, b the weight and y a complex-linearly independent family of n target forms with n ≥ (1−4/b²)d. Suppose the logarithmic index is at most δ and the absolute Gram determinant of the untwisted lifts is at most exp(c) at every conjugate. Then d·(H−3fa(log b)⁴) ≤ c+2δ.
*provenance: ai*

**Use as an input.** New.Data.integral_forms_long (grh/src/New/Determinant/Twist/LongForms.lean:214–217) is the lower-bound input for this same y. In New.star_inequality (grh/src/New/Reduction/MainInequality.lean:114–134), its covolume argument is n(H−mR+E), its index argument is dI, and its conclusion is d(H−3E) ≤ n(H−mR+E)+2dI. Here E=fa(log b)⁴ and I=10log(1+2b²)fa(log b)³.
*provenance: ai*

`New.Data.integral_forms_long` · [grh/src/New/Determinant/Twist/LongForms.lean:214–217](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L214-L217)
*provenance: ai*

```lean
theorem integral_forms_long {n : ℕ} {y : Fin n → D.targetForms} {δ c : ℝ}
    (hy : LinearIndependent ℂ y) (hn : (1 - 4 / D.b ^ 2) * D.targetDim ≤ n)
    (hδ : D.targetLattice.IndexLe y δ) (hc : D.targetLattice.CovolumeLe y c) :
    D.targetDim * (D.mainAmount - 3 * (D.f * D.a * D.logB ^ 4)) ≤ c + 2 * δ
```

**Question.** For the selected independent family y, identify which hypothesis of C is certified by its size, which by Hadamard at every conjugate, and which by A(b). On which side of the comparison does twice the logarithmic index occur?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-016-S7 -->

## G-016-S7 · Compare one family and cancel the main term

Node [RH.2.2](../../skeleton/nodes/RH.2.2.json) · inequality · drafted
*provenance: ai*

**Statement.** For fixed D put H = mainAmount, R = totalRemainder, m = number of lifts, E = fa(log b)⁴ and I = 10 log(1+2b²)·fa(log b)³. Here f counts infinite places and a is the long order. If y is the selected family of n vectors and d is the target dimension, its log squared covolume is bounded by n(H−mR+E) and its index by dI. These bounds give mR ≤ fa(log b)⁵. (`New.star_inequality`, `grh/src/New/Reduction/MainInequality.lean:114–156`)
*provenance: ai*

**Proof sketch.** Hadamard applied at each conjugate gives the covolume bound. For the index use A(b) and the count in B. C now gives d(H−3E) ≤ n(H−mR+E)+2dI. Since H+E ≥ 0 and n ≤ d, subtraction yields n·mR ≤ d(4E+2I). The scale bound 4/b² ≤ 1/2 gives 0 < d ≤ 2n. Replace the error by its absolute value and use |2(4E+2I)| ≤ fa(log b)⁵ before cancelling n. No sign is needed for R. (`New.star_inequality`, `grh/src/New/Reduction/MainInequality.lean:114–156`)
*provenance: ai*

`New.star_inequality` · [grh/src/New/Reduction/MainInequality.lean:87–88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L88)
*provenance: ai*

```lean
theorem star_inequality {P : Parameters} (D : Data P) :
    D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5
```

**Question.** From the comparison in C derive n·mR ≤ d(4E+2I), recording the sign needed when replacing n by d. Derive n>0 from B and the scale bound. How does the absolute error estimate justify the last division even if the remainder R is negative?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

## Scope of a verdict

A positive verdict concerns the stated step and its correspondence to the cited G declaration. Input proofs and other nodes have separate records. After M1 passes, the owner enters each verdict and actual reading time in the [verdict form](VERDICTS.md).
*provenance: ai*
