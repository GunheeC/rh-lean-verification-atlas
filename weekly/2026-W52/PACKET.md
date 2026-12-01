# 2026-W52 · Real cutoffs, character induction and reflection

Draft pending M1 before owner judging. The editorial reading budget is 3–4 hours. The Lean excerpts reproduce declaration headers from pinned G; M1 type output belongs in the [machine record](M1_TYPES.md).
*provenance: ai*

RH.1.4 obtains a one-sided bound at every sufficiently large real cutoff. RH.1.5 applies the resulting criterion and uses reflection to pass from a zero-free half-plane to the public statements. The status next to each node records the present draft boundary. [Target G map](../../targets/G/MAP.md)
*provenance: ai*

Pinned G source `72fead102f663d5c7a407964a13dc0cf9d977207` · Atlas skeleton revision `7725d493d7046052b2f4e2ee22c6cc022a260b42`.
*provenance: ai*

## Inputs and background

Use the conditional main inequality on admissible data, the W51 pointwise estimate at the second cutoff, and the W50 criterion. For the passage from integers to reals, y≥2 gives a floor error at most 26/y; for −1≤t≤0 the floor power is at most 2yᵗ. The two local floor lemmas are project inputs. [Main inequality](../../skeleton/nodes/RH.2.json) · [Floor bounds](../../skeleton/nodes/RH.1.4.5.json) · [Criterion](../../skeleton/nodes/RH.1.1.json)
*provenance: ai*

<!-- step G-015-S1 -->

## G-015-S1 · Admissible data at every large integer

Node [RH.1.4.2](../../skeleton/nodes/RH.1.4.2.json) · appeal-to-input · drafted
*provenance: ai*

**Statement.** Let P consist of a positive multiple q₀ of 18480 and a prime d for which q₀ divides 2(d+1) but does not divide d+1. For each 0 < δ < 1/100 there is an integer X such that every integer x ≥ X admits a tuple D with first cutoff x, positive rank m ≥ √x, log b ≤ 2x^δ and second cutoff satisfying log x₁ ≥ x^(δ/12). The tuple may vary with x.
*provenance: ai*

**Proof sketch.** Choose n uniformly in x by RH.1.4.2.3. Now M=q₀d is a positive multiple of 4 and W=x^(δ/6) tends to infinity. The prime-window input RH.1.4.2.1 gives all k and U on one tail for (M,n+7). Intersect this tail with the large-scale tail. RH.1.4.2.5 then supplies the admissible tuple, and RH.1.4.2.6 matches its prescribed fields in D. Substitute D.towerExp=s and D.natX₁=⌊exp W⌋ into the least-multiple condition, and D.m=m, D.r=r into their least-power conditions. Thus D.natX=x, W−1≤D.logX₁ and W⁶≤D.logB≤W⁶+1, with the same D for all bounds. These steps are New.eventually_exists_data (grh/src/New/Reduction/Data/Existence.lean:898–923).
*provenance: ai*

Restrict to x≥1 and z=x^(δ/12)≥2. Then W−1=z²−1≥z, and W⁶+1=x^δ+1≤2x^δ. The lower rank bound gives √x≤D.m, and exponentiating D.logX identifies the real cutoff D.x with the natural cutoff x. This gives exactly the projection used by New.eventually_exists_data_scales (grh/src/New/Reduction/OneSidedBound.lean:74–89). The project prime-window, quadratic-field, and two-squares results are named leaves.
*provenance: ai*

`New.eventually_exists_data_scales` · [grh/src/New/Reduction/OneSidedBound.lean:74–76](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L74-L76)
*provenance: ai*

```lean
lemma eventually_exists_data_scales (P : Parameters) {ε : ℝ} (hε : 0 < ε) (hε_lt : ε < 1 / 100) :
    ∀ᶠ x : ℕ in atTop, ∃ D : Data P, D.x = x ∧ D.logB ≤ 2 * (x : ℝ) ^ ε ∧
      (x : ℝ) ^ (1 / 2 : ℝ) ≤ D.m ∧ (x : ℝ) ^ (ε / 12) ≤ D.logX₁
```

