# 2026-W49 · Lean declaration types

Lean printed these statements from the pinned solution environment. The weekly machine record also contains the fully explicit types and their SHA-256 digests.

## Packet statements

### `riemannHypothesis`

```lean
riemannHypothesis : RiemannHypothesis
```

### `riemannZeta_eq_zero_re`

```lean
riemannZeta_eq_zero_re : RiemannZetaZerosOnLine
```

### `LFunction_ne_zero_of_half_lt_re`

```lean
LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf
```

### `LFunction_eq_zero_re`

```lean
LFunction_eq_zero_re : DirichletLZerosOnLine
```

### `LFunction_eq_zero_re_of_isPrimitive`

```lean
LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine
```

### `New.zeros_on_line`

```lean
New.zeros_on_line : DirichletLNonvanishingRightOfHalf → DirichletLZerosOnLine
```

### `New.zeta_zeros_on_line`

```lean
New.zeta_zeros_on_line : DirichletLNonvanishingRightOfHalf → RiemannZetaZerosOnLine
```

## Other inspected declarations

### `RiemannZetaZerosOnLine`

```lean
RiemannZetaZerosOnLine : Prop
```

### `DirichletLNonvanishingRightOfHalf`

```lean
DirichletLNonvanishingRightOfHalf : Prop
```

### `DirichletLZerosOnLine`

```lean
DirichletLZerosOnLine : Prop
```

### `PrimitiveDirichletLZerosOnLine`

```lean
PrimitiveDirichletLZerosOnLine : Prop
```

### `New.grh`

```lean
New.grh : DirichletLNonvanishingRightOfHalf
```

### `New.exists_isPrimitive_changeLevel_eq`

```lean
New.exists_isPrimitive_changeLevel_eq : ∀ {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N),
  ∃ M, ∃ (hM : M ∣ N), ∃ ψ, NeZero M ∧ ψ.IsPrimitive ∧ (DirichletCharacter.changeLevel hM) ψ = χ
```

### `New.prod_euler_factor_ne_zero`

```lean
New.prod_euler_factor_ne_zero : ∀ {N : ℕ} (χ : DirichletCharacter ℂ N) {M : ℕ} {s : ℂ}, s.re ≠ 0 → ∏ p ∈ M.primeFactors, (1 - χ ↑p * ↑p ^ (-s)) ≠ 0
```

### `New.gammaFactor_changeLevel`

```lean
New.gammaFactor_changeLevel : ∀ {M L : ℕ} (hM : M ∣ L) (ψ : DirichletCharacter ℂ M) (s : ℂ),
  ((DirichletCharacter.changeLevel hM) ψ).gammaFactor s = ψ.gammaFactor s
```

### `New.gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero`

```lean
New.gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero : ∀ {N : ℕ} [inst : NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
  s.re ≠ 0 →
    s ≠ 1 → DirichletCharacter.LFunction χ s = 0 → χ.gammaFactor s = 0 ∨ DirichletCharacter.LFunction χ⁻¹ (1 - s) = 0
```

### `RiemannHypothesis`

```lean
RiemannHypothesis : Prop
```

### `riemannZeta`

```lean
riemannZeta : ℂ → ℂ
```

### `completedRiemannZeta`

```lean
completedRiemannZeta : ℂ → ℂ
```

### `differentiableAt_riemannZeta`

```lean
differentiableAt_riemannZeta : ∀ {s : ℂ}, s ≠ 1 → DifferentiableAt ℂ riemannZeta s
```

### `analyticOn_riemannZeta`

```lean
analyticOn_riemannZeta : AnalyticOnNhd ℂ riemannZeta {1}ᶜ
```

### `zeta_eq_tsum_one_div_nat_add_one_cpow`

```lean
zeta_eq_tsum_one_div_nat_add_one_cpow : ∀ {s : ℂ}, 1 < s.re → riemannZeta s = ∑' (n : ℕ), 1 / (↑n + 1) ^ s
```

### `riemannZeta_residue_one`

```lean
riemannZeta_residue_one : Filter.Tendsto (fun s => (s - 1) * riemannZeta s) (nhdsWithin 1 {1}ᶜ) (nhds 1)
```

### `riemannZeta_zero`

```lean
riemannZeta_zero : riemannZeta 0 = -1 / 2
```

### `riemannZeta_neg_two_mul_nat_add_one`

```lean
riemannZeta_neg_two_mul_nat_add_one : ∀ (n : ℕ), riemannZeta (-2 * (↑n + 1)) = 0
```

### `riemannZeta_def_of_ne_zero`

```lean
riemannZeta_def_of_ne_zero : ∀ {s : ℂ}, s ≠ 0 → riemannZeta s = completedRiemannZeta s / s.Gammaℝ
```

### `completedRiemannZeta_one_sub`

```lean
completedRiemannZeta_one_sub : ∀ (s : ℂ), completedRiemannZeta (1 - s) = completedRiemannZeta s
```

