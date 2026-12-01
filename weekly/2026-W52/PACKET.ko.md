# 2026-W52 · 실수 절단점·문자의 유도·반사

상태는 초안이다. 판정 전 M1을 통과해야 한다. 편집상 주간 읽기 분량은 3–4시간이다. 아래 Lean 발췌는 고정된 G 원문의 선언부이며 M1의 타입 출력은 [기계 기록](M1_TYPES.md)에 둔다.
*provenance: ai*

RH.1.4는 충분히 큰 모든 실수 절단점에서 한쪽 상계를 얻는다. RH.1.5는 이를 판정법에 넣고 반사를 써서 비소멸 반평면에서 공개 정리로 넘어간다. 각 노드에 현재 초안의 상태를 표시했다. [대상 G 지도](../../targets/G/MAP.md)
*provenance: ai*

고정 원문 G `72fead102f663d5c7a407964a13dc0cf9d977207` · 아틀라스 노드 판 `7725d493d7046052b2f4e2ee22c6cc022a260b42`.
*provenance: ai*

## 이번 주의 전제와 배경

허용 자료에 대한 조건부 주부등식, 두 번째 절단점에서의 W51 점별 추정, W50 판정법을 사용한다. 정수에서 실수로 옮길 때 y≥2에서 내림 오차는 26/y 이하이며, −1≤t≤0에서 내림값의 t제곱은 2yᵗ 이하이다. 이 두 내림 보조정리는 프로젝트 입력이다. [주부등식](../../skeleton/nodes/RH.2.json) · [내림 경계](../../skeleton/nodes/RH.1.4.5.json) · [판정법](../../skeleton/nodes/RH.1.1.json)
*provenance: ai*

<!-- step G-015-S1 -->

## G-015-S1 · 큰 정수마다 허용 자료의 존재

노드 [RH.1.4.2](../../skeleton/nodes/RH.1.4.2.json) · appeal-to-input · drafted
*provenance: ai*

**진술.** q₀는 18480의 양의 배수이며, 소수 d에 대해 q₀∣2(d+1), q₀∤d+1이라고 하자. 0<δ<1/100을 고정하면 어떤 자연수 X가 존재하여 모든 자연수 x≥X에 대해, 첫 절단점이 x이고 m≥√x, log b≤2x^δ, log x₁≥x^(δ/12)를 동시에 만족하는 허용 자료 D가 존재한다. D는 x에 따라 달라질 수 있다.
*provenance: ai*

**증명 개요.** n을 먼저 고른 뒤 W→∞를 써서 법 M=q₀d와 지수 n+7의 모든 소수 구간이 한꺼번에 성립하는 문턱을 얻는다. 같은 x에서 허용 튜플의 존재와 임의 튜플을 담는 정리를 합친다. 탑 지수와 정수 절단점을 대입하면 b,m,r의 최소성이 보존된다. 마지막으로 z=x^(δ/12)≥2이면 z²−1≥z, x^δ+1≤2x^δ여서 필요한 약한 척도 범위가 따른다.
*provenance: ai*

`New.eventually_exists_data_scales` · [grh/src/New/Reduction/OneSidedBound.lean:74–76](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L74-L76)
*provenance: ai*

```lean
lemma eventually_exists_data_scales (P : Parameters) {ε : ℝ} (hε : 0 < ε) (hε_lt : ε < 1 / 100) :
    ∀ᶠ x : ℕ in atTop, ∃ D : Data P, D.x = x ∧ D.logB ≤ 2 * (x : ℝ) ^ ε ∧
      (x : ℝ) ^ (1 / 2 : ℝ) ≤ D.m ∧ (x : ℝ) ^ (ε / 12) ≤ D.logX₁
```

**확인 질문.** 고정된 P와 0 < δ < 1/100에서 시작하여 양화사의 순서를 써 보라. 문턱값을 정한 뒤 x를 바꾸면 D도 달라질 수 있는가? W=x^(δ/6)에서 출발해 같은 D에 대한 log x₁의 하계와 log b의 상계를 각각 유도하라.
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-015-S2 -->

## G-015-S2 · 정수 절단점에서의 세 오차항

노드 [RH.1.4.4](../../skeleton/nodes/RH.1.4.4.json) · inequality · drafted
*provenance: ai*