**Question.** Write the quantifiers in order, starting from fixed P and 0 < δ < 1/100. Which threshold works for all x on the tail, and which datum may vary with x? From W = x^(δ/6) recover both the lower bound for log x₁ and the upper bound for log b for that same D.
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-015-S2 -->

## G-015-S2 · The three errors at an integer cutoff

Node [RH.1.4.4](../../skeleton/nodes/RH.1.4.4.json) · inequality · drafted
*provenance: ai*

**Statement.** Let P consist of a positive multiple q₀ of 18480 and a prime d for which q₀ divides 2(d+1) but does not divide d+1. For 0 < δ < 1/100 put t = −1/2+6δ. For every sufficiently large positive integer x, the weighted prime remainder of RH.1.4 satisfies R_{q₀}(x) ≤ (64φ(q₀)+3)x^t.
*provenance: ai*

**Proof sketch.** Intersect the eventual thresholds for RH.1.4.2 and RH.1.4.3 and require x ≥ 1. Choose D at that x, so L = log b ≤ 2x^δ and m ≥ √x. Since log x₁ ≥ x^(δ/12), both absolute remainders at x₁ are ≤ x⁻². All three estimates apply to the same D.
*provenance: ai*

In RH.1.4.1 the first term is at most φ(q₀)(2x^δ)⁶/√x = 64φ(q₀)x^t. The other two terms contribute at most x⁻²+2x^(δ−2) ≤ 3x^t because −2 ≤ t and δ−2 ≤ t. Adding proves the claim.
*provenance: ai*

`New.eventually_primeRemainder_natCast_le` · [grh/src/New/Reduction/OneSidedBound.lean:125–128](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L125-L128)
*provenance: ai*

```lean
lemma eventually_primeRemainder_natCast_le (P : Parameters) {ε : ℝ} (hε : 0 < ε)
    (hε_lt : ε < 1 / 100) :
    ∀ᶠ x : ℕ in atTop,
      primeRemainder P.d P.q₀ x ≤ (64 * P.q₀.totient + 3) * (x : ℝ) ^ (-1 / 2 + 6 * ε)
```

**Question.** Set L=log b and t=−1/2+6δ. Bound separately φ(q₀)L⁶/m, |R_q₀(x₁)| and L|R₁(x₁)|. Where is it essential that the second-cutoff bound holds for every sufficiently large log x₁, including the value belonging to the D selected at x?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-015-S3 -->

## G-015-S3 · A one-sided estimate on the real axis

Node [RH.1.4](../../skeleton/nodes/RH.1.4.json) · inequality · drafted
*provenance: ai*

**Statement.** Fix a positive multiple q₀ of 18480, a prime d congruent to q₀/2−1 modulo q₀, and ε > 0. There exists a real Y, depending on q₀, d and ε, such that R_{q₀}(y) ≤ y^(−1/2+ε) for every real y ≥ Y.
*provenance: ai*

For a prime d and a positive integer q write R_q(y) for the sum of Λ(n)(1−(n/d))(1/n−1/y) over positive integers n ≤ y congruent to 1 modulo q, minus log(y)/φ(q) and the normalization constant c_q. Here Λ is the von Mangoldt function, (n/d) is the quadratic character and φ is Euler’s totient. For the odd d coprime to q used here, c_q is the unique constant making the remainder tend to zero (RH.1.2–RH.1.3).
*provenance: ai*

**Proof sketch.** Since q₀ is even, d+1 has residue q₀/2. Thus q₀ divides 2(d+1) but not d+1, giving the parameters for the data construction. Choose δ = min(1/200, ε/7), let t = −1/2+6δ and C = 64φ(q₀)+3. Then 0 < δ < 1/100 and −1 ≤ t ≤ 0. For each sufficiently large integer x the data, main inequality and two second-cutoff estimates (RH.1.4.1–RH.1.4.4) give R_{q₀}(x) ≤ C x^t.
*provenance: ai*

