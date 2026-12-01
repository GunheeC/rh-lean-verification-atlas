# 2026-W51 · The transform of the prime error and a pointwise cutoff estimate

Draft pending M1 before owner judging. The editorial reading budget is 3–4 hours. The Lean excerpts reproduce declaration headers from pinned G; M1 type output belongs in the [machine record](M1_TYPES.md).
*provenance: ai*

RH.1 uses two properties of the same normalized prime remainder. RH.1.2 identifies the transform and its residues for the criterion; RH.1.3 obtains a pointwise estimate at the second cutoff for the one-sided bound. [Target G map](../../targets/G/MAP.md)
*provenance: ai*

Pinned G source `72fead102f663d5c7a407964a13dc0cf9d977207` · Atlas skeleton revision `7725d493d7046052b2f4e2ee22c6cc022a260b42`.
*provenance: ai*

## Inputs and background

Character orthogonality on the units modulo q selects the congruence class. The logarithmic derivative turns a Dirichlet L-series into a von Mangoldt-weighted series in its half-plane of absolute convergence. The local zero-free and Tauberian estimates are project library inputs; compare their domains in the steps. [Prime error](../../skeleton/nodes/RH.1.2.json) · [Pointwise estimate](../../skeleton/nodes/RH.1.3.json)
*provenance: ai*

<!-- step G-014-S1 -->

## G-014-S1 · The Dirichlet series of the residue-class weights

Node [RH.1.2.1](../../skeleton/nodes/RH.1.2.1.json) · computation · drafted
*provenance: ai*

Keep d odd, q positive and coprime to d. Character orthogonality is applied before the logarithmic-derivative identity, in Re s>1.
*provenance: ai*

**Statement.** Take an odd prime d coprime to the positive integer q. Define λ(n)=Λ(n)(1−(n/d)) on n≡1 modulo q, and zero elsewhere, with Λ the von Mangoldt function and (·/d) the Legendre symbol. Write Eχ for the entire regularization of the Dirichlet L-function of χ: for the principal character remove the pole by multiplying by s−1 and taking the analytic value at 1; otherwise use L(s,χ). Let G(s) be the sum over characters χ modulo q of E′χ*/Eχ*−E′χ/Eχ, minus 1, all divided by φ(q); here χ*=χ(·/d). Then for Re s>1 the Dirichlet series D(s), obtained by summing λ(n)n^(−s) over integers n≥1, equals s/[φ(q)(s−1)]+G(s).
*provenance: ai*

**Proof sketch.** Average χ(n)−χ*(n) over all characters modulo q. On units, character orthogonality gives the indicator of n≡1 modulo q multiplied by 1−(n/d); on nonunits all characters vanish. Multiplying by Λ(n) recovers λ(n). Each corresponding Dirichlet series converges absolutely in Re s>1. RH.1.2.1.1 gives the negative logarithmic derivative before pole removal. For principal χ, passing to Eχ adds 1/(s−1) to the logarithmic derivative, so its twisted-Mangoldt series is 1/(s−1)−E′χ/Eχ. A nonprincipal χ has no correction.
*provenance: ai*

No χ* is principal: by coprimality, choose an integer congruent to 1 modulo q and to a quadratic nonresidue modulo d, using the Chinese remainder theorem. At this unit χ* is −1. Thus only the untwisted principal character contributes the correction. Dividing the finite sum by φ(q), and using 1/(s−1)=s/(s−1)−1, yields the formula including the −1 built into G.
*provenance: ai*

`New.logDerivMean` · [grh/src/New/Reduction/Zeros/PrimeError.lean:56](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L56)
*provenance: ai*

```lean
def logDerivMean [NeZero q] (s : ℂ) : ℂ
```

`New.LSeries_lambdaKResidueClass_eq_add_logDerivMean` · [grh/src/New/Reduction/Zeros/PrimeError.lean:263–266](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L263-L266)
*provenance: ai*

```lean
lemma LSeries_lambdaKResidueClass_eq_add_logDerivMean (hd : d ≠ 2) (h_cop : q.Coprime d) {s : ℂ}
    (hs : 1 < s.re) :
    LSeries (fun n : ℕ ↦ lambdaKResidueClass d q n) s =
      s / (φ q * (s - 1)) + logDerivMean d q s
```