**진술.** q₀는 18480의 양의 배수이고 소수 d는 q₀∣2(d+1), q₀∤d+1을 만족한다고 하자. 0<δ<1/100, t=−1/2+6δ일 때 충분히 큰 모든 자연수 x에 대해 R_q₀(x)≤(64φ(q₀)+3)x^t이다. R_q₀는 d와 법 q₀에 대한 가중 소수 나머지이다.
*provenance: ai*

**증명 개요.** 허용 자료가 존재하는 문턱과 두 번째 절단점에 대한 두 나머지 추정의 문턱을 동시에 넘는 x≥1을 고른다. 그 x의 D에 대해 L=log b ≤ 2x^δ, m≥√x, log x₁≥x^(δ/12)이므로 두 절댓값은 모두 x⁻² 이하이다. RH.1.4.1의 첫째 항은 φ(q₀)(2x^δ)⁶/√x=64φ(q₀)x^t 이하이다. 나머지 두 항은 x⁻²+2x^(δ−2) 이하이고 −2≤t, δ−2≤t이므로 3x^t 이하이다. 세 상계를 더한다.
*provenance: ai*

`New.eventually_primeRemainder_natCast_le` · [grh/src/New/Reduction/OneSidedBound.lean:125–128](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L125-L128)
*provenance: ai*

```lean
lemma eventually_primeRemainder_natCast_le (P : Parameters) {ε : ℝ} (hε : 0 < ε)
    (hε_lt : ε < 1 / 100) :
    ∀ᶠ x : ℕ in atTop,
      primeRemainder P.d P.q₀ x ≤ (64 * P.q₀.totient + 3) * (x : ℝ) ^ (-1 / 2 + 6 * ε)
```

**확인 질문.** L=log b, t=−1/2+6δ라 두고 φ(q₀)L⁶/m, |R_q₀(x₁)|, L|R₁(x₁)|를 각각 평가하라. 둘째 절단점 추정이 x에서 고른 D의 log x₁에도 적용되어야 한다는 사실은 어느 단계에서 쓰이는가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-015-S3 -->

## G-015-S3 · 실수 절단점에서의 한쪽 추정

노드 [RH.1.4](../../skeleton/nodes/RH.1.4.json) · inequality · drafted
*provenance: ai*

**진술.** 양의 18480 배수 q₀, d≡q₀/2−1 mod q₀인 소수 d, 실수 ε>0을 고정한다. 이들에 의존하는 문턱 Y가 존재하여 모든 실수 y≥Y에서 R_q₀(y)≤y^(−1/2+ε)이다. R_q(y)는 1≤n≤y이고 n≡1 mod q인 정수에 대해 Λ(n)(1−(n/d))(1/n−1/y)를 합한 뒤 log(y)/φ(q)와 정규화 상수 c_q를 뺀 값이다. Λ는 폰 망골트 함수, (n/d)는 이차 지표, φ는 오일러 피 함수다. 여기서 쓰는 홀수 d는 q와 서로소이며, 이때 c_q는 이 나머지가 0으로 수렴하게 하는 유일한 상수이다(RH.1.2, RH.1.3).
*provenance: ai*

**증명 개요.** q₀가 짝수이고 d+1이 q₀/2와 합동이므로 q₀는 2(d+1)을 나누고 d+1을 나누지 않는다. δ=min(1/200,ε/7), t=−1/2+6δ, C=64φ(q₀)+3이라 두면 0<δ<1/100이고 −1≤t≤0이다. 충분히 큰 정수 x에서 자료 구성, 주부등식 및 둘째 절단점의 두 추정으로 R_q₀(x)≤Cx^t를 얻는다. 이제 충분히 큰 실수 y≥2에서 n=⌊y⌋도 정수 문턱을 넘는다. RH.1.4.5를 적용하면 R_q₀(y)≤Cn^t+26/y≤(2C+26)y^t이다. 문턱을 올려 y^δ≥2C+26이 되게 하고 t+δ≤−1/2+ε를 사용한다.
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

**확인 질문.** n=⌊y⌋, t=−1/2+6δ에서 음의 지수인데도 n^t ≤ 2y^t인 이유와 26/y를 흡수하는 이유를 설명하라. δ=min(1/200,ε/7)은 상수 2C+26을 흡수할 만큼 지수를 어떻게 남기는가? 마지막 부등식의 방향까지 써 보라.
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-015-S4 -->

## G-015-S4 · 원래 법으로 되돌려 얻는 반평면 비소멸

