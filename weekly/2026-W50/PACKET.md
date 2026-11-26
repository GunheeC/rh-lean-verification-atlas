# 2026-W50 · A one-sided criterion for a zero-free half-plane

**Draft for the owner · 7–13 December 2026 · about 3 hours.** Target G, readable edition `grh/`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`. Packet review by Claude is pending.

## This week

Read how an eventual upper bound for a weighted prime remainder excludes a zero of a Dirichlet L-function in a specified half-plane. Trace how a quadratic twist removes the negative terms in a residue, so that Landau's lemma and a sum of nonnegative orders can be applied.

**Place in the proof.** The public theorems use `New.grh` directly or through reflection. In its nontrivial half-plane case, `New.grh` chooses an intermediate $\beta$, obtains a bound for a larger modulus, applies `New.LFunction_ne_zero_of_primeRemainder_le` to the induced character and recovers the original one. This packet studies what happens *inside* that application. [Target G map](../../targets/G/MAP.md) · [Main.lean:4–22](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L4-L22) · [OneSidedBound.lean:239–246](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L239-L246) · [OneSidedBound.lean:255–267](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L255-L267)

## Inputs for this reading

The mathematical descriptions and questions below are informal readings of the linked declarations. The formal conclusion to be examined is in step S3. Throughout, $R_{d,q}=$ `New.primeRemainder d q` and $\varphi$ is Euler's totient.

- **Target G hypothesis.** The eventual upper bound is assumed for every prime in the class. A later packet treats its construction in `New.grh`. [Criterion.lean:37–42](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L37-L42) · [OneSidedBound.lean:255–264](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L255-L264)
- **Target G, New input (scheduled W51).** `New.isPolar_primeRemainder` supplies a polar transform with the signed difference of orders in S2. The companion series identity is stated there for orientation. Their hypotheses and exact statements are printed in S2. [PrimeError.lean:263–266](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L263-L266) · [PrimeError.lean:405–418](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L405-L418)
- **Target G, Lib input.** `New.IsPolar E r` requires measurability, an exponential growth bound on the positive real axis, and a meromorphic function agreeing with the transform for $\Re s>2$. For $\Re\rho>0$ its punctured limit after multiplication by $s-\rho$ is $r(\rho)$. [EntireLFunction.lean:76–85](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L76-L85)
- **Target G, Lib inputs.** `New.quadTwist_apply` identifies the integer value with the product by the Legendre symbol. Given a unit class whose primes are $7$ modulo $8$ and coprime to the modulus, `New.exists_entireL_quadTwist_ne_zero` provides the prime and the simultaneous height window of S4 whenever $\beta>1/2$. [EntireLFunction.lean:39–46](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L39-L46) · [QuadraticTwist.lean:796–800](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean#L796-L800)
- **Target G, Lib inputs.** `New.analyticOrderNatAt_entireL_eq_zero_iff` identifies zero order with a nonzero value. `New.entireL_ne_zero` supplies nonvanishing on $\Re s\ge1$. `New.IsPolar.landau` takes a positive $\beta$, residues with nonnegative real part at real points to its right, and the eventual upper bound on $E$ to give $r(\rho)=0$ for $\Re\rho>\beta$. [EntireLFunction.lean:130–138](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L130-L138) · [EntireLFunction.lean:172–175](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L172-L175) · [Landau.lean:217–220](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Landau.lean#L217-L220)
- **Mathlib operations used in the proof.** Equality of natural casts modulo $q$ gives congruence, and coprimality gives invertibility. The exponential tends to infinity and turns a real power of $e^v$ into an exponential with exponent $(\beta-1)v$. A finite sum of natural numbers can vanish only if each term vanishes. The uses are at [Criterion.lean:47–55](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L47-L55), [Criterion.lean:75–77](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L75-L77) and [Criterion.lean:81–84](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L81-L84).

Background topics are Dirichlet characters, logarithmic derivatives, orders of zeros, residues, and one-sided bounds for Laplace transforms.

<!-- step G-002-S1 -->

### G-002-S1 · Identify the remainder

*definition-unfolding* · For prime $d$ and positive $q$, write $\lambda(n)=\Lambda(n)(1-(n/d))$ on $n\equiv1\pmod q$, zero elsewhere. At $x\ge1$, the $r=0$ and $r=1$ finite sums in `New.lambdaKSum` have difference $\sum_{1\le n\le x}\lambda(n)(1/n-1/x)$. The constant subtracted in `New.primeRemainder` is $\Re G_q(1)$, with $G_q=$ `New.logDerivMean d q`. Its numerator sums twisted minus untwisted logarithmic derivatives, then subtracts one.

**Reader question.** Substitute $r=0,1$ in the finite sum. Do the weights $1/n$ and $1/x$, the sign of the logarithm and the real part at $1$ give the stated remainder?

[PrimeError.lean:45–50](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L45-L50)

```lean
def lambdaKResidueClass (n : ℕ) : ℝ := residueClass (1 : ZMod q) n * (1 - chiK d n)