**Question.** Use a unit that is 1 modulo q and a nonsquare modulo d to test whether a twist can be principal. Which term contributes 1/(s−1), and how does that produce the −1 in G?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-014-S2 -->

## G-014-S2 · The Laplace transform in its initial half-plane

Node [RH.1.2.2](../../skeleton/nodes/RH.1.2.2.json) · computation · drafted
*provenance: ai*

Distinguish the half-plane of the transform interchange (Re s>2) from the half-plane of the Dirichlet-series identity (Re s>1).
*provenance: ai*

**Statement.** Fix an odd prime d and a positive integer q coprime to d. Write φ(q) for Euler’s totient, Λ for the von Mangoldt function and (·/d) for the Legendre symbol. Let λ(n)=Λ(n)(1−(n/d)) on n≡1 modulo q, and λ(n)=0 otherwise. For a Dirichlet character χ let Eχ be its entire L-function, obtained for a principal character by extending (s−1)L(s,χ) across 1 and otherwise equal to L(s,χ). For each χ modulo q let χ*=χ(·/d). Put $G(s)=(\sum_{\chi} (E'_{\chi^*}/E_{\chi^*}-E'_{\chi}/E_{\chi})(s)-1)/\varphi(q)$ and set c=Re G(1). For x>0 define $R(x)=\sum_{1\le n\le x}\lambda(n)(1/n-1/x)-\log(x)/\varphi(q)-c$. For Re s>2, ∫₀^∞ R(exp v)exp((1−s)v)dv=(G(s)/s−c)/(s−1).
*provenance: ai*

**Proof sketch.** For r=0,1 write S_r(y)=$y^{-r}\sum_{1\le n\le y} \lambda(n)n^{r-1}$. Under y=exp v the nth term starts at v=log n. Integrating n^(r−1)exp((1−s−r)v) from log n to infinity yields n^(−s)/(s+r−1). Exchanging sum and integral is valid since λ(n)≤2n and the series of n^(1−Re s) converges. Thus the transform of S_0−S_1 is D(s)/(s−1)−D(s)/s, with D the series in RH.1.2.1.
*provenance: ai*

The transforms of v and 1 are 1/(s−1)² and 1/(s−1). Subtract these with coefficients 1/φ(q) and c. After substituting D(s)=s/[φ(q)(s−1)]+G(s), the double-pole terms cancel exactly, leaving the stated formula.
*provenance: ai*

`New.LSeries_lambdaKResidueClass` · [grh/src/New/Reduction/Zeros/PrimeError.lean:230–233](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L230-L233)
*provenance: ai*

```lean
lemma LSeries_lambdaKResidueClass {s : ℂ} (hs : 2 < s.re) (r : ℕ) :
    LSeries (fun n : ℕ ↦ lambdaKResidueClass d q n) s =
      (s + r - 1) *
        ∫ v : ℝ in Set.Ioi 0, lambdaKSum d q r (rexp v) * Complex.exp ((1 - s) * v)
```

`New.integral_primeRemainder` · [grh/src/New/Reduction/Zeros/PrimeError.lean:293–295](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L293-L295)
*provenance: ai*

```lean
lemma integral_primeRemainder (hd : d ≠ 2) (h_cop : q.Coprime d) {s : ℂ} (hs : 2 < s.re) :
    ∫ v : ℝ in Set.Ioi 0, primeRemainder d q (Real.exp v) * Complex.exp ((1 - s) * v) =
      (logDerivMean d q s / s - re (logDerivMean d q 1)) / (s - 1)
```

**Question.** For r=0 and 1, integrate the nth term starting at v=log n. Which summable bound justifies the interchange at Re s>2? Track both transformed centering terms and cancel the apparent double pole.
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-014-S3 -->

## G-014-S3 · Meromorphic continuation of the weighted prime error

Node [RH.1.2](../../skeleton/nodes/RH.1.2.json) · assembly · drafted
*provenance: ai*

