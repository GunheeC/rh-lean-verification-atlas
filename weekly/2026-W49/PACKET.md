# 2026-W49 · What exactly do the five theorems say?

**Draft for the owner · 30 November–6 December 2026 · about 3 hours.** Target G, readable edition `grh/`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`. Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Packet review by Claude is pending.

## This week

Read the five public statements as assertions about zeros of zeta and Dirichlet L-functions. Trace how nonvanishing to the right of the critical line implies the stated conclusions by reflection.

**Place in the proof.** Read from the public exports in Main through the two reflection lemmas to the common input `New.grh`. The [target G map](../../targets/G/MAP.md) continues to the one-sided criterion, the prime remainder, the main inequality, Theorems A–C and the twist identity. [G · INDEX:15–23](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md#L15-L23)

**Inputs and conventions.** The mathematical prose in each step is an informal reading; the linked Lean lines fix its meaning. Assume the half-plane input `New.grh` (S3, S6). Accept the G Lib results about induction, Euler factors and zero symmetry (S5, S9) and the named Mathlib definitions and results cited at their point of use. S1–S7 concern statements and inputs; S8–S13 follow the two conditional proofs; S14 checks the edition comparison. Background topics are complex analytic continuation, a simple pole and its residue, and Dirichlet characters and their conductors.

<!-- step G-001-S1 -->

### G-001-S1 · Which zeros does RH quantify over?

*definition-unfolding* · For any complex $s$, assume $\zeta(s)=0$, $s\ne-2(n+1)$ for every natural $n$, and $s\ne1$. The conclusion is $\Re s=1/2$. Compare the binders of `RiemannZetaZerosOnLine` with Mathlib’s `RiemannHypothesis`. The negative even integers are actual zeros by `riemannZeta_neg_two_mul_nat_add_one`.

**Reader question.** Do the two predicates express classical RH with the same exceptions? Is zero excluded by the negative-even condition, or does it require a separate argument in S11?

[Statements 3–4](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L3-L4)

```lean
def RiemannZetaZerosOnLine : Prop :=
  ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2
```

[RiemannZeta 185–186](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L185-L186)

```lean
def RiemannHypothesis : Prop :=
  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2
```

**Sources** [RiemannZeta 173–174](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L173-L174)

<!-- /step -->

<!-- step G-001-S2 -->

### G-001-S2 · Identify the continued zeta function

*appeal-to-input* · Mathlib defines `riemannZeta` from the even Hurwitz zeta at parameter zero. The shifted series gives $\sum_{n\ge1}n^{-s}$ for $\Re s>1$; `analyticOn_riemannZeta` gives analyticity off 1 and `riemannZeta_residue_one` gives the punctured limit $(s-1)\zeta(s)\to1$. The total Lean function assigns $(\gamma-\log(4\pi))/2\ne0$ at 1, with $\gamma$ Euler’s constant.

**Reader question.** Which hypothesis licenses the series? Why does excluding 1 lose no classical zero, and what independent fact does Mathlib give about its assigned value?

[RiemannZeta 214–215](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L214-L215)

```lean
theorem zeta_eq_tsum_one_div_nat_add_one_cpow {s : ℂ} (hs : 1 < re s) :
    riemannZeta s = ∑' n : ℕ, 1 / (n + 1 : ℂ) ^ s := by
```

**Sources** [RiemannZeta 121](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L121) · [RiemannZeta 146–148](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L146-L148) · [RiemannZeta 242–243](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L242-L243) · [ZetaAsymp 418–420](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/Harmonic/ZetaAsymp.lean#L418-L420) · [ZetaAsymp 442–443](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/Harmonic/ZetaAsymp.lean#L442-L443)

<!-- /step -->

<!-- step G-001-S3 -->

### G-001-S3 · Read the half-plane quantifiers

*definition-unfolding* · For each $N\ge1$, every character $\chi$ modulo $N$, and $\Re s>1/2$, the half-plane proposition asserts $L(\chi,s)\ne0$ under $\chi\ne1\lor s\ne1$. Here $1$ denotes the principal character. Mathlib’s `LFunction` is a finite Hurwitz-zeta sum times $N^{-s}$, agrees with the Dirichlet series for $\Re s>1$, and is differentiable when $s\ne1\lor\chi\ne1$. For the principal character at 1 the construction still assigns a complex value; its classical pole has residue $\prod_{p\mid N}(1-1/p)$. The proposition omits that pair.

**Reader question.** Does the disjunction retain nonprincipal characters at 1 and the principal character away from 1? Where does the definition include imprimitive characters?

[Statements 6–8](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L6-L8)

```lean
def DirichletLNonvanishingRightOfHalf : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0
```

**Sources** [DirichletContinuation 59–60](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L59-L60) · [ZMod 85–86](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/ZMod.lean#L85-L86) · [DirichletContinuation 74–76](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L74-L76) · [DirichletContinuation 91–93](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L91-L93) · [DirichletContinuation 179–183](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L179-L183)

<!-- /step -->

<!-- step G-001-S4 -->

### G-001-S4 · Separate the two strip statements

*definition-unfolding* · Both conclusions concern a zero with $0<\Re s<1$. The first quantifies over all characters and the second adds `χ.IsPrimitive`, meaning that the conductor equals the modulus. Specializing the first requires no use of the added hypothesis.

**Reader question.** Do both strict strip inequalities survive specialization? Which argument in the primitive export is deliberately unused?

[Statements 10–16](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L10-L16)

```lean
def DirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2

def PrimitiveDirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), χ.IsPrimitive →
    ∀ s : ℂ, 0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
```

**Sources** [Basic 290–293](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/DirichletCharacter/Basic.lean#L290-L293) · [src/Main 21–22](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L21-L22)

<!-- /step -->

<!-- step G-001-S5 -->

### G-001-S5 · Account for the imprimitive Euler factors

*appeal-to-input* · In `New.exists_isPrimitive_changeLevel_eq`, $\chi$ is induced by a primitive $\psi$ of a divisor modulus. Away from the principal pole, `LFunction_changeLevel` multiplies $L(\psi,s)$ by $\prod_{p\mid N}(1-\psi(p)p^{-s})$. Target G’s Lib lemma says that product is nonzero for $\Re s\ne0$. A vanishing factor would force $\psi(p)=p^s$; conjugation and inversion then give $p^{\Re s}=p^{-\Re s}$ and $\Re s=0$.

**Reader question.** Do these factors change the zeros for $\Re s>1/2$? Does this justify interpreting S3 as the half-plane form of Dirichlet GRH, including induced characters?

[ZeroSymmetry 24–25](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/ZeroSymmetry.lean#L24-L25)

```lean
lemma New.prod_euler_factor_ne_zero {M : ℕ} {s : ℂ} (h_re : s.re ≠ 0) :
    ∏ p ∈ M.primeFactors, (1 - χ p * (p : ℂ) ^ (-s)) ≠ 0 := by
```

**Sources** [ZeroSymmetry 26–38](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/ZeroSymmetry.lean#L26-L38) · [ZeroSymmetry 40–46](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/ZeroSymmetry.lean#L40-L46) · [DirichletContinuation 149–152](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L149-L152)

<!-- /step -->

<!-- step G-001-S6 -->

### G-001-S6 · Match the five exports to their inputs

*assembly* · The first two exports give Mathlib RH and its explicit zeta predicate. The third is the all-character half-plane assertion itself, the fourth reflects that assertion into the open strip, and the fifth restricts the fourth to primitive characters. The upstream input taken as given is exactly `New.grh : DirichletLNonvanishingRightOfHalf`.

**Reader question.** Can you pair each of the five theorem types with S1, S3 or S4, and locate every use of `New.grh`?

[src/Main 5](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L5)

```lean
theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh
```

[src/Main 8](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L8)

```lean
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := riemannHypothesis
```

[src/Main 13](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L13)

```lean
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf := New.grh
```

[src/Main 17](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L17)

```lean
theorem LFunction_eq_zero_re : DirichletLZerosOnLine := New.zeros_on_line New.grh
```

[src/Main 21–22](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L21-L22)

```lean
theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine :=
  fun N _ χ _ ↦ LFunction_eq_zero_re N χ
```

**Sources** [OneSidedBound 237–239](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L237-L239)

<!-- /step -->

<!-- step G-001-S7 -->

### G-001-S7 · Read the Comparator specification

*assembly* · `Challenge` imports `Statements` and gives five declarations with placeholder proofs. The configuration names `Challenge` and `Main`, selects those same five names, lists no extra definitions, permits three axioms, and enables nanoda. The list specifies an allowed set. A separate run is needed to report any actual outcome.

**Reader question.** Do the five types in Challenge match the exports? Does the configuration distinguish a specification from a check result?

[Challenge 7–8](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/Challenge.lean#L7-L8)

```lean
theorem riemannHypothesis : RiemannHypothesis := by
  sorry