노드 [RH.1.5.1](../../skeleton/nodes/RH.1.5.1.json) · case-split · drafted
*provenance: ai*

**진술.** 모든 양의 정수 q, 법 q의 복소 디리클레 지표 χ 및 Re(ρ)>1/2인 복소수 ρ에 대해, χ가 비주지표이거나 ρ≠1이면 L(ρ,χ)≠0이다.
*provenance: ai*

**증명 개요.** ρ=1이면 가정상 지표가 비주지표이며, DirichletCharacter.LFunction_ne_zero_of_one_le_re를 적용한다(Mathlib/NumberTheory/LSeries/Nonvanishing.lean:397). ρ≠1이면 1/2<β<Re(ρ)를 택하고 q₀=18480q, d₀=9240q−1로 둔다. d₀≡7 mod 8이고 q₀=2(d₀+1)이므로 d₀는 q₀와 서로소다. d≡d₀ mod q₀인 각 소수에 ε=β−1/2로 RH.1.4를 쓰면 지수 β−1을 얻는다. 문턱은 d에 의존할 수 있다. RH.1.1은 레벨을 q₀로 올린 지표의 ρ에서의 L값이 0이 아님을 준다. 레벨 변경 공식에 따르면 이 값은 원래 L값에 p∣q₀에 대한 유한 오일러 인자들을 곱한 값이다. 곱이 0이 아니므로 원래 L값도 0이 아니다(DirichletCharacter.LFunction_changeLevel, Mathlib/NumberTheory/LSeries/DirichletContinuation.lean:149–152).
*provenance: ai*

`New.grh` · [grh/src/New/Reduction/OneSidedBound.lean:239](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L239)
*provenance: ai*

```lean
theorem grh : DirichletLNonvanishingRightOfHalf
```

**확인 질문.** ρ≠1일 때 1/2<β<Re(ρ)를 택하라. 한쪽 추정에 ε=β−1/2를 넣으면 왜 기준 정리가 요구하는 지수가 되는가? 마지막 레벨 변경에서 곱이 0이 아니라는 사실만으로 어떤 방향의 결론을 얻는가? ρ=1인 경우도 따로 설명하라.
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-015-S5 -->

## G-015-S5 · 임의 디리클레 지표의 영점 반사

노드 [RH.1.5.2](../../skeleton/nodes/RH.1.5.2.json) · case-split · drafted
*provenance: ai*

**진술.** 양의 법 N의 모든 복소 디리클레 지표 χ에 대해, Re(z)>1/2 및 (χ가 비주지표 또는 z≠1)이면 L(z,χ)≠0이라는 가정 H를 두자. 그러면 모든 N, χ 및 그 L함수의 영점 s에서 0<Re(s)<1이면 Re(s)=1/2이다. χ는 비원시 지표여도 된다.
*provenance: ai*

**증명 개요.** 띠의 영점 s에서 홀짝성에 따른 감마 인자 Γℝ(s) 또는 Γℝ(s+1)의 인자는 실수부가 양수여서 감마 인자는 0이 아니다. χ를 유도하는 원시 지표 ψ를 택한다. s에서 유한 오일러 인자가 0이면 ψ(p)=p^s여야 한다. 오른쪽 절댓값은 p^Re(s)≠1이고 0이 아닌 지표값의 절댓값은 1이므로 불가능하다. 따라서 L(s,ψ)=0이다. 유도는 −1에서의 값과 감마 인자를 보존하여 완비 원시 L함수도 s에서 0이다. RH.1.5.2.1의 원시 함수방정식으로 역지표에 대한 1−s의 완비 L값이 0이다. 감마 인자를 처리하고 유한 오일러 인자들을 다시 붙이면 L(1−s,χ⁻¹)=0이다. s와 1−s 모두 열린 띠에 있어 1이 아니다. χ의 s 및 χ⁻¹의 1−s에 H를 적용하면 Re(s)≤1/2와 1−Re(s)≤1/2를 얻는다.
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

**확인 질문.** 비원시 지표 χ의 열린 띠 안 영점 s에서 시작하라. 원시 지표로 내려갈 때 어느 오일러 곱이 0이 아니어야 하며, 감마 인자가 0이라는 선택지는 왜 배제되는가? 가정 H를 쓰는 두 (지표, 점) 쌍을 써 보라.
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-015-S6 -->

## G-015-S6 · 제타의 비자명 영점 반사