For the residue follow RH.1.2.3, New.tendsto_logDerivMean_residue (grh/src/New/Reduction/Zeros/PrimeError.lean:387–391). For centering, the real transform on x>2 and analyticity along [1,∞) give Im G(1)=0 in RH.1.2.4, New.ofReal_re_logDerivMean_one (same file:335–336).
*provenance: ai*

**Statement.** Fix a prime d≡7 modulo 8 and a positive integer q coprime to d. Write φ(q) for Euler’s totient, Λ for the von Mangoldt function and (·/d) for the Legendre symbol. Let λ(n)=Λ(n)(1−(n/d)) on n≡1 modulo q, and λ(n)=0 otherwise. For a Dirichlet character χ let Eχ be its entire L-function, obtained for a principal character by extending (s−1)L(s,χ) across 1 and otherwise equal to L(s,χ). For each χ modulo q let χ*=χ(·/d). Put $G(s)=(\sum_{\chi} (E'_{\chi^*}/E_{\chi^*}-E'_{\chi}/E_{\chi})(s)-1)/\varphi(q)$ and set c=Re G(1). For x>0 define $R(x)=\sum_{1\le n\le x}\lambda(n)(1/n-1/x)-\log(x)/\varphi(q)-c$. The real function v↦R(exp v) is measurable, and for v≥0 its absolute value is at most (|c|+5)exp v. Its Laplace transform with kernel exp((1−s)v) over v>0 continues meromorphically from Re s>2 to the plane. In Re ρ>0 it has at most simple poles. At ρ≠1 the residue is Σχ(ordρ Eχ−ordρ Eχ*)/[φ(q)ρ(1−ρ)], where ord is zero multiplicity. At s=1 the singularity is removable, and Lean’s convention that division by zero equals zero also assigns the residue formula the value 0 there.
*provenance: ai*

**Proof sketch.** The sums defining the remainder are finite on bounded intervals. For y=exp v each of the two sums S_r(y)=$y^{-r}\sum_{1\le n\le y} \lambda(n)n^{r-1}$, r=0,1, has at most y terms of absolute value at most 2, since 0≤λ(n)≤2n. Both are measurable by their floor cutoffs. For v≥0 the logarithm contributes v/φ(q)≤exp v, and the constant is bounded by |c|exp v. This gives the stated growth estimate.
*provenance: ai*

By RH.1.2.1 and RH.1.2.2 the continued transform is (G(s)/s−c)/(s−1); finite sums of meromorphic logarithmic derivatives give a meromorphic expression. Away from 0 and 1, RH.1.2.3 gives the residue including its sign. Near 1, G is analytic and RH.1.2.4 gives G(1)=c. The numerator vanishes there, so division by s−1 has a removable singularity. Only the positive half-plane is claimed for the simple-pole conclusion.
*provenance: ai*

Two finite-sum identities are useful when passing to the later inequality. For an integer A≥⌊z⌋ and z>0, replace the cutoff by 1≤n≤A and take the positive part of 1/n−1/z. It agrees with the old term for n≤z and vanishes above z. If A≥z, multiply inside by A and divide the sum by A. At modulus one the character sum contains a single term. The regularized zeta logarithmic derivative at 1 is Euler’s constant, so the definition of the Chowla–Selberg constant gives Re G₁(1)=−1−chowlaSelbergConst(d).
*provenance: ai*

For the separate size estimate, let N be a natural number. The case N=0 is immediate. For 1≤n≤N, N/n≤2⌊N/n⌋ because the floor is at least one. Multiply by Λ(n)≥0 and sum. The divisor convolution of Λ with the constant arithmetic function sends k to log k, so the sum of Λ(n)⌊N/n⌋ is the sum of log k for 1≤k≤N. Bound each term by log N and divide by N. This gives ∑Λ(n)/n≤2 log N.
*provenance: ai*

`New.lambdaKResidueClass` · [grh/src/New/Reduction/Zeros/PrimeError.lean:45](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L45)
*provenance: ai*

```lean
def lambdaKResidueClass (n : ℕ) : ℝ
```

`New.primeRemainder` · [grh/src/New/Reduction/Zeros/PrimeError.lean:65](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L65)
*provenance: ai*

```lean
def primeRemainder [NeZero q] (x : ℝ) : ℝ
```