Take y large enough that n = ⌊y⌋ exceeds the integer threshold and y ≥ 2. RH.1.4.5 gives R_{q₀}(y) ≤ C n^t + 26/y ≤ (2C+26)y^t. Increasing Y gives y^δ ≥ 2C+26. Since t+δ ≤ −1/2+ε and y ≥ 1, this is the required bound.
*provenance: ai*

`New.eventually_primeRemainder_le_rpow` · [grh/src/New/Reduction/OneSidedBound.lean:200–202](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L200-L202)
*provenance: ai*

```lean
theorem eventually_primeRemainder_le_rpow {q₀ : ℕ} [NeZero q₀] (hq₀ : 18480 ∣ q₀) {d : ℕ}
    [hd_prime : Fact d.Prime] (hd : d ≡ q₀ / 2 - 1 [MOD q₀]) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ y : ℝ in atTop, primeRemainder d q₀ y ≤ y ^ (-1 / 2 + ε)
```

`New.dvd_two_mul_succ_and_not_dvd_succ` · [grh/src/New/Reduction/OneSidedBound.lean:185–186](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L185-L186)
*provenance: ai*

```lean
lemma dvd_two_mul_succ_and_not_dvd_succ {q₀ d : ℕ} (hq₀_pos : 0 < q₀) (hq₀_even : 2 ∣ q₀)
    (hd : d ≡ q₀ / 2 - 1 [MOD q₀]) : q₀ ∣ 2 * (d + 1) ∧ ¬q₀ ∣ d + 1
```

**Question.** With n=⌊y⌋ and t=−1/2+6δ, explain why the negative exponent gives n^t ≤ 2y^t and why 26/y can be absorbed. How does δ=min(1/200,ε/7) leave enough exponent to absorb 2C+26? State the resulting inequality including its direction.
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-015-S4 -->

## G-015-S4 · Induction back to the original modulus

Node [RH.1.5.1](../../skeleton/nodes/RH.1.5.1.json) · case-split · drafted
*provenance: ai*

**Statement.** For every integer q > 0, complex Dirichlet character χ modulo q, and complex ρ with Re(ρ) > 1/2, if χ is nonprincipal or ρ ≠ 1, then L(ρ,χ) ≠ 0.
*provenance: ai*

**Proof sketch.** At ρ = 1 the hypothesis forces χ to be nonprincipal and DirichletCharacter.LFunction_ne_zero_of_one_le_re applies (Mathlib/NumberTheory/LSeries/Nonvanishing.lean:397). At ρ ≠ 1 choose a real β strictly between 1/2 and Re(ρ). Set q₀ = 18480q and d₀ = 9240q−1. Since 8 divides 9240, d₀ is 7 modulo 8. Since q₀ = 2(d₀+1) and d₀ is odd, d₀ is coprime to q₀.
*provenance: ai*

For every prime d congruent to d₀ modulo q₀ apply RH.1.4 with ε = β−1/2. The resulting exponent is β−1, and the threshold may vary with d. RH.1.1 now excludes a zero at ρ for the character induced by χ to modulus q₀. Its L-value equals the original L-value times the product of 1−χ(p)p^(−ρ) over primes p dividing q₀ (DirichletCharacter.LFunction_changeLevel, Mathlib/NumberTheory/LSeries/DirichletContinuation.lean:149–152). A nonzero product has a nonzero first factor; this direction requires no division by an Euler factor.
*provenance: ai*

`New.grh` · [grh/src/New/Reduction/OneSidedBound.lean:239](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L239)
*provenance: ai*

```lean
theorem grh : DirichletLNonvanishingRightOfHalf
```

