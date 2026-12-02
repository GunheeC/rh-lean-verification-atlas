# 2026-W50 · From a one-sided prime bound to nonvanishing

The editorial reading budget is 3–4 hours. The excerpts reproduce declaration headers from pinned G. Before entering a verdict, consult the [dated weekly machine result](MACHINE.md) and [types printed by Lean](M1_TYPES.md).
*provenance: ai*

The five public theorems use the half-plane result RH.1. Inside it RH.1.1 turns an eventual upper bound for each admissible prime twist into nonvanishing to the right of β. Follow how one prime works for all the characters and how the sign of a residue rules out a zero. [Target G map](../../targets/G/MAP.md)
*provenance: ai*

Pinned G source `72fead102f663d5c7a407964a13dc0cf9d977207` · Atlas skeleton revision `7725d493d7046052b2f4e2ee22c6cc022a260b42`.
*provenance: ai*

## Inputs and background

Take the eventual bound in the criterion as a hypothesis. The project input RH.1.2 supplies the meromorphic transform and identifies its residues as a weighted difference of zero orders. Its derivation is the subject of W51. The zero-density and Landau inputs from Lib are stated at their points of use below. [Transform and residues](../../skeleton/nodes/RH.1.2.json) The [input inventory](machine_inputs.json) lists direct project dependencies by name, and identifies routine toolchain modules. The [M1 receipt](machine.json) distinguishes type dependencies from proof dependencies for each declaration.
*provenance: ai*

<!-- step G-013-S1 -->

## G-013-S1 · Counting primes with a zero in a quadratic twist family

Node [RH.1.1.1.1](../../skeleton/nodes/RH.1.1.1.1.json) · inequality · drafted
*provenance: ai*

Fix the modulus N≥1, δ>0, height H and residue class before X varies. Each prime in the class must be 7 modulo 8 and coprime to N. The zero region includes its boundary Re s=1/2+9δ and |Im s|=H.
*provenance: ai*

**Statement.** Fix an integer N ≥ 1, real numbers δ > 0 and H, and a residue class a modulo N. Assume that every prime d in a satisfies d ≡ 7 modulo 8 and gcd(N,d) = 1. Put σ = 1/2 + 9δ. For each positive integer X count the primes d ≤ X in a for which there exist a Dirichlet character ξ modulo N and a complex number s with Re s ≥ σ, |Im s| ≤ H and L(s,ξ(·/d)) = 0. Here (·/d) is the Legendre symbol, and ξ(·/d) denotes the product character modulo Nd. Each such prime is counted once. The count is O(X^(1−δ/2)) as X tends to infinity through the integers, with the fixed parameters allowed in the constant and threshold.
*provenance: ai*

**Proof sketch.** For a primitive character ψ of conductor M, consider primes d ≡ 7 modulo 8 coprime to M with Md ≤ T². A zero of the twist in the stated region forces its theta tail integral J to exceed T^(2δ) for sufficiently large T. Here J integrates the sum of the absolute values of the theta series for the twist and its Möbius-weighted coefficients over u > 1/T against du/u. G obtains the lower bound by three-lines interpolation. Quadratic reciprocity rewrites each twisting coefficient as a Jacobi symbol in d. A smoothed mean-square estimate and Cauchy–Schwarz give a total tail bound O(T^(2+δ)). Positivity and division by T^(2δ) therefore bound the number of exceptional primes for ψ by O(T^(2−δ)).
*provenance: ai*

For arbitrary ξ modulo N choose its inducing primitive character ψ with conductor M dividing N. The extra Euler factors are nonzero at any candidate s because Re s > 0, so a zero for the twist of ξ gives one for the twist of ψ. Set T² = NX. For d ≤ X one has Md ≤ T². The bad primes lie in the union of the exceptional sets over the finitely many ξ, and T^(2−δ) = (NX)^(1−δ/2). Summing the bounds gives the stated estimate. The interpolation and mean-square bounds are substantial inputs proved within the project.
*provenance: ai*