`New.isPolar_primeRemainder` · [grh/src/New/Reduction/Zeros/PrimeError.lean:414–418](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L414-L418)
*provenance: ai*

```lean
lemma isPolar_primeRemainder (hd : d % 8 = 7) (h_cop : q.Coprime d) :
    IsPolar (fun v : ℝ ↦ primeRemainder d q (Real.exp v)) fun s : ℂ ↦
      (∑ ψ : DirichletCharacter ℂ q,
        (analyticOrderNatAt (entireL ψ) s - analyticOrderNatAt (entireL (quadTwist ψ d)) s : ℂ)) /
        φ q / (s * (1 - s))
```

**Question.** From E(z)=(z−ρ)ᵐu(z) with u(ρ)≠0 derive the sign of the residue away from 0,1. At 1, c=Re G(1) is real by definition; what separate argument proves G(1)=c and makes the singularity removable?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-014-S4 -->

## G-014-S4 · Finite differences before and after taking logarithms

Node [RH.1.3.1](../../skeleton/nodes/RH.1.3.1.json) · inequality · drafted
*provenance: ai*

This step permits any prime d and modulus q>0. RH.1.3.1.1 gives the Chebyshev input. The centering constant c drops out on subtraction.
*provenance: ai*

**Statement.** Let d be any prime and q any positive integer. Write φ(q) for Euler’s totient, Λ for the von Mangoldt function and (·/d) for the Legendre symbol. Let λ(n)=Λ(n)(1−(n/d)) on n≡1 modulo q, and λ(n)=0 otherwise. For a Dirichlet character χ let Eχ be its entire L-function, obtained for a principal character by extending (s−1)L(s,χ) across 1 and otherwise equal to L(s,χ). For each χ modulo q let χ*=χ(·/d). Put $G(s)=(\sum_{\chi} (E'_{\chi^*}/E_{\chi^*}-E'_{\chi}/E_{\chi})(s)-1)/\varphi(q)$ and set c=Re G(1). For x>0 define $R(x)=\sum_{1\le n\le x}\lambda(n)(1/n-1/x)-\log(x)/\varphi(q)-c$. For 1≤y≤z, |R(z)−R(y)|≤13(z−y)/y. Consequently |R(exp v)−R(exp u)|≤26(v−u) for 0≤u≤v≤u+1.
*provenance: ai*

**Proof sketch.** Write A(t)=$\sum_{0\le n\le t}\lambda(n)$−t/φ(q), where the n=0 term is zero. Since 0≤λ(n)≤2Λ(n), RH.1.3.1.1 gives Σλ(n)≤12t and |A(t)|≤13t. For y≥1, integrate A(t)/t² from 1 to y. The finite sum contributes λ(n)$\int_n^y dt/t^2$=λ(n)(1/n−1/y) for 1≤n≤y. The continuous term integrates to −log y/φ(q). Thus the integral equals R(y)+c, including when y is an integer.
*provenance: ai*

Subtract the identity at y from that at z. The integrand on [y,z] has magnitude ≤13/t≤13/y, yielding the first estimate. Set y=exp u and z=exp v, so (z−y)/y=exp(v−u)−1. By convexity, exp h−1≤(e−1)h≤2h on 0≤h≤1. This proves the log-scale estimate.
*provenance: ai*

`New.primeRemainder_eq_integral_countError_sub` · [grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean:80–81](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L80-L81)
*provenance: ai*

```lean
lemma primeRemainder_eq_integral_countError_sub {y : ℝ} (hy : 1 ≤ y) :
    primeRemainder d q y = (∫ t in 1..y, countError d q t / t ^ 2) - re (logDerivMean d q 1)
```

`New.abs_primeRemainder_sub_le` · [grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean:116–117](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L116-L117)
*provenance: ai*

```lean
lemma abs_primeRemainder_sub_le {y z : ℝ} (hy : 1 ≤ y) (hyz : y ≤ z) :
    |primeRemainder d q z - primeRemainder d q y| ≤ 13 * ((z - y) / y)
```

`New.abs_primeRemainder_exp_sub_le` · [grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean:137–138](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L137-L138)
*provenance: ai*