**Question.** For ρ ≠ 1 choose β strictly between 1/2 and Re(ρ). Why is ε=β−1/2 the exponent slack that the criterion needs? At the last change of level, which direction of implication follows from a nonzero product without dividing by an Euler factor? Handle ρ=1 separately.
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-015-S5 -->

## G-015-S5 · Reflection for an arbitrary Dirichlet character

Node [RH.1.5.2](../../skeleton/nodes/RH.1.5.2.json) · case-split · drafted
*provenance: ai*

**Statement.** Assume H: for every complex character χ modulo any positive N, L(s,χ) ≠ 0 if Re(s) > 1/2 and either χ is nonprincipal or s ≠ 1. For every such χ, every zero of L(s,χ) with 0 < Re(s) < 1 then satisfies Re(s) = 1/2.
*provenance: ai*

**Proof sketch.** Fix a strip zero s. Its gamma factor Γℝ(s) or Γℝ(s+1), according to parity, is nonzero because its argument has positive real part; Γℝ(z) = π^(−z/2)Γ(z/2). Take the primitive character ψ inducing χ. The finite factors relating their L-values cannot vanish at s: a vanishing factor at p would give ψ(p) = p^s, of absolute value p^Re(s) ≠ 1, whereas a nonzero character value has absolute value 1. Thus L(s,ψ) = 0. Induction preserves ψ(−1) and hence the gamma factor. This yields a zero of the completed primitive L-function.
*provenance: ai*

Apply RH.1.5.2.1 to ψ⁻¹: the completed value for ψ⁻¹ at 1−s vanishes. Divide by the corresponding gamma factor and restore the finite Euler factors to get L(1−s,χ⁻¹) = 0. Both s and 1−s differ from 1 since both are in the open strip. Applying H to χ at s and to χ⁻¹ at 1−s bounds Re(s) and 1−Re(s) above by 1/2, giving equality.
*provenance: ai*

`New.zeros_on_line` · [grh/src/New/Main.lean:28](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L28)
*provenance: ai*

```lean
lemma New.zeros_on_line : DirichletLZerosOnLine
```