```

**Sources** [Challenge 1–5](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/Challenge.lean#L1-L5) · [Challenge 10–20](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/Challenge.lean#L10-L20) · [comparator.json 1–18](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/comparator.json#L1-L18)

<!-- /step -->

<!-- step G-001-S8 -->

### G-001-S8 · Exclude the endpoints before reflecting

*case-split* · In `New.zeros_on_line` the section variable $h$ is the half-plane hypothesis. Take a character and a zero in the open strip. The upper strip inequality gives $s\ne1$. The lower one gives $s\ne0$, hence $1-s\ne1$; it also gives $\Re s\ne0$.

**Reader question.** Which of `h_pos` and `h_lt` rules out each endpoint? Why are both available even for the principal character?

[New/Main 28–31](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L28-L31)

```lean
lemma New.zeros_on_line : DirichletLZerosOnLine := by
  intro N _ χ s h_pos h_lt h_zero
  have hs0 : 1 - s ≠ 1 := by aesop
  have hs1 : s ≠ 1 := by aesop
```

**Sources** [New/Main 21–23](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L21-L23) · [Statements 10–12](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L10-L12)

<!-- /step -->

<!-- step G-001-S9 -->

### G-001-S9 · Reflect a Dirichlet zero

*appeal-to-input* · Write $\Gamma_{\mathbb R}(s)=\pi^{-s/2}\Gamma(s/2)$. The even gamma factor uses $s$ and the other parity uses $s+1$. Both arguments have positive real part here. The primitive functional equation relates the completions for $\chi$ and $\chi^{-1}$ (`IsPrimitive.completedLFunction_one_sub`). The Lib symmetry lemma for an arbitrary character states that $L(\chi,s)=0$, $\Re s\ne0$, $s\ne1$ imply either a zero of its gamma factor or $L(\chi^{-1},1-s)=0$. Nonvanishing of the gamma factor eliminates the first alternative.

**Reader question.** Does `resolve_left` remove exactly the gamma alternative? Check the inverse character, the reflected point and all three hypotheses of the Lib lemma.

[New/Main 34–37](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L34-L37)

```lean
  have h_gamma : χ.gammaFactor s ≠ 0 := by
    grind [gammaFactor, Gammaℝ_ne_zero_of_re_pos, add_re, one_re]
  have h_zero' : LFunction χ⁻¹ (1 - s) = 0 :=
    (gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero χ s h_pos.ne' hs1 h_zero).resolve_left h_gamma
```

**Sources** [DirichletContinuation 206–207](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L206-L207) · [Deligne 46](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Analysis/SpecialFunctions/Gamma/Deligne.lean#L46) · [Deligne 69–74](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Analysis/SpecialFunctions/Gamma/Deligne.lean#L69-L74) · [DirichletContinuation 283–284](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L283-L284) · [ZeroSymmetry 61–65](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/ZeroSymmetry.lean#L61-L65)

<!-- /step -->

<!-- step G-001-S10 -->

### G-001-S10 · Squeeze the real part in the strip

*inequality* · If $\Re s>1/2$, applying $h$ to $(\chi,s)$ contradicts the original zero. Applying $h$ to $(\chi^{-1},1-s)$ gives the same upper bound for $1-\Re s$. Thus $\Re s\le1/2$ and $1-\Re s\le1/2$ together force equality.

**Reader question.** Where are the pole exceptions supplied on the two calls to $h$, and how does rewriting `sub_re` reverse the second bound on $\Re s$?

[New/Main 39–42](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L39-L42)

```lean
  have h_le : s.re ≤ 1 / 2 := le_of_not_gt fun hlt ↦ h N χ s hlt (.inr hs1) h_zero
  have h_le' : (1 - s).re ≤ 1 / 2 := le_of_not_gt fun hlt ↦ h N χ⁻¹ (1 - s) hlt (.inr hs0) h_zero'
  rw [sub_re, one_re] at h_le'
  linarith
```

**Sources** [New/Main 29–31](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L29-L31)

<!-- /step -->

<!-- step G-001-S11 -->

### G-001-S11 · Exclude every gamma pole in the zeta case

*case-split* · `New.zeta_zeros_on_line` starts with a zero of $\zeta$ satisfying S1. Since $\zeta(0)=-1/2$, it has $s\ne0$. Mathlib assigns $\Gamma_{\mathbb R}(s)=0$ exactly at $s=-2n$ for $n\ge0$ (the classical poles). Split $n=0$ from $n=m+1$; the first contradicts $s\ne0$, the second contradicts the explicit hypothesis about trivial zeros.

**Reader question.** Does the split cover 0 as well as every strictly negative even integer without assuming the zero starts in the strip?

[New/Main 47–53](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L47-L53)

```lean
lemma New.zeta_zeros_on_line : RiemannZetaZerosOnLine := by
  intro s h_zero h_nontriv hs1
  have hs0 : s ≠ 0 := by grind [riemannZeta_zero]
  -- The poles of `Gammaℝ` are `0, -2, -4, …`, all excluded.
  have h_gamma : Gammaℝ s ≠ 0 := by
    intro h_pole
    obtain ⟨_ | n, rfl⟩ := Gammaℝ_eq_zero_iff.1 h_pole <;> grind
```

**Sources** [RiemannZeta 151–152](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L151-L152) · [Deligne 76–77](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Analysis/SpecialFunctions/Gamma/Deligne.lean#L76-L77)

<!-- /step -->

<!-- step G-001-S12 -->

### G-001-S12 · Pass through the completed zeta function

*appeal-to-input* · Let $\Lambda$ denote Mathlib’s `completedRiemannZeta`. At $s\ne0$ the quotient formula is $\zeta(s)=\Lambda(s)/\Gamma_{\mathbb R}(s)$. S11 permits cancellation to obtain $\Lambda(s)=0$. The functional equation $\Lambda(1-s)=\Lambda(s)$ and $1-s\ne0$ give $\zeta(1-s)=0$ by the quotient formula at $1-s$.

**Reader question.** Why is a nonzero denominator needed in the first inference, while the return from a zero numerator uses `zero_div` even for a totalized denominator?

[New/Main 55–59](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L55-L59)

```lean
  have h_completed : completedRiemannZeta s = 0 := by
    simpa [riemannZeta_def_of_ne_zero hs0, h_gamma] using h_zero
  have h_zero' : riemannZeta (1 - s) = 0 := by
    simp [riemannZeta_def_of_ne_zero (sub_ne_zero.2 hs1.symm), completedRiemannZeta_one_sub,
      h_completed]
```

**Sources** [RiemannZeta 68](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L68) · [RiemannZeta 154–156](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L154-L156) · [RiemannZeta 106–108](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L106-L108)

<!-- /step -->

<!-- step G-001-S13 -->

### G-001-S13 · Apply the modulus-one character twice

*inequality* · For the unique character modulo 1, `LFunction_modOne_eq` identifies its function with $\zeta$. At a zero $z\ne1$ this specialization of $h$ gives $\Re z\le1/2$. Use it at $s$ and $1-s$; the second pole exclusion now follows from $s\ne0$. The two bounds again imply $\Re s=1/2$.

**Reader question.** Which earlier fact licenses the exception at each point, and exactly where do the two inequalities yield Mathlib RH via the first export?

[New/Main 61–65](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L61-L65)

```lean
  have h_le (z : ℂ) (hz1 : z ≠ 1) (hz : riemannZeta z = 0) : z.re ≤ 1 / 2 :=
    le_of_not_gt fun hlt ↦ h 1 1 z hlt (.inr hz1) (by simpa using hz)
  have h_upper : s.re ≤ 1 / 2 := h_le s hs1 h_zero
  have h_lower : 1 - s.re ≤ 1 / 2 := by simpa using h_le (1 - s) (by simpa using hs0) h_zero'
  linarith
```

**Sources** [DirichletContinuation 66–68](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L66-L68) · [src/Main 5](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L5) · [Statements 3–4](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L3-L4)

<!-- /step -->

<!-- step G-001-S14 -->

### G-001-S14 · Compare the two editions

*assembly* · Compare the four definitions in G’s `Statements.lean` and the five theorem types (discard proof bodies only for the type comparison). Follow the [machine comparison](comparison.md) from O to G and inspect the declaration-level Mathlib diffs. The machine diff finds identical statement files and five identical theorem headers with different proof terms. Among the 31 selected Mathlib declarations the definition bodies and theorem types agree. Only the proofs of `riemannZeta_zero` and `DirichletCharacter.LFunction_changeLevel` differ.

**Reader question.** Do the raw differences support the crosswalk for RH, the pole conventions and the gamma factor? Identify any difference in declaration text, line coordinates or proof bodies.

[src/Main 8](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L8)

```lean
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := riemannHypothesis
```

**Sources** [O Statements 3–16](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L3-L16) · [O Main 4–12](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4-L12) · [Statements 3–16](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L3-L16) · [O RiemannZeta 185–186](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L185-L186) · [RiemannZeta 185–186](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L185-L186)

<!-- /step -->

## Scope of a positive check

A positive reading of these steps would identify the five claims, their exceptional points, and the deductions from the stated inputs. The argument for `New.grh`, the underlying Lib and Mathlib proofs and any independent machine check remain separate. Record your own observations in [VERDICTS.md](VERDICTS.md).
