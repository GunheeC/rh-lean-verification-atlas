# 2026-W50 · Lean declaration types

Lean printed these statements from the pinned solution environment. The weekly machine record also contains the fully explicit types and their SHA-256 digests.

## Packet statements

### `New.zero_density_quadTwist`

```lean
New.zero_density_quadTwist : ∀ {N : ℕ} [inst : NeZero N] {δ : ℝ},
  0 < δ →
    ∀ (H : ℝ) {a : ZMod N},
      (∀ (d : ℕ), Nat.Prime d → ↑d = a → d % 8 = 7 ∧ N.Coprime d) →
        (fun X => ↑{d ∈ Finset.Ioc 0 X | New.IsBadPrime a (1 / 2 + 9 * δ) H d}.card) =O[Filter.atTop] fun X =>
          ↑X ^ (1 - δ / 2)
```

### `New.exists_entireL_quadTwist_ne_zero`

```lean
New.exists_entireL_quadTwist_ne_zero : ∀ {N : ℕ} [inst : NeZero N] {β : ℝ} (H : ℝ) {a : ZMod N},
  1 / 2 < β →
    IsUnit a →
      (∀ (d : Nat.Primes), ↑↑d = a → ↑d % 8 = 7 ∧ N.Coprime ↑d) →
        ∃ d,
          ↑↑d = a ∧
            ∀ (ξ : DirichletCharacter ℂ N) (s : ℂ), β ≤ s.re → |s.im| ≤ H → New.entireL (New.quadTwist ξ ↑d) s ≠ 0
```

### `New.mem_integrableExpSet_of_summable_taylor`

```lean
New.mem_integrableExpSet_of_summable_taylor : ∀ {μ : MeasureTheory.Measure ℝ} {X : ℝ → ℝ},
  Measurable X →
    (∀ (y : ℝ), X y ≤ 0) →
      ∀ {z σ : ℝ},
        z ∈ interior (ProbabilityTheory.integrableExpSet X μ) →
          ∀ {g : ℂ → ℂ},
            g =ᶠ[nhds ↑z] ProbabilityTheory.complexMGF X μ →
              σ ≤ z →
                (Summable fun k => (↑k.factorial)⁻¹ • (↑σ - ↑z) ^ k • iteratedDeriv k g ↑z) →
                  σ ∈ ProbabilityTheory.integrableExpSet X μ
```

### `New.exists_Ioi_subset_integrableExpSet_of_analyticAt`

```lean
New.exists_Ioi_subset_integrableExpSet_of_analyticAt : ∀ {μ : MeasureTheory.Measure ℝ} {X : ℝ → ℝ},
  Measurable X →
    (∀ (y : ℝ), X y ≤ 0) →
      ∀ {a : ℝ},
        Set.Ioi a ⊆ interior (ProbabilityTheory.integrableExpSet X μ) →
          ∀ {g : ℂ → ℂ},
            AnalyticAt ℂ g ↑a →
              (∀ᶠ (x : ℝ) in nhdsWithin a (Set.Ioi a), g =ᶠ[nhds ↑x] ProbabilityTheory.complexMGF X μ) →
                ∃ b < a, Set.Ioi b ⊆ ProbabilityTheory.integrableExpSet X μ
```

### `New.IsPolar.landau`

```lean
New.IsPolar.landau : ∀ {E : ℝ → ℝ} {r : ℂ → ℂ},
  New.IsPolar E r →
    ∀ {β : ℝ},
      0 < β →
        (∀ (x : ℝ), β < x → 0 ≤ (r ↑x).re) →
          (∀ᶠ (v : ℝ) in Filter.atTop, E v ≤ Real.exp ((β - 1) * v)) → ∀ {ρ : ℂ}, β < ρ.re → r ρ = 0
```

### `New.entireL_ne_zero`

```lean
New.entireL_ne_zero : ∀ {N : ℕ} (χ : DirichletCharacter ℂ N) [inst : NeZero N] {s : ℂ}, 1 ≤ s.re → New.entireL χ s ≠ 0
```

### `New.analyticOrderNatAt_entireL_eq_zero_iff`

```lean
New.analyticOrderNatAt_entireL_eq_zero_iff : ∀ {N : ℕ} (χ : DirichletCharacter ℂ N) [inst : NeZero N] (s : ℂ),
  analyticOrderNatAt (New.entireL χ) s = 0 ↔ New.entireL χ s ≠ 0
```

### `New.LFunction_ne_zero_of_primeRemainder_le`