노드 [RH.1.5.3](../../skeleton/nodes/RH.1.5.3.json) · case-split · drafted
*provenance: ai*

**진술.** 양의 법의 모든 디리클레 지표에 대해 주지표의 s=1을 제외한 오른쪽 반평면 비소멸 H를 가정한다. 복소수 s가 ζ(s)=0, s≠1, 그리고 모든 자연수 n≥0에 대해 s≠−2(n+1)을 만족하면 Re(s)=1/2이다. 시작할 때 s의 실수부를 열린 띠로 제한하지 않는다.
*provenance: ai*

**증명 개요.** ζ(0)=−1/2이므로 영점 s는 0이 아니다. 0과 제외된 음의 짝수들은 Mathlib의 Γℝ(s)=π^(−s/2)Γ(s/2)가 0으로 정의되는 점을 모두 차지하므로 Γℝ(s)≠0이다. s≠0에서 ζ(s)는 완비 제타값 Λ(s)를 Γℝ(s)로 나눈 값이므로 Λ(s)=0이다. RH.1.5.3.1의 함수방정식으로 Λ(1−s)=0이 된다. 1−s≠0이므로 같은 몫 공식으로 ζ(1−s)=0이다. 이 계산에는 감마 극에서의 Lean 나눗셈 정의도 적용된다. 법 1의 지표에 H를 적용한다. s≠1과 s≠0은 각각 s와 1−s에서의 극을 배제한다. 따라서 Re(s)≤1/2, 1−Re(s)≤1/2이고 Re(s)=1/2이다.
*provenance: ai*

`New.zeta_zeros_on_line` · [grh/src/New/Main.lean:47](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L47)
*provenance: ai*

```lean
lemma New.zeta_zeros_on_line : RiemannZetaZerosOnLine
```

**확인 질문.** 제타 진술에는 처음에 띠 조건이 없다. 음의 짝수 배제 외에 s=0은 어떻게 따로 배제하는가? 1−s에서 H를 적용할 때 s≠0과 s≠1 중 어느 조건이 극을 배제하는가? completedRiemannZeta를 거치는 반사를 따라가라.
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-015-S7 -->

## G-015-S7 · 반평면 비소멸에서 공개 정리 다섯 개로

노드 [RH.1.5](../../skeleton/nodes/RH.1.5.json) · assembly · drafted
*provenance: ai*

**진술.** 오른쪽 반평면의 공개 진술은 모든 양의 법 N과 모든 복소 지표 χ에 대해 Re(s)>1/2이고 (χ가 비주지표이거나 s≠1)이면 L(s,χ)≠0이라는 것이다. 열린 띠의 두 진술은 모든 지표 또는 원시 지표에 대해, 0<Re(s)<1이고 L(s,χ)=0이면 Re(s)=1/2이라고 말한다. 제타의 두 진술은 ζ(s)=0이고 1과 모든 −2(n+1)(n≥0)을 제외하면 Re(s)=1/2이라고 말한다.
*provenance: ai*

**증명 개요.** RH.1.5.1은 오른쪽 반평면의 비소멸을 준다. 이를 RH.1.5.2의 가정에 넣으면 모든 지표에 대해 열린 띠의 영점 결론이 나오며 원시 지표의 경우는 그 특수화이다. RH.1.5.3은 제타 함수방정식과 반평면 비소멸을 사용해 Mathlib의 RiemannHypothesis 조건에 맞는 제타 결론을 준다. 두 번째 제타 선언은 첫 번째와 같은 내용을 표현한다. 공개 순서는 riemannHypothesis, riemannZeta_eq_zero_re, LFunction_ne_zero_of_half_lt_re, LFunction_eq_zero_re, LFunction_eq_zero_re_of_isPrimitive이다.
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

**확인 질문.** 공개된 다섯 Lean 진술을 각각의 입력과 대응시켜라. 모든 지표에 대한 정리를 특수화한 것은 어느 것인가? 같은 제타 결론을 내놓는 두 선언과 주지표 예외를 유지하는 선언은 각각 무엇인가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

## 판정의 범위

각 긍정 판정은 해당 단계의 진술·논증과 지정된 G 선언 사이의 대응에 한정된다. 입력 정리의 증명과 다른 노드의 판정은 별도로 기록한다. 소유자는 M1 통과 후 [판정 양식](VERDICTS.md)에 판정과 실제 읽은 시간을 적는다.
*provenance: ai*