`New.zero_density_quadTwist` · [grh/src/Lib/Analytic/QuadraticTwist.lean:732–735](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean#L732-L735)
*provenance: ai*

```lean
lemma zero_density_quadTwist {N : ℕ} [NeZero N] {δ : ℝ} (hδ : 0 < δ) (H : ℝ) {a : ZMod N}
    (h_class : ∀ d : ℕ, d.Prime → (d : ZMod N) = a → d % 8 = 7 ∧ N.Coprime d) :
    (fun X : ℕ ↦ (#{d ∈ Ioc 0 X | IsBadPrime a (1 / 2 + 9 * δ) H d} : ℝ)) =O[atTop]
      fun X : ℕ ↦ (X : ℝ) ^ (1 - δ / 2)
```

**Question.** What is counted once even if several characters or zeros witness failure? Starting from the two bounds for the theta tail at conductor M, recover the exponent 1−δ/2 after setting T²=NX.
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-013-S2 -->

## G-013-S2 · A common prime for all the twists

Node [RH.1.1.1](../../skeleton/nodes/RH.1.1.1.json) · appeal-to-input · drafted
*provenance: ai*

The class is a unit modulo q>0. Fix H and β>1/2 first. Check nonvanishing on Re s≥β, |Im s|≤H, including real s at the heights used later.
*provenance: ai*

**Statement.** Let q>0, let a be a unit modulo q, and suppose every prime d in class a satisfies d≡7 modulo 8 and gcd(d,q)=1. For each real H and β>1/2 there is a prime d in class a such that Eχ*(s)≠0 for every Dirichlet character χ modulo q and every s with Re s≥β and |Im s|≤H. Here χ*=χ(·/d), with (·/d) the Legendre symbol. Write Eχ for the entire regularization of the Dirichlet L-function of χ: for the principal character remove the pole by multiplying by s−1 and taking the analytic value at 1; otherwise use L(s,χ).
*provenance: ai*

**Proof sketch.** For β≥1 use the larger region starting at 3/4. Otherwise set δ=(β−1/2)/9>0. Call a prime bad if one of the finitely many characters has a twisted zero in the specified region. The project theorem in RH.1.1.1.1 bounds the count of such primes up to X by O(X^(1−δ/2)); its implied constant may depend on the fixed data. If every prime in the class were bad, summing log(p)/p over dyadic intervals would give a convergent series: the interval [2^j,2^(j+1)] contributes O((j+1)2^(−jδ/2)). This contradicts divergence of the prime sum in a unit class. Thus a single good d works, with the existential quantifier before the character quantifier.
*provenance: ai*

`New.exists_entireL_quadTwist_ne_zero` · [grh/src/Lib/Analytic/QuadraticTwist.lean:796–800](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean#L796-L800)
*provenance: ai*

```lean
lemma exists_entireL_quadTwist_ne_zero {N : ℕ} [NeZero N] {β : ℝ} (H : ℝ) {a : ZMod N}
    (hβ : 1 / 2 < β) (ha : IsUnit a)
    (h_class : ∀ d : Primes, ((d : ℕ) : ZMod N) = a → (d : ℕ) % 8 = 7 ∧ N.Coprime d) :
    ∃ d : Primes, ((d : ℕ) : ZMod N) = a ∧ ∀ (ξ : DirichletCharacter ℂ N) (s : ℂ),
      β ≤ s.re → |s.im| ≤ H → entireL (quadTwist ξ d) s ≠ 0
```

**Question.** Suppose every prime in the unit class is bad. What upper bound does the preceding count give for the sum of log p / p on [2ʲ,2ʲ⁺¹)? Why does the resulting contradiction select the same d for all χ and all s in the box?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-013-S3 -->

## G-013-S3 · Positivity of the Taylor terms

Node [RH.1.1.2.1](../../skeleton/nodes/RH.1.1.2.1.json) · inequality · drafted
*provenance: ai*

Use a positive measure μ and a real measurable X≤0 everywhere. At a real interior convergence point the analytic germ agrees with F(z)=∫exp(zX)dμ; convergence of its Taylor series at a real σ≤z is an additional hypothesis.
*provenance: ai*

**Statement.** For a positive measure μ and a real measurable X≤0, let F(z)=∫exp(zX)dμ. At a real interior convergence point z suppose an analytic germ g agrees with F. If the Taylor series of g around z converges at a real σ≤z, then ∫exp(σX)dμ is finite.
*provenance: ai*

**Proof sketch.** Choose ε>0 with z−ε an interior convergence point. Every polynomial in |X| times exp(zX) is integrable, because t^kexp(−εt/2) is bounded on t≥0; the same bound in a smaller neighborhood justifies differentiation under the integral. Thus the kth Taylor term at σ is the integral of exp(zX)((σ−z)X)^k/k!. Each integrand is nonnegative. The monotone convergence theorem identifies the sum of the integrals with the integral of exp(σX). The assumed finite Taylor sum proves convergence.
*provenance: ai*

If g is analytic in a ball about a and agrees with F on the right, choose z>a close enough that a ball of half that radius about z still lies inside. The same argument then reaches every real σ just to the left of a. This is the step used at the real convergence boundary.
*provenance: ai*

`New.mem_integrableExpSet_of_summable_taylor` · [grh/src/Lib/Analytic/Landau.lean:47–51](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Landau.lean#L47-L51)
*provenance: ai*

```lean
lemma mem_integrableExpSet_of_summable_taylor {μ : Measure ℝ} {X : ℝ → ℝ} (hX : Measurable X)
    (hX_nonpos : ∀ y : ℝ, X y ≤ 0) {z σ : ℝ} (hz : z ∈ interior (integrableExpSet X μ)) {g : ℂ → ℂ}
    (hg_eq : g =ᶠ[𝓝 (z : ℂ)] complexMGF X μ) (hσ_le : σ ≤ z)
    (hg : Summable fun k : ℕ ↦ (k ! : ℂ)⁻¹ • (σ - z : ℂ) ^ k • iteratedDeriv k g z) :
    σ ∈ integrableExpSet X μ
```

`New.exists_Ioi_subset_integrableExpSet_of_analyticAt` · [grh/src/Lib/Analytic/Landau.lean:160–164](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Landau.lean#L160-L164)
*provenance: ai*

```lean
lemma exists_Ioi_subset_integrableExpSet_of_analyticAt {μ : Measure ℝ} {X : ℝ → ℝ}
    (hX : Measurable X) (hX_nonpos : ∀ y : ℝ, X y ≤ 0) {a : ℝ}
    (ha : Ioi a ⊆ interior (integrableExpSet X μ)) {g : ℂ → ℂ} (hg : AnalyticAt ℂ g a)
    (hg_eq : ∀ᶠ x : ℝ in 𝓝[>] a, g =ᶠ[𝓝 (x : ℂ)] complexMGF X μ) :
    ∃ b : ℝ, b < a ∧ Ioi b ⊆ integrableExpSet X μ
```

**Question.** For σ≤z and X≤0, which sign makes all integrated Taylor terms nonnegative? Where is an interior convergence point strictly to the left of z needed before applying monotone convergence?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-013-S4 -->

## G-013-S4 · Landau’s argument for the transform

Node [RH.1.1.2](../../skeleton/nodes/RH.1.1.2.json) · appeal-to-input · drafted
*provenance: ai*

Assume β>0, real measurability, the IsPolar growth/continuation hypotheses, eventual one-sided domination, and the residue sign at every real t>β. Distinguish this real hypothesis from the conclusion for complex ρ.
*provenance: ai*

**Statement.** Let E be real and measurable, |E(v)|≤C exp v for v≥0. Suppose its transform Φ(s)=∫₀^∞ E(v)exp((1−s)v)dv for Re s>2 continues meromorphically to the plane and has at most simple poles in Re s>0, with residues r(s), zero at regular points. If β>0, E(v)≤exp((β−1)v) eventually and Re r(t)≥0 for all real t>β, then r(ρ)=0 whenever Re ρ>β.
*provenance: ai*

**Proof sketch.** Choose K≥1 so K exp(βv)≥E(v)exp v on v≥0. The eventual bound treats the tail; the growth bound supplies a finite K on the initial compact interval. The difference is the density of a positive measure. Its transform F(s), with kernel exp(−sv), agrees far to the right with Ψ(s)=K/(s−β)−Φ(s). Let a be the supremum of β and the real points where the positive transform fails to converge. The far-right convergence bounds a, and F is analytic on Re s>a by dominated differentiation. Uniqueness of meromorphic continuation gives agreement there, allowing removable point values.
*provenance: ai*

If a>β, the limiting value of (t−a)F(t) as t decreases to a equals −r(a). It is real and nonnegative, while the hypothesis gives Re(−r(a))≤0. Hence Ψ has zero residue at a and its possible simple pole is removable. Apply RH.1.1.2.1 to an analytic extension near a. This extends integrability to a whole real interval to its left, contradicting the definition of a. Thus a=β and every possible pole right of β is removable.
*provenance: ai*

`New.IsPolar.landau` · [grh/src/Lib/Analytic/Landau.lean:217–220](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Landau.lean#L217-L220)
*provenance: ai*

```lean
lemma IsPolar.landau {r : ℂ → ℂ} (h : IsPolar E r) {β : ℝ} (hβ : 0 < β)
    (hr : ∀ x : ℝ, β < x → 0 ≤ (r x).re) (hE_le : ∀ᶠ v : ℝ in atTop, E v ≤ Real.exp ((β - 1) * v))
    {ρ : ℂ} (hρ : β < ρ.re) :
    r ρ = 0
```

**Question.** Why can one K dominate exp(v)E(v) by K exp(βv) on the entire ray? If its positive transform has abscissa a>β, why must its possible simple-pole residue vanish, and what contradicts the definition of a?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-013-S5 -->

## G-013-S5 · Nonvanishing on the closed right half-plane

Node [RH.1.1.3.1](../../skeleton/nodes/RH.1.1.3.1.json) · case-split · drafted
*provenance: ai*

Fix χ of positive modulus q. Separate L(s,χ) from the entire Eχ, which regularizes the principal pole at 1.
*provenance: ai*

**Statement.** For any Dirichlet character χ of positive modulus q and any complex s with Re s≥1, if χ is nonprincipal or s≠1, then L(s,χ)≠0. At the excluded pair, the principal character at s=1, removing the pole gives the finite product of 1−1/p over primes p dividing q, which is nonzero.
*provenance: ai*

**Proof sketch.** Apply the pinned Mathlib nonvanishing theorem to χ and s under the stated disjunction. Its boundary case treats Re s=1 and its open-half-plane case uses nonvanishing of the convergent Dirichlet series. For the extra regularized value at 1, Mathlib defines the principal value by the displayed finite product. Every contributing prime p≥2 gives a positive factor; for q=1 the empty product is 1. Off 1, multiplying by s−1 preserves nonvanishing. This is the closed-half-plane input used for the sign of the real residues.
*provenance: ai*

`New.entireL_ne_zero` · [grh/src/Lib/Analytic/EntireLFunction.lean:131](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L131)
*provenance: ai*

```lean
lemma entireL_ne_zero (hs : 1 ≤ s.re) : entireL χ s ≠ 0
```

**Question.** At Re s=1 which pair (χ,s) needs a separate value for the regularized function? Show why that value is nonzero also for modulus 1.
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-013-S6 -->

## G-013-S6 · Reading orders from the sign and from a zero residue

Node [RH.1.1.3](../../skeleton/nodes/RH.1.1.3.json) · computation · drafted
*provenance: ai*

Use the twisted nonvanishing hypothesis on the whole real ray for the sign, and at the candidate ρ for the conclusion. The transform at 1 uses its removable value.
*provenance: ai*

**Statement.** Let β>1/2 and q>0. For every character χ modulo q write mχ(s) for the zero order of Eχ at s, and n(s)=Σχ mχ(s). Write Eχ for the entire regularization of the Dirichlet L-function of χ: for the principal character remove the pole by multiplying by s−1 and taking the analytic value at 1; otherwise use L(s,χ). Where the twists have zero order, the residue is n(s)/(φ(q)s(1−s)) away from 0 and 1. On the real ray t>β it has nonnegative real part if all twists are nonvanishing there. If it vanishes at ρ≠1 with Re ρ>β and all twists are nonvanishing at ρ, then every Eχ(ρ) is nonzero. The residue at 1 is zero by the removable value of the prime-error transform.
*provenance: ai*

**Proof sketch.** RH.1.1.3.1 gives ordinary nonvanishing on Re s≥1, away from the pole of the principal L-function. At 1 the principal regularization equals the product of 1−1/p over primes p dividing q, which is nonzero because each factor is positive. Away from 1 its extra factor s−1 is nonzero. Thus each Eχ is nonzero on Re s≥1 and none is identically zero. Locally Eχ is a nonvanishing factor times a power of s−ρ, and mχ is the nonnegative integer exponent. For β<t<1, φ(q)t(1−t)>0. For t>1 the numerator is zero, and at t=1 the residue has already been set to zero by removability. This proves the sign. At a complex ρ as in the statement, φ(q)ρ(1−ρ)≠0. Its zero residue forces the sum n(ρ) to vanish, so every nonnegative mχ(ρ) is zero. The local factorization then gives the claimed nonvanishing.
*provenance: ai*

`New.analyticOrderNatAt_entireL_eq_zero_iff` · [grh/src/Lib/Analytic/EntireLFunction.lean:172–173](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L172-L173)
*provenance: ai*

```lean
lemma analyticOrderNatAt_entireL_eq_zero_iff (s : ℂ) :
    analyticOrderNatAt (entireL χ) s = 0 ↔ entireL χ s ≠ 0
```

`New.LFunction_ne_zero_of_primeRemainder_le` · [grh/src/New/Reduction/Zeros/Criterion.lean:37–42](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L37-L42)
*provenance: ai*

```lean
theorem New.LFunction_ne_zero_of_primeRemainder_le {q₀ : ℕ} [NeZero q₀] (hq₀ : 8 ∣ q₀) {d₀ : ℕ}
    (hd₀_mod : d₀ % 8 = 7) (hd₀_cop : d₀.Coprime q₀) {β : ℝ} (hβ : 1 / 2 < β)
    (h_bound : ∀ d : Primes, (d : ℕ) ≡ d₀ [MOD q₀] →
      ∀ᶠ x : ℝ in atTop, primeRemainder d q₀ x ≤ x ^ (β - 1))
    (ψ : DirichletCharacter ℂ q₀) {ρ : ℂ} (hρ_ne : ρ ≠ 1) (hρ_re : β < ρ.re) :
    ψ.LFunction ρ ≠ 0
```

**Question.** On the real ray t>β, check the sign separately below 1, at 1, and above 1. At complex ρ≠1, why does a zero residue force every untwisted order to be zero after all twisted orders vanish?
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-013-S7 -->

## G-013-S7 · The one-sided criterion

Node [RH.1.1](../../skeleton/nodes/RH.1.1.json) · assembly · drafted
*provenance: ai*

Fix β>1/2, q>0 divisible by 8 and admissible d₀. For each prime in the class assume the eventual upper bound for the real weighted remainder R_d(x); its threshold can depend on d. The output concerns every χ modulo this q and Re ρ>β, ρ≠1.
*provenance: ai*

**Statement.** Fix β>1/2, a positive multiple q of 8 and a natural number d₀ coprime to q with d₀≡7 modulo 8. For each prime d≡d₀ modulo q use the following notation. Write φ(q) for Euler’s totient, Λ for the von Mangoldt function and (·/d) for the Legendre symbol. Let λ(n)=Λ(n)(1−(n/d)) on n≡1 modulo q, and λ(n)=0 otherwise. For a Dirichlet character χ let Eχ be its entire L-function, obtained for a principal character by extending (s−1)L(s,χ) across 1 and otherwise equal to L(s,χ). For each χ modulo q let χ*=χ(·/d). Put $G(s)=(\sum_{\chi} (E'_{\chi^*}/E_{\chi^*}-E'_{\chi}/E_{\chi})(s)-1)/\varphi(q)$ and set c=Re G(1). For x>0 define $R_d(x)=\sum_{1\le n\le x}\lambda(n)(1/n-1/x)-\log(x)/\varphi(q)-c$. If for each such d there exists a real X(d) such that $R_d(x)\le x^{\beta-1}$ for all real x≥X(d), then every Dirichlet character ψ modulo q satisfies L(ρ,ψ)≠0 for every ρ≠1 with Re ρ>β.
*provenance: ai*

**Proof sketch.** Fix ψ and ρ first. With H=|Im ρ|, choose one prime d in the specified class by RH.1.1.1. Its twist works for every character at once, both at ρ and at every real t>β. The congruence conditions give d≡7 modulo 8 and gcd(d,q)=1. RH.1.2 gives the transform of $R_d(\exp v)$ with at most simple poles and specifies their residues. At the points just listed every twisted order is zero, so the residue is the sum of untwisted orders divided by φ(q)s(1−s), interpreted at 1 by removability.
*provenance: ai*

By RH.1.1.3 these residues are nonnegative on the real ray. For this one d, write x=exp v in the assumed inequality. RH.1.1.2 now kills the residue at ρ. RH.1.1.3 gives Eψ(ρ)≠0. Removing the possible principal factor ρ−1 gives the assertion.
*provenance: ai*

`New.LFunction_ne_zero_of_primeRemainder_le` · [grh/src/New/Reduction/Zeros/Criterion.lean:37–42](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L37-L42)
*provenance: ai*

```lean
theorem New.LFunction_ne_zero_of_primeRemainder_le {q₀ : ℕ} [NeZero q₀] (hq₀ : 8 ∣ q₀) {d₀ : ℕ}
    (hd₀_mod : d₀ % 8 = 7) (hd₀_cop : d₀.Coprime q₀) {β : ℝ} (hβ : 1 / 2 < β)
    (h_bound : ∀ d : Primes, (d : ℕ) ≡ d₀ [MOD q₀] →
      ∀ᶠ x : ℝ in atTop, primeRemainder d q₀ x ≤ x ^ (β - 1))
    (ψ : DirichletCharacter ℂ q₀) {ρ : ℂ} (hρ_ne : ρ ≠ 1) (hρ_re : β < ρ.re) :
    ψ.LFunction ρ ≠ 0
```

**Question.** Fix ψ and ρ and take H=|Im ρ|. In what order may one choose d and then use its threshold X(d)? Why do the hypotheses 8∣q, d₀≡7 mod 8 and gcd(d₀,q)=1 suffice for this choice? Identify exactly where ρ≠1 is used.
*provenance: ai*

| Verdict · owner | time_minutes · owner |
|---|---|
|  |  |

<!-- /step -->

## Scope of a verdict

A positive verdict concerns the stated step and its correspondence to the cited G declaration. Input proofs and other nodes have separate records. After M1 passes, the owner enters each verdict and actual reading time in the [verdict form](VERDICTS.md).
*provenance: ai*