`New.gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero` · [grh/src/Lib/Analytic/ZeroSymmetry.lean:61–63](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/ZeroSymmetry.lean#L61-L63)
*provenance: ai*

```lean
lemma New.gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero (s : ℂ) (h_re : s.re ≠ 0)
    (h_ne_one : s ≠ 1) (hs : χ.LFunction s = 0) :
    χ.gammaFactor s = 0 ∨ LFunction χ⁻¹ (1 - s) = 0
```

`New.prod_euler_factor_ne_zero` · [grh/src/Lib/Analytic/ZeroSymmetry.lean:24–25](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/ZeroSymmetry.lean#L24-L25)
*provenance: ai*

```lean
lemma New.prod_euler_factor_ne_zero {M : ℕ} {s : ℂ} (h_re : s.re ≠ 0) :
    ∏ p ∈ M.primeFactors, (1 - χ p * (p : ℂ) ^ (-s)) ≠ 0
```

**Question.** Start with an imprimitive χ and a zero s in the open strip. Explain which Euler product must be nonzero when passing to the primitive character and why the gamma-factor alternative is impossible. At which two pairs (character, point) does H apply?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-015-S6 -->

## G-015-S6 · Reflection of a nontrivial zeta zero

Node [RH.1.5.3](../../skeleton/nodes/RH.1.5.3.json) · case-split · drafted
*provenance: ai*

**Statement.** Assume H, the half-plane nonvanishing statement for every character with the principal pole excepted. For every complex s with ζ(s) = 0, s ≠ 1 and s ≠ −2(n+1) for every nonnegative integer n, one has Re(s) = 1/2. Here ζ is the Riemann zeta function.
*provenance: ai*

**Proof sketch.** Since ζ(0) = −1/2, the zero s is nonzero. The excluded negative even integers and zero account for all possible zeros of Mathlib’s totalized Γℝ(s) = π^(−s/2)Γ(s/2). Thus Γℝ(s) ≠ 0. At s ≠ 0, ζ(s) equals the completed value Λ(s) divided by Γℝ(s), so Λ(s) = 0. RH.1.5.3.1 gives Λ(1−s) = 0. As 1−s ≠ 0, the same quotient identity yields ζ(1−s) = 0, including the totalized-division convention at a gamma pole.
*provenance: ai*

Use H for the character of modulus one, whose L-function is ζ. At both s and 1−s its pole exception is excluded (respectively s ≠ 1 and s ≠ 0). Therefore Re(s) ≤ 1/2 and 1−Re(s) ≤ 1/2, so Re(s) = 1/2. No assumption that the original zero lies in the strip is required.
*provenance: ai*

`New.zeta_zeros_on_line` · [grh/src/New/Main.lean:47](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L47)
*provenance: ai*

```lean
lemma New.zeta_zeros_on_line : RiemannZetaZerosOnLine
```

**Question.** The zeta statement starts without a strip assumption. Why is s=0 excluded independently of the negative even integers, and which one of s≠0 and s≠1 rules out the pole when H is applied at 1−s? Trace the reflection through completedRiemannZeta.
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-015-S7 -->

## G-015-S7 · Half-plane nonvanishing and the five public statements

Node [RH.1.5](../../skeleton/nodes/RH.1.5.json) · assembly · drafted
*provenance: ai*

**Statement.** The half-plane statement concerns every complex Dirichlet character χ modulo any positive integer N: L(s,χ) ≠ 0 when Re(s) > 1/2 and either χ is nonprincipal or s ≠ 1. The strip statements concern zeros of every such character, or only primitive characters, and say 0 < Re(s) < 1 forces Re(s) = 1/2 at each zero. The two zeta exports assert that every zero s of the Riemann zeta function outside 1 and −2(n+1), n a nonnegative integer, has Re(s) = 1/2.
*provenance: ai*

**Proof sketch.** RH.1.5.1 supplies the half-plane assertion. Applying RH.1.5.2 with it gives the strip assertion for arbitrary χ. Specializing that universal quantifier gives the primitive version directly. RH.1.5.3 separately uses the zeta functional equation and the half-plane assertion to obtain Mathlib’s RiemannHypothesis predicate with its precise exclusions. The second zeta theorem is an alias for the first.
*provenance: ai*

Thus the public declarations in order are riemannHypothesis, riemannZeta_eq_zero_re, LFunction_ne_zero_of_half_lt_re, LFunction_eq_zero_re, and LFunction_eq_zero_re_of_isPrimitive. The proof flow uses one half-plane input and two reflection arguments.
*provenance: ai*

`riemannHypothesis` · [grh/src/Main.lean:5](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L5)
*provenance: ai*

```lean
theorem riemannHypothesis : RiemannHypothesis
```

`riemannZeta_eq_zero_re` · [grh/src/Main.lean:8](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L8)
*provenance: ai*

```lean
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine
```

`LFunction_ne_zero_of_half_lt_re` · [grh/src/Main.lean:13](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L13)
*provenance: ai*

```lean
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf
```

`LFunction_eq_zero_re` · [grh/src/Main.lean:17](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L17)
*provenance: ai*

```lean
theorem LFunction_eq_zero_re : DirichletLZerosOnLine
```

`LFunction_eq_zero_re_of_isPrimitive` · [grh/src/Main.lean:21](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L21)
*provenance: ai*

```lean
theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine
```

**Question.** Match each of the five public signatures to its input. Which conclusion is obtained by restricting a universal character statement, which pair exposes the same zeta conclusion, and which assertion retains the principal-character exception?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

## Scope of a verdict

A positive verdict concerns the stated step and its correspondence to the cited G declaration. Input proofs and other nodes have separate records. After M1 passes, the owner enters each verdict and actual reading time in the [verdict form](VERDICTS.md).
*provenance: ai*