```lean
lemma abs_primeRemainder_exp_sub_le {u v : ℝ} (hu : 0 ≤ u) (huv : u ≤ v) (hvu : v ≤ u + 1) :
    |primeRemainder d q (rexp v) - primeRemainder d q (rexp u)| ≤ 26 * (v - u)
```

**Question.** Starting from the Chebyshev bound ΣΛ(n)≤6t, derive 13/t for the integrand, keeping the centering term t/φ(q). Exactly where are y≥1 and 0≤v−u≤1 used to get the constants 13 and 26?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-014-S5 -->

## G-014-S5 · One zero-free region for a fixed character

Node [RH.1.3.2](../../skeleton/nodes/RH.1.3.2.json) · inequality · drafted
*provenance: ai*

The threshold is for one character. With χ fixed, assume ℓ≥10¹⁰ and N≤exp ℓ in the explicit version; its real-character hypothesis reads 1/ℓ≤|regularL(χ,z)| for |z−1|≤1/ℓ.
*provenance: ai*

**Statement.** Let χ be a fixed Dirichlet character of positive modulus. Write Eχ for the entire regularization of the Dirichlet L-function of χ: for the principal character remove the pole by multiplying by s−1 and taking the analytic value at 1; otherwise use L(s,χ). There exists l₀ depending on χ and its modulus such that for each real l≥l₀ and every complex s with Re s≥1−1/l²⁵ and |s|≤exp l, both Eχ(s)≠0 and |E′χ(s)/Eχ(s)|≤2l²⁵.
*provenance: ai*

**Proof sketch.** The local zero-free-region module uses a regularized function and compares its value at s with that at s+2η, where η=l⁻²⁵. In the indicated region the shifted lower bound is 12/l²²; the derivative bound on the intervening segment makes the change at most 4/l²². Nonvanishing and a logarithmic-derivative estimate follow. The proof handles a possible real-character difficulty near 1 by an initial neighborhood depending on χ. The regularization is then converted to Eχ and its logarithmic derivative. Choosing l at least 10¹⁰, large enough for that neighborhood and for the fixed modulus, yields the announced eventual assertion.
*provenance: ai*