/-- The sum `y ^ (-r) ∑_{1 ≤ n ≤ y} λ(n) n ^ (r - 1)` with `λ = lambdaKResidueClass d q`, used for
`r = 0` and `r = 1`. -/
def lambdaKSum (r : ℕ) (y : ℝ) : ℝ :=
  (∑ n ∈ Icc 1 ⌊y⌋₊, lambdaKResidueClass d q n / n * n ^ r) / y ^ r
```

[PrimeError.lean:56–58](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L56-L58)

```lean
def logDerivMean [NeZero q] (s : ℂ) : ℂ :=
  (∑ ψ : DirichletCharacter ℂ q,
    (logDeriv (entireL (quadTwist ψ d)) s - logDeriv (entireL ψ) s) - 1) / φ q
```

[PrimeError.lean:65–66](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L65-L66)

```lean
def primeRemainder [NeZero q] (x : ℝ) : ℝ :=
  lambdaKSum d q 0 x - lambdaKSum d q 1 x - x.log / φ q - re (logDerivMean d q 1)
```

**Sources.** [PrimeError.lean:39–50](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L39-L50)

<!-- /step -->

<!-- step G-002-S2 -->

### G-002-S2 · Read the prime-error interface

*appeal-to-input* · For odd prime $d$ coprime to $q$, the Dirichlet series of the weight is $s/(\varphi(q)(s-1))+G_q(s)$ on $\Re s>1$. For $d\equiv7\pmod8$ coprime to $q$, `New.isPolar_primeRemainder` gives the residues of the transform of $E(v)=R_{d,q}(e^v)$. Each summand in the numerator is an untwisted order minus its twisted order, with subtraction in $\mathbb C$. The criterion calls the second result directly. Both input proofs are deferred to the prime-error packet.

**Reader question.** Compare the hypotheses in the two headers. Is the residue denominator $\varphi(q)s(1-s)$, and how is its value at $s=1$ read with Lean's total division?

[PrimeError.lean:263–266](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L263-L266)

```lean
lemma LSeries_lambdaKResidueClass_eq_add_logDerivMean (hd : d ≠ 2) (h_cop : q.Coprime d) {s : ℂ}
    (hs : 1 < s.re) :
    LSeries (fun n : ℕ ↦ lambdaKResidueClass d q n) s =
      s / (φ q * (s - 1)) + logDerivMean d q s := by
```

[PrimeError.lean:414–418](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L414-L418)

```lean
lemma isPolar_primeRemainder (hd : d % 8 = 7) (h_cop : q.Coprime d) :
    IsPolar (fun v : ℝ ↦ primeRemainder d q (Real.exp v)) fun s : ℂ ↦
      (∑ ψ : DirichletCharacter ℂ q,
        (analyticOrderNatAt (entireL ψ) s - analyticOrderNatAt (entireL (quadTwist ψ d)) s : ℂ)) /
        φ q / (s * (1 - s)) := by
```

**Sources.** [PrimeError.lean:405–418](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L405-L418)

<!-- /step -->

<!-- step G-002-S3 -->

### G-002-S3 · Fix the quantifiers of the criterion

*definition-unfolding* · Fix $q_0>0$ divisible by $8$, $d_0\equiv7\pmod8$ coprime to $q_0$, and $\beta>1/2$. Suppose each prime $d\equiv d_0\pmod{q_0}$ has $R_{d,q_0}(x)\le x^{\beta-1}$ for all sufficiently large real $x$. Then for every character $\psi$ modulo $q_0$ and every $\rho\ne1$ with $\Re\rho>\beta$, we have $L(\rho,\psi)\ne0$. This is the exact Lean declaration's header including its proof delimiter.

**Reader question.** Where can the threshold in $x$ depend on $d$? Does the statement require primitivity, a lower bound for the remainder, or a prior exclusion of real zeros?

[Criterion.lean:37–42](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L37-L42)

```lean
theorem New.LFunction_ne_zero_of_primeRemainder_le {q₀ : ℕ} [NeZero q₀] (hq₀ : 8 ∣ q₀) {d₀ : ℕ}
    (hd₀_mod : d₀ % 8 = 7) (hd₀_cop : d₀.Coprime q₀) {β : ℝ} (hβ : 1 / 2 < β)
    (h_bound : ∀ d : Primes, (d : ℕ) ≡ d₀ [MOD q₀] →
      ∀ᶠ x : ℝ in atTop, primeRemainder d q₀ x ≤ x ^ (β - 1))
    (ψ : DirichletCharacter ℂ q₀) {ρ : ℂ} (hρ_ne : ρ ≠ 1) (hρ_re : β < ρ.re) :
    ψ.LFunction ρ ≠ 0 := by