```lean
New.LFunction_ne_zero_of_primeRemainder_le : ∀ {q₀ : ℕ} [inst : NeZero q₀],
  8 ∣ q₀ →
    ∀ {d₀ : ℕ},
      d₀ % 8 = 7 →
        d₀.Coprime q₀ →
          ∀ {β : ℝ},
            1 / 2 < β →
              (∀ (d : Nat.Primes),
                  ↑d ≡ d₀ [MOD q₀] → ∀ᶠ (x : ℝ) in Filter.atTop, New.primeRemainder (↑d) q₀ x ≤ x ^ (β - 1)) →
                ∀ (ψ : DirichletCharacter ℂ q₀) {ρ : ℂ}, ρ ≠ 1 → β < ρ.re → DirichletCharacter.LFunction ψ ρ ≠ 0
```

## Other inspected declarations

### `IsUnit`

```lean
IsUnit : {M : Type u_1} → [Monoid M] → M → Prop
```

### `AnalyticAt`

```lean
AnalyticAt : (𝕜 : Type u_1) →
  {E : Type u_2} →
    {F : Type u_3} →
      [inst : NontriviallyNormedField 𝕜] →
        [inst_1 : NormedAddCommGroup E] →
          [NormedSpace 𝕜 E] → [inst_3 : NormedAddCommGroup F] → [NormedSpace 𝕜 F] → (E → F) → E → Prop
```

### `analyticOrderNatAt`

```lean
analyticOrderNatAt : {𝕜 : Type u_1} →
  {E : Type u_2} →
    [inst : NontriviallyNormedField 𝕜] → [inst_1 : NormedAddCommGroup E] → [NormedSpace 𝕜 E] → (𝕜 → E) → 𝕜 → ℕ
```

### `iteratedDeriv`

```lean
iteratedDeriv : {𝕜 : Type u_1} →
  [inst : NontriviallyNormedField 𝕜] →
    {F : Type u_2} → [inst_1 : NormedAddCommGroup F] → [NormedSpace 𝕜 F] → ℕ → (𝕜 → F) → 𝕜 → F
```

### `Real.exp`

```lean
Real.exp : ℝ → ℝ
```

### `Complex`

```lean
Complex : Type
```

### `Complex.im`

```lean
Complex.im : ℂ → ℝ
```

### `Complex.re`

```lean
Complex.re : ℂ → ℝ
```

### `Real`

```lean
Real : Type
```

### `Nat.Prime`

```lean
Nat.Prime : ℕ → Prop
```

### `Nat.Primes`

```lean
Nat.Primes : Type
```

### `ZMod`

```lean
ZMod : ℕ → Type
```

### `Measurable`

```lean
Measurable : {α : Type u_1} → {β : Type u_2} → [MeasurableSpace α] → [MeasurableSpace β] → (α → β) → Prop
```

### `MeasureTheory.Measure`

```lean
MeasureTheory.Measure : (α : Type u_5) → [MeasurableSpace α] → Type u_5
```

### `DirichletCharacter`

```lean
DirichletCharacter : (R : Type u_1) → [CommMonoidWithZero R] → ℕ → Type (max 0 u_1)
```

### `DirichletCharacter.LFunction`

```lean
DirichletCharacter.LFunction : {N : ℕ} → [NeZero N] → DirichletCharacter ℂ N → ℂ → ℂ
```

### `Filter.atTop`

```lean
Filter.atTop : {α : Type u_2} → [Preorder α] → Filter α
```

### `Finset.Ioc`

```lean
Finset.Ioc : {α : Type u_1} → [inst : Preorder α] → [LocallyFiniteOrder α] → α → α → Finset α
```

### `Set.Ioi`

```lean
Set.Ioi : {α : Type u_1} → [Preorder α] → α → Set α
```

### `ProbabilityTheory.complexMGF`

```lean
ProbabilityTheory.complexMGF : {Ω : Type u_1} → {m : MeasurableSpace Ω} → (Ω → ℝ) → MeasureTheory.Measure Ω → ℂ → ℂ
```

### `ProbabilityTheory.integrableExpSet`

```lean
ProbabilityTheory.integrableExpSet : {Ω : Type u_1} → {m : MeasurableSpace Ω} → (Ω → ℝ) → MeasureTheory.Measure Ω → Set ℝ
```

### `Summable`

```lean
Summable : {α : Type u_1} →
  {β : Type u_2} →
    [AddCommMonoid α] →
      [TopologicalSpace α] → (β → α) → optParam (SummationFilter β) (SummationFilter.unconditional β) → Prop
```

### `interior`

```lean
interior : {X : Type u} → [TopologicalSpace X] → Set X → Set X
```