### `riemannZeta_one`

```lean
riemannZeta_one : riemannZeta 1 = (↑Real.eulerMascheroniConstant - Complex.log (4 * ↑Real.pi)) / 2
```

### `riemannZeta_one_ne_zero`

```lean
riemannZeta_one_ne_zero : riemannZeta 1 ≠ 0
```

### `ZMod.LFunction`

```lean
ZMod.LFunction : {N : ℕ} → [NeZero N] → (ZMod N → ℂ) → ℂ → ℂ
```

### `DirichletCharacter.LFunction`

```lean
DirichletCharacter.LFunction : {N : ℕ} → [NeZero N] → DirichletCharacter ℂ N → ℂ → ℂ
```

### `DirichletCharacter.LFunction_modOne_eq`

```lean
DirichletCharacter.LFunction_modOne_eq : ∀ {χ : DirichletCharacter ℂ 1}, DirichletCharacter.LFunction χ = riemannZeta
```

### `DirichletCharacter.LFunction_eq_LSeries`

```lean
DirichletCharacter.LFunction_eq_LSeries : ∀ {N : ℕ} [inst : NeZero N] (χ : DirichletCharacter ℂ N) {s : ℂ},
  1 < s.re → DirichletCharacter.LFunction χ s = LSeries (fun x => χ ↑x) s
```

### `DirichletCharacter.differentiableAt_LFunction`

```lean
DirichletCharacter.differentiableAt_LFunction : ∀ {N : ℕ} [inst : NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
  s ≠ 1 ∨ χ ≠ 1 → DifferentiableAt ℂ (DirichletCharacter.LFunction χ) s
```

### `DirichletCharacter.LFunctionTrivChar_eq_mul_riemannZeta`

```lean
DirichletCharacter.LFunctionTrivChar_eq_mul_riemannZeta : ∀ {N : ℕ} [inst : NeZero N] {s : ℂ},
  s ≠ 1 → DirichletCharacter.LFunctionTrivChar N s = (∏ p ∈ N.primeFactors, (1 - ↑p ^ (-s))) * riemannZeta s
```

### `DirichletCharacter.LFunctionTrivChar_residue_one`

```lean
DirichletCharacter.LFunctionTrivChar_residue_one : ∀ {N : ℕ} [inst : NeZero N],
  Filter.Tendsto (fun s => (s - 1) * DirichletCharacter.LFunctionTrivChar N s) (nhdsWithin 1 {1}ᶜ)
    (nhds (∏ p ∈ N.primeFactors, (1 - (↑p)⁻¹)))
```

### `DirichletCharacter.LFunction_changeLevel`

```lean
DirichletCharacter.LFunction_changeLevel : ∀ {M N : ℕ} [inst : NeZero M] [inst_1 : NeZero N] (hMN : M ∣ N) (χ : DirichletCharacter ℂ M) {s : ℂ},
  χ ≠ 1 ∨ s ≠ 1 →
    DirichletCharacter.LFunction ((DirichletCharacter.changeLevel hMN) χ) s =
      DirichletCharacter.LFunction χ s * ∏ p ∈ N.primeFactors, (1 - χ ↑p * ↑p ^ (-s))
```

### `DirichletCharacter.gammaFactor`

```lean
DirichletCharacter.gammaFactor : {N : ℕ} → DirichletCharacter ℂ N → ℂ → ℂ
```

### `DirichletCharacter.completedLFunction`

```lean
DirichletCharacter.completedLFunction : {N : ℕ} → [NeZero N] → DirichletCharacter ℂ N → ℂ → ℂ
```

### `DirichletCharacter.LFunction_eq_completed_div_gammaFactor`

```lean
DirichletCharacter.LFunction_eq_completed_div_gammaFactor : ∀ {N : ℕ} [inst : NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
  s ≠ 0 ∨ N ≠ 1 → DirichletCharacter.LFunction χ s = DirichletCharacter.completedLFunction χ s / χ.gammaFactor s
```

### `DirichletCharacter.IsPrimitive.completedLFunction_one_sub`

```lean
DirichletCharacter.IsPrimitive.completedLFunction_one_sub : ∀ {N : ℕ} [inst : NeZero N] {χ : DirichletCharacter ℂ N},
  χ.IsPrimitive →
    ∀ (s : ℂ),
      DirichletCharacter.completedLFunction χ (1 - s) =
        ↑N ^ (s - 1 / 2) * χ.rootNumber * DirichletCharacter.completedLFunction χ⁻¹ s
```

### `DirichletCharacter.conductorSet`

```lean
DirichletCharacter.conductorSet : {R : Type u_1} → [inst : CommMonoidWithZero R] → {n : ℕ} → DirichletCharacter R n → Set ℕ
```

### `DirichletCharacter.conductor`

```lean
DirichletCharacter.conductor : {R : Type u_1} → [inst : CommMonoidWithZero R] → {n : ℕ} → DirichletCharacter R n → ℕ
```