```

<!-- /step -->

<!-- step G-002-S4 -->

### G-002-S4 · Choose a single good twist

*appeal-to-input* · Equality of residues in $\mathbb Z/q_0\mathbb Z$ gives congruence of natural numbers. Since $8\mid q_0$, each prime in the chosen class is $7$ modulo $8$ and coprime to $q_0$. With $H=|\Im\rho|$, the twist input supplies one prime $d$ making all twisted entire functions nonzero throughout $\Re s\ge\beta$, $|\Im s|\le H$.

**Reader question.** Does coprimality give the required unit class? Compare the position of $\exists d$ with the two universal quantifiers, and check both boundary inequalities.

[Criterion.lean:47–56](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L47-L56)

```lean
  have h_mod (d : Primes) (hd : ((d : ℕ) : ZMod q₀) = d₀) : (d : ℕ) ≡ d₀ [MOD q₀] :=
    (ZMod.natCast_eq_natCast_iff d d₀ q₀).1 hd
  have h_class (d : Primes) (hd : ((d : ℕ) : ZMod q₀) = d₀) : (d : ℕ) % 8 = 7 ∧ q₀.Coprime d := by
    have h_mod_eight : (d : ℕ) % 8 = d₀ % 8 := (h_mod d hd).of_dvd hq₀
    exact ⟨h_mod_eight.trans hd₀_mod, Coprime.symm ((h_mod d hd).gcd_eq.trans hd₀_cop)⟩
  obtain ⟨d, hd, h_twist⟩ : ∃ d : Primes, ((d : ℕ) : ZMod q₀) = d₀ ∧
      ∀ (χ : DirichletCharacter ℂ q₀) (s : ℂ),
        β ≤ re s → |im s| ≤ |ρ.im| → entireL (quadTwist χ d) s ≠ 0 :=
    exists_entireL_quadTwist_ne_zero |ρ.im| hβ ((ZMod.isUnit_iff_coprime d₀ q₀).2 hd₀_cop) h_class
  obtain ⟨hd_mod, hd_cop⟩ := h_class d hd
```

**Sources.** [QuadraticTwist.lean:796–800](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean#L796-L800)

<!-- /step -->

<!-- step G-002-S5 -->

### G-002-S5 · Simplify the residues in the strip

*computation* · Let $n(s)$ be the sum of the natural orders of the untwisted entire functions over all characters modulo $q_0$. At each point of the height window to the right of $\beta$, the nonvanishing of each twist forces its order to be zero. Substitution in the polar input leaves $r(s)=n(s)/(\varphi(q_0)s(1-s))$. The bound on height is essential to this simplification.

**Reader question.** Does the strict real-part inequality suffice for the weak one in the twist input? Compare the order of subtraction in the polar formula with the expression for $n$.

[Criterion.lean:57–64](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L57-L64)

```lean
  let n (s : ℂ) : ℕ := ∑ χ : DirichletCharacter ℂ q₀, analyticOrderNatAt (entireL χ) s
  obtain ⟨r, h_polar, hr⟩ : ∃ r : ℂ → ℂ, IsPolar (fun v : ℝ ↦ primeRemainder d q₀ v.exp) r ∧
      ∀ s : ℂ, β < s.re → |s.im| ≤ |ρ.im| → r s = n s / φ q₀ / (s * (1 - s)) := by
    refine ⟨_, isPolar_primeRemainder hd_mod hd_cop, fun s h_re h_im ↦ ?_⟩
    have h_twist_order (χ : DirichletCharacter ℂ q₀) :
        analyticOrderNatAt (entireL (quadTwist χ d)) s = 0 :=
      (analyticOrderNatAt_entireL_eq_zero_iff (quadTwist χ d) s).2 (h_twist χ s h_re.le h_im)
    simp [n, h_twist_order]
```

**Sources.** [EntireLFunction.lean:172–175](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L172-L175)

<!-- /step -->

<!-- step G-002-S6 -->

### G-002-S6 · Check the real-axis sign

*case-split* · For real $x>\beta$, the height is zero. If $x\le1$, both $x$ and $1-x$ are nonnegative and the numerator is a sum of natural numbers. If $x\ge1$, `New.entireL_ne_zero` makes every order zero, whence $r(x)=0$. At $x=1$, the totalized quotient is zero.

**Reader question.** Why does the first branch need only nonnegativity at $x=1$, and why does the second branch avoid a sign claim for a negative denominator when $x>1$?

[Criterion.lean:65–74](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L65-L74)

```lean
  -- `x (1 - x) ≥ 0` for `0 ≤ x ≤ 1`, and there is no zero at `x ≥ 1`.
  have h_nonneg (x : ℝ) (hx : β < x) : 0 ≤ (r x).re := by
    have h_real : r x = (n x / φ q₀ / (x * (1 - x)) : ℝ) := by simpa using hr x hx (by simp)
    rw [h_real, ofReal_re]
    obtain hx_le | hx_ge : x ≤ 1 ∨ 1 ≤ x := le_total x 1
    · have h_denom : 0 ≤ x * (1 - x) := mul_nonneg (by linarith) (sub_nonneg.2 hx_le)
      positivity
    · have hn : n x = 0 := Finset.sum_eq_zero fun χ _ ↦
        (analyticOrderNatAt_entireL_eq_zero_iff χ x).2 (entireL_ne_zero χ hx_ge)
      simp [hn]