`New.norm_logDeriv_entireL_le` · [grh/src/Lib/Analytic/PrimeNumberTheorem/ZeroFreeRegion.lean:163–167](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/PrimeNumberTheorem/ZeroFreeRegion.lean#L163-L167)
*provenance: ai*

```lean
lemma norm_logDeriv_entireL_le (χ : DirichletCharacter ℂ N) {s : ℂ} {l : ℝ}
    (hl : 10 ^ 10 ≤ l) (hN : N ≤ rexp l)
    (h_near : χ ^ 2 = 1 → ∀ z : ℂ, ‖z - 1‖ ≤ 1 / l → 1 / l ≤ ‖regularL χ z‖)
    (h_re : 1 - 1 / l ^ 25 ≤ s.re) (h_norm : ‖s‖ ≤ rexp l) :
    entireL χ s ≠ 0 ∧ ‖logDeriv (entireL χ) s‖ ≤ 2 * l ^ 25
```

`New.eventually_norm_logDeriv_entireL_le` · [grh/src/Lib/Analytic/PrimeNumberTheorem/ZeroFreeRegion.lean:196–198](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/PrimeNumberTheorem/ZeroFreeRegion.lean#L196-L198)
*provenance: ai*

```lean
theorem eventually_norm_logDeriv_entireL_le (χ : DirichletCharacter ℂ N) :
    ∀ᶠ l : ℝ in atTop, ∀ s : ℂ, 1 - 1 / l ^ 25 ≤ s.re → ‖s‖ ≤ rexp l →
      entireL χ s ≠ 0 ∧ ‖logDeriv (entireL χ) s‖ ≤ 2 * l ^ 25
```

**Question.** In the explicit lemma identify the special near-1 premise when χ²=1. How does fixing χ before choosing ℓ₀ supply it, and why is the bound on |s| rather than just |Im s| relevant to the later disc?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-014-S6 -->

## G-014-S6 · A Tauberian theorem for a divided difference

Node [RH.1.3.3](../../skeleton/nodes/RH.1.3.3.json) · appeal-to-input · drafted
*provenance: ai*

The Tauberian statement assumes one fixed A for the analytic region and allows a new threshold for each B. Verify the disc bound using |s|≤exp ℓ as well as the real-part restriction.
*provenance: ai*

**Statement.** Let R be a measurable real function, F a complex function, and L a real constant. Assume |R(v)−R(u)|≤L(v−u) when 0≤u≤v≤u+1. For Re s>2 suppose ∫₀^∞ R(v)exp((1−s)v)dv=(F(s)−F(1))/(s−1). Suppose some fixed natural A has the following property: for each sufficiently large real l, F is complex differentiable and |F(s)|≤l^A whenever Re s≥1−1/l^A and |s|≤exp l. Then for each natural B, |R(u)|≤1/u^B for every sufficiently large real u.
*provenance: ai*

**Proof sketch.** For large u set k=floor(u^(2B+4)) and H=(k+1)/u. Differentiate the transform k times at 1+H and normalize by the constant turning v^kexp(−Hv) into a gamma density. This coefficient averages R around the mean u with standard deviation u/√(k+1). Chaining the given unit-step bounds makes R Lipschitz on the whole ray. The moment bound then controls the difference between the coefficient and R(u) by 2L/u^(B+1).
*provenance: ai*

Put l=(2B+5)log u and η=l^(−A). The disc of radius H+η about 1+H fits in the controlled region for large u. Use the removable divided difference of F at 1 and Cauchy’s estimate there. The extra η in the radius yields a geometric gain in k, bounding the same normalized coefficient by 1/u^(B+1). Adding the errors gives (1+2L)/u^(B+1), which is ≤1/u^B eventually.
*provenance: ai*

`New.norm_taylorCoeff_dslope_le_inv_pow` · [grh/src/Lib/Analytic/PrimeNumberTheorem/Tauberian.lean:292–296](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/PrimeNumberTheorem/Tauberian.lean#L292-L296)
*provenance: ai*

```lean
lemma norm_taylorCoeff_dslope_le_inv_pow {u l H : ℝ} {A B k : ℕ} (hu : 0 < u) (hl : 1 ≤ l)
    (H_eq : H = (k + 1) / u) (hH : 1 < H) (hH_le : 4 * H ≤ u * u ^ (2 * B + 4))
    (h_pow : l ^ (2 * A) ≤ u) (h_exp : u ^ (3 * B + 7) ≤ rexp (√u / 2))
    (hF : ∀ s ∈ closedBall (1 + H : ℂ) (H + 1 / l ^ A), DifferentiableAt ℂ F s ∧ ‖F s‖ ≤ l ^ A) :
    ‖(-H) ^ k * H / k ! * iteratedDeriv k (dslope F 1) (1 + H)‖ ≤ 1 / u ^ (B + 1)
```

`New.eventually_abs_le_inv_pow_of_transform` · [grh/src/Lib/Analytic/PrimeNumberTheorem/Tauberian.lean:319–325](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/PrimeNumberTheorem/Tauberian.lean#L319-L325)
*provenance: ai*

```lean
theorem eventually_abs_le_inv_pow_of_transform (hR : Measurable R)
    (h_lip : ∀ u v : ℝ, 0 ≤ u → u ≤ v → v ≤ u + 1 → |R v - R u| ≤ L * (v - u))
    (h_transform : ∀ s : ℂ, 2 < s.re →
      (F s - F 1) / (s - 1) = ∫ v in Ioi (0 : ℝ), R v * cexp ((1 - s) * v)) {A : ℕ}
    (hF : ∀ᶠ l : ℝ in atTop, ∀ s : ℂ, 1 - 1 / l ^ A ≤ s.re → ‖s‖ ≤ rexp l →
      DifferentiableAt ℂ F s ∧ ‖F s‖ ≤ l ^ A) (B : ℕ) :
    ∀ᶠ u : ℝ in atTop, |R u| ≤ 1 / u ^ B
```

**Question.** Why does H=(k+1)/u center the gamma average at u, and what does the unit-step Lipschitz estimate control? On the independent Cauchy side, which extra radius produces the gain over Hᵏ?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-014-S7 -->

## G-014-S7 · A pointwise estimate at the second cutoff

Node [RH.1.3](../../skeleton/nodes/RH.1.3.json) · assembly · drafted
*provenance: ai*

Fix d,q and B before the cutoff y varies. Distinguish this eventual pointwise bound from choosing some auxiliary cutoff in a window.
*provenance: ai*

**Statement.** Fix an odd prime d and a positive integer q coprime to d. Write φ(q) for Euler’s totient, Λ for the von Mangoldt function and (·/d) for the Legendre symbol. Let λ(n)=Λ(n)(1−(n/d)) on n≡1 modulo q, and λ(n)=0 otherwise. For a Dirichlet character χ let Eχ be its entire L-function, obtained for a principal character by extending (s−1)L(s,χ) across 1 and otherwise equal to L(s,χ). For each χ modulo q let χ*=χ(·/d). Put $G(s)=(\sum_{\chi} (E'_{\chi^*}/E_{\chi^*}-E'_{\chi}/E_{\chi})(s)-1)/\varphi(q)$ and set c=Re G(1). For x>0 define $R(x)=\sum_{1\le n\le x}\lambda(n)(1/n-1/x)-\log(x)/\varphi(q)-c$. For every natural number B there exists Y=Y(d,q,B) such that every real y≥Y satisfies |R(y)|≤1/(log y)^B. In particular R(y) tends to zero as y tends to infinity.
*provenance: ai*

**Proof sketch.** Apply RH.1.3.1 to E(v)=R(exp v), a measurable function. This supplies the unit-step Lipschitz bound required by RH.1.3.3. By RH.1.2.2 and RH.1.2.4 its Laplace transform is the divided difference at 1 of F(s)=G(s)/s. RH.1.3.2 gives bounds 2l²⁵ for each of the finitely many logarithmic derivatives occurring in G, on Re s≥1−l⁻²⁵, |s|≤exp l. Take the largest of their finitely many thresholds and then l≥8N+2, where N is the number of characters modulo q.
*provenance: ai*

On the smaller region Re s≥1−l⁻²⁶ and the same height bound, |s|≥1/2 and all denominators are nonzero. The triangle inequality for the 2N logarithmic derivatives and the extra constant 1 gives |F(s)|≤(8N+2)l²⁵≤l²⁶; F is analytic there. RH.1.3.3 now applies with A=26. Substitute v=log y in its estimate for large v. Taking B=1 gives the final limit.
*provenance: ai*

`New.eventually_norm_logDerivMean_div_le` · [grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean:178–181](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L178-L181)
*provenance: ai*

```lean
lemma eventually_norm_logDerivMean_div_le : ∀ᶠ l : ℝ in atTop, ∀ s : ℂ,
    1 - 1 / l ^ 26 ≤ s.re → ‖s‖ ≤ rexp l →
      DifferentiableAt ℂ (fun z : ℂ ↦ logDerivMean d q z / z) s ∧
        ‖logDerivMean d q s / s‖ ≤ l ^ 26
```

`New.eventually_abs_primeRemainder_le` · [grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean:217–218](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L217-L218)
*provenance: ai*

```lean
theorem eventually_abs_primeRemainder_le (hd : d ≠ 2) (h_cop : q.Coprime d) (B : ℕ) :
    ∀ᶠ y : ℝ in atTop, |primeRemainder d q y| ≤ 1 / y.log ^ B
```

`New.tendsto_primeRemainder` · [grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean:233–234](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L233-L234)
*provenance: ai*

```lean
theorem tendsto_primeRemainder (hd : d ≠ 2) (h_cop : q.Coprime d) :
    Tendsto (primeRemainder d q) atTop (𝓝 0)
```

**Question.** After taking the maximum of the finitely many character thresholds, why does exponent 26 absorb all constants and keep the region inside the exponent-25 zero-free regions? Which change of variable yields a pointwise estimate at every large cutoff, and what may its threshold depend on?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

## Scope of a verdict

A positive verdict concerns the stated step and its correspondence to the cited G declaration. Input proofs and other nodes have separate records. After M1 passes, the owner enters each verdict and actual reading time in the [verdict form](VERDICTS.md).
*provenance: ai*