### `DirichletCharacter.IsPrimitive`

```lean
DirichletCharacter.IsPrimitive : {R : Type u_1} → [inst : CommMonoidWithZero R] → {n : ℕ} → DirichletCharacter R n → Prop
```

### `Complex.Gammaℝ`

```lean
Complex.Gammaℝ : ℂ → ℂ
```

### `Complex.Gammaℝ_eq_zero_iff`

```lean
Complex.Gammaℝ_eq_zero_iff : ∀ {s : ℂ}, s.Gammaℝ = 0 ↔ ∃ n, s = -(2 * ↑n)
```

### `Complex.Gammaℝ_ne_zero_of_re_pos`

```lean
Complex.Gammaℝ_ne_zero_of_re_pos : ∀ {s : ℂ}, 0 < s.re → s.Gammaℝ ≠ 0
```

### `AnalyticOnNhd.eqOn_of_preconnected_of_eventuallyEq`

```lean
AnalyticOnNhd.eqOn_of_preconnected_of_eventuallyEq : ∀ {𝕜 : Type u_1} [inst : NontriviallyNormedField 𝕜] {E : Type u_2} [inst_1 : NormedAddCommGroup E]
  [inst_2 : NormedSpace 𝕜 E] {F : Type u_3} [inst_3 : NormedAddCommGroup F] [inst_4 : NormedSpace 𝕜 F] {f g : E → F}
  {U : Set E},
  AnalyticOnNhd 𝕜 f U → AnalyticOnNhd 𝕜 g U → IsPreconnected U → ∀ {z₀ : E}, z₀ ∈ U → f =ᶠ[nhds z₀] g → Set.EqOn f g U
```

### `isConnected_compl_singleton_of_one_lt_rank`

```lean
isConnected_compl_singleton_of_one_lt_rank : ∀ {E : Type u_1} [inst : AddCommGroup E] [inst_1 : _root_.Module ℝ E] [inst_2 : TopologicalSpace E] [ContinuousAdd E]
  [ContinuousSMul ℝ E], 1 < Module.rank ℝ E → ∀ (x : E), IsConnected {x}ᶜ
```

### `DirichletCharacter.differentiable_LFunction`

```lean
DirichletCharacter.differentiable_LFunction : ∀ {N : ℕ} [inst : NeZero N] {χ : DirichletCharacter ℂ N}, χ ≠ 1 → Differentiable ℂ (DirichletCharacter.LFunction χ)
```

### `DirichletCharacter.LFunction_ne_zero_of_one_le_re`

```lean
DirichletCharacter.LFunction_ne_zero_of_one_le_re : ∀ {N : ℕ} (χ : DirichletCharacter ℂ N) [inst : NeZero N] ⦃s : ℂ⦄,
  χ ≠ 1 ∨ s ≠ 1 → 1 ≤ s.re → DirichletCharacter.LFunction χ s ≠ 0
```

### `HurwitzZeta.hurwitzZetaEven`

```lean
HurwitzZeta.hurwitzZetaEven : UnitAddCircle → ℂ → ℂ
```

### `Complex.Gamma`

```lean
Complex.Gamma : ℂ → ℂ
```

### `DirichletCharacter.changeLevel`

```lean
DirichletCharacter.changeLevel : {R : Type u_1} → [inst : CommMonoidWithZero R] → {n m : ℕ} → n ∣ m → DirichletCharacter R n →* DirichletCharacter R m
```

### `Complex.sub_re`

```lean
Complex.sub_re : ∀ (z w : ℂ), (z - w).re = z.re - w.re
```

### `Complex.one_re`

```lean
Complex.one_re : Complex.re 1 = 1
```

### `le_rfl`

```lean
le_rfl : ∀ {α : Type u_1} [inst : Preorder α] {a : α}, a ≤ a
```

### `Or.resolve_left`

```lean
Or.resolve_left : ∀ {a b : Prop}, a ∨ b → ¬a → b
```

### `zero_div`

```lean
zero_div : ∀ {G₀ : Type u_2} [inst : GroupWithZero G₀] (a : G₀), 0 / a = 0
```

### `propext`

```lean
propext : ∀ {a b : Prop}, (a ↔ b) → a = b
```

### `Classical.choice`

```lean
Classical.choice : {α : Sort u} → Nonempty α → α
```

### `Quot.sound`

```lean
Quot.sound : ∀ {α : Sort u} {r : α → α → Prop} {a b : α}, r a b → Quot.mk r a = Quot.mk r b
```

### `ite_true`

```lean
ite_true : ∀ {α : Sort u_1} {x : Decidable True} (a b : α), (if True then a else b) = a
```

### `congrFun`

```lean
congrFun : ∀ {α : Sort u} {β : α → Sort v} {f g : (x : α) → β x}, f = g → ∀ (a : α), f a = g a
```