```

**Sources.** [EntireLFunction.lean:130–138](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L130-L138)

<!-- /step -->

<!-- step G-002-S7 -->

### G-002-S7 · Apply the one-sided Landau lemma

*appeal-to-input* · Set $x=e^v$. As $v\to+\infty$, the bound for the chosen $d$ gives $E(v)\le e^{(\beta-1)v}$ eventually. Since $\beta>0$, the polar data, the real-axis sign and this upper bound give $r(\rho)=0$ by `New.IsPolar.landau`.

**Reader question.** Match each of the four arguments after `h_polar.landau` to the input theorem. Where is the strict inequality $\Re\rho>\beta$ used?

[Criterion.lean:75–78](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L75-L78)

```lean
  have h_exp : ∀ᶠ v : ℝ in atTop, primeRemainder d q₀ v.exp ≤ Real.exp ((β - 1) * v) := by
    filter_upwards [tendsto_exp_atTop.eventually (h_bound d (h_mod d hd))] with v hv
    rwa [mul_comm, exp_mul]
  have h_landau : r ρ = 0 := h_polar.landau (by linarith) h_nonneg h_exp hρ_re
```

**Sources.** [Landau.lean:217–220](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Landau.lean#L217-L220)

<!-- /step -->

<!-- step G-002-S8 -->

### G-002-S8 · Recover the selected character

*assembly* · The residue identity applies at $\rho$, on the upper bound for $|\Im\rho|$. Its denominators are nonzero because $q_0>0$, $\Re\rho>\beta>0$ and $\rho\ne1$. A zero sum of natural orders gives zero for the $\psi$ term. The order criterion gives $\mathrm{entireL}(\psi)(\rho)\ne0$.

**Reader question.** How does `le_rfl` discharge the height condition? Would the individual-term inference still be valid if the summands were signed integers?

[Criterion.lean:79–84](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L79-L84)

```lean
  have hρ_ne_zero : ρ ≠ 0 := ne_zero_of_re_pos (by linarith)
  rw [hr ρ hρ_re le_rfl] at h_landau
  have h_count : n ρ = 0 := by
    simpa [hρ_ne_zero, sub_ne_zero.2 hρ_ne.symm, NeZero.ne] using h_landau
  have h_entire : entireL ψ ρ ≠ 0 := (analyticOrderNatAt_entireL_eq_zero_iff ψ ρ).1
    (Finset.sum_eq_zero_iff.1 h_count ψ (Finset.mem_univ ψ))
```

**Sources.** [EntireLFunction.lean:172–175](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L172-L175)

<!-- /step -->

<!-- step G-002-S9 -->

### G-002-S9 · Remove the principal-character regularization

*case-split* · Unfold `New.entireL`. For $\psi=1$, the hypothesis $\rho\ne1$ makes the update at $1$ irrelevant. The value here is $(\rho-1)L(\rho,\psi)$. Nonvanishing of this product forces the second factor to be nonzero. For $\psi\ne1$, the value already is $L(\rho,\psi)$.

**Reader question.** Which rewrite uses $\rho\ne1$? Compare the principal-character conclusion with the branch closed by `exact h_entire`.

[Criterion.lean:85–91](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L85-L91)

```lean
  -- Away from `s = 1`, `entireL ψ` is `L(s, ψ)` or `(s - 1) L(s, ψ)`.
  rw [entireL] at h_entire
  split_ifs at h_entire with hψ
  · subst hψ
    rw [DirichletCharacter.LFunctionTrivChar₁, Function.update_of_ne hρ_ne] at h_entire
    exact right_ne_zero_of_mul h_entire
  · exact h_entire
```

<!-- /step -->

## Scope of a future check

A positive reading would validate the conditional passage from the stated family of upper bounds and the listed analytic inputs to nonvanishing at the specified $\rho$. The construction of the bounds, the analytic proofs of the imported results and the deduction for arbitrary levels in `New.grh` remain separate reading tasks. Enter each personal decision in [the owner form](VERDICTS.md).
