# 2026-W50 · 한쪽 소수합 경계에서 비소멸까지

편집상 읽기 분량은 3–4시간이다. Lean 발췌는 고정된 G 원문의 선언부다. 판정을 입력하기 전에 [날짜가 적힌 주간 기계 검사 결과](MACHINE.md)와 [Lean이 출력한 타입](M1_TYPES.md)을 대조한다.
*provenance: ai*

다섯 공개 정리는 반평면 결과 RH.1을 거친다. 그 안에서 RH.1.1은 허용되는 각 소수 비틀기에 대한 궁극적 상계를 β 오른쪽에서의 비소멸로 바꾼다. 모든 문자를 동시에 처리하는 소수의 선택과 유수의 부호로 영점을 배제하는 과정을 읽는다. [대상 G 지도](../../targets/G/MAP.md)
*provenance: ai*

고정 원문 G `72fead102f663d5c7a407964a13dc0cf9d977207` · 아틀라스 노드 판 `7725d493d7046052b2f4e2ee22c6cc022a260b42`.
*provenance: ai*

## 이번 주의 전제와 배경

판정법의 궁극적 상계는 가정으로 둔다. 프로젝트 입력 RH.1.2는 유리형 변환을 주며 유수를 영점 차수 차의 가중합으로 나타낸다. 이 유도는 W51에서 읽는다. Lib의 영밀도 정리와 Landau 입력은 아래에서 각각 사용할 때 진술한다. [변환과 유수](../../skeleton/nodes/RH.1.2.json) [입력 목록](machine_inputs.json)에는 프로젝트의 직접 의존 선언과 통상적으로 사용하는 도구 체인 모듈을 명시했다. [M1 기록](machine.json)에서 선언마다 타입에 쓰인 상수와 증명에 쓰인 상수를 구별할 수 있다.
*provenance: ai*

<!-- step G-013-S1 -->

## G-013-S1 · 이차 꼬임에서 영점을 갖는 소수의 개수

노드 [RH.1.1.1.1](../../skeleton/nodes/RH.1.1.1.1.json) · inequality · drafted
*provenance: ai*

법 N≥1, δ>0, 높이 H와 잉여류를 고정하고 X를 변화시킨다. 그 류의 소수는 모두 법 8에서 7이고 N과 서로소여야 한다. 영점 영역의 Re s≥1/2+9δ, |Im s|≤H 양쪽 부등식에는 경계가 포함된다.
*provenance: ai*

**진술.** 양의 정수 N, 실수 δ>0, 높이 H와 법 N의 잉여류 a를 고정한다. a에 속하는 모든 소수 d는 d≡7 (mod 8)이고 gcd(N,d)=1이라고 가정한다. X까지의 이 소수 중 어떤 법 N의 지표 ξ와 어떤 s에서 Re s≥1/2+9δ, |Im s|≤H, L(s,ξ(·/d))=0인 것을 센다. (·/d)는 르장드르 기호이며 곱은 법 Nd의 지표이다. 한 소수는 한 번만 세며, 자연수 X→∞일 때 그 개수는 O(X^(1−δ/2))이다. 상수와 문턱은 고정한 자료에 의존할 수 있다.
*provenance: ai*

**증명 개요.** 도체 M인 원시 지표 ψ를 고정한다. d≡7 (mod 8), gcd(M,d)=1, Md≤T²인 소수를 보자. 지정된 영역에 꼬임의 영점이 있으면 세 직선 보간 추정으로 세타 꼬리 적분 J가 큰 T에서 T^(2δ)보다 커진다. J는 u>1/T에서 꼬인 세타 급수와 뫼비우스 가중 계수에 대응하는 세타 급수의 절댓값을 du/u로 적분한 합이다. 이차 상호법칙으로 꼬임 계수를 d의 야코비 기호로 바꾸고 평활화한 평균제곱 추정과 코시–슈바르츠를 적용하면 전체 꼬리는 O(T^(2+δ))이다. 양의 항을 각 나쁜 소수의 하계로 나누면 그 수는 O(T^(2−δ))이다.
*provenance: ai*

일반적인 법 N의 지표 ξ를 유도하는 원시 지표의 도체 M은 N을 나눈다. Re s>0에서 추가 오일러 인자는 0이 아니므로 ξ 꼬임의 영점은 원시 꼬임의 영점이다. T²=NX로 두면 d≤X에서 Md≤T²이다. 유한 개 ξ에 대한 예외 집합의 합집합을 잡고 T^(2−δ)=(NX)^(1−δ/2)를 대입한다. 보간과 평균제곱 정리는 프로젝트의 해석적 입력이다.
*provenance: ai*

`New.zero_density_quadTwist` · [grh/src/Lib/Analytic/QuadraticTwist.lean:732–735](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean#L732-L735)
*provenance: ai*

```lean
lemma zero_density_quadTwist {N : ℕ} [NeZero N] {δ : ℝ} (hδ : 0 < δ) (H : ℝ) {a : ZMod N}
    (h_class : ∀ d : ℕ, d.Prime → (d : ZMod N) = a → d % 8 = 7 ∧ N.Coprime d) :
    (fun X : ℕ ↦ (#{d ∈ Ioc 0 X | IsBadPrime a (1 / 2 + 9 * δ) H d} : ℝ)) =O[atTop]
      fun X : ℕ ↦ (X : ℝ) ^ (1 - δ / 2)
```

**확인 질문.** 여러 지표 또는 여러 영점이 실패를 증언할 때도 한 번만 세는 대상은 무엇인가? 도체 M에서의 두 세타 꼬리 추정으로부터 T²=NX를 대입한 뒤의 지수 1−δ/2를 유도할 수 있는가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-013-S2 -->

## G-013-S2 · 모든 꼬임에 공통인 소수

노드 [RH.1.1.1](../../skeleton/nodes/RH.1.1.1.json) · appeal-to-input · drafted
*provenance: ai*

법 q>0에서 가역인 류가 주어지고 H와 β>1/2를 먼저 고정한다. Re s≥β, |Im s|≤H인 닫힌 영역에서의 비소멸이 뒤에서 필요한 실수축도 포함하는지 살핀다.
*provenance: ai*

**진술.** 양의 법 q의 가역 잉여류 a에서 모든 소수 d가 d≡7 (mod 8), gcd(d,q)=1을 만족한다고 하자. 실수 H와 β>1/2를 주면, 그 류에 속하는 소수 d 하나가 존재하여 모든 법 q의 디리클레 지표 χ와 모든 Re s≥β, |Im s|≤H인 s에서 E_{χ*}(s)≠0이다. 여기서 χ*=χ(·/d)이고 E는 주지표일 때 (s−1)L(s,χ)를 1에서 해석적으로 연장한 함수, 그 밖에는 L(s,χ)이다.
*provenance: ai*

**증명 개요.** β≥1이면 먼저 3/4에서 시작하는 더 큰 영역을 쓴다. 1/2<β<1이면 δ=(β−1/2)/9를 택한다. 어떤 법 q 지표의 꼬임에 지정된 영역의 영점이 있을 때 그 소수를 예외라 하면 앞의 프로젝트 정리에서 X까지 예외는 O(X^(1−δ/2))개이다. 만일 합동류의 모든 소수가 예외이면 이진 구간 [2ʲ,2ʲ⁺¹)에서 log(p)/p의 합은 O((j+1)2^(−jδ/2))이고, 이를 합하면 수렴한다. 이는 가역 잉여류에서 그 소수합이 발산한다는 결과와 모순이다. 남은 소수 d 하나는 모든 지표에 동시에 쓸 수 있다.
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

**확인 질문.** 가역 잉여류의 모든 소수가 예외라고 가정하자. 앞 단계의 계수로 [2ʲ,2ʲ⁺¹)에서 log p / p의 합은 얼마 이하인가? 그 모순으로 상자 안의 모든 χ와 s에 공통인 d 하나를 고를 수 있는 이유는 무엇인가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-013-S3 -->

## G-013-S3 · 테일러 항의 양성과 수렴 구간 연장

노드 [RH.1.1.2.1](../../skeleton/nodes/RH.1.1.2.1.json) · inequality · drafted
*provenance: ai*

양의 측도 μ와 모든 곳에서 X≤0인 실수 가측함수 X를 쓴다. 실수 내부 수렴점에서 해석적 함수의 싹은 F(z)=∫exp(zX)dμ와 일치해야 하며, σ≤z인 실수 σ에서 그 테일러 급수가 수렴한다는 가정도 필요하다.
*provenance: ai*

**진술.** ℝ 위의 양의 측도 μ와 모든 y에서 X(y)≤0인 실수값 가측함수 X에 대해 F(s)=∫exp(sX)dμ라 놓는다. 실수 z가 지수 적분 수렴집합의 내부점이고 g가 z의 복소 근방에서 F와 일치한다고 하자. 실수 σ≤z에서 g의 z 중심 테일러 급수가 수렴하면 ∫exp(σX)dμ도 유한하다.
*provenance: ai*

**증명 개요.** z−ε가 수렴집합의 내부점이 되도록 ε>0을 잡는다. t≥0에서 tᵏexp(−εt/2)가 유계이므로 |X|의 다항식에 exp(zX)를 곱한 함수는 적분 가능하다. 조금 더 작은 근방에서도 같은 지배를 얻어 적분 안에서 미분할 수 있다. σ에서의 k번째 테일러 항은 exp(zX)((σ−z)X)ᵏ/k!의 적분이다. 모든 항이 음이 아니므로 단조수렴정리에 의해 그 합은 exp(σX)의 적분이다. 테일러 급수의 합이 유한하므로 이 적분도 유한하다.
*provenance: ai*

a의 공에서 해석적인 함수가 오른쪽에서 변환과 일치하면 z>a를 a에 가까이 택한다. z 중심의 반지름 절반짜리 공이 원래 공 안에 들도록 하면 같은 논증으로 a 바로 왼쪽의 실수 σ들까지 적분 가능성을 연장한다.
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

**확인 질문.** σ≤z이고 X≤0일 때 적분할 테일러 항을 모두 음이 아니게 하는 부호는 무엇인가? 단조수렴정리를 쓰기 전에 왜 z보다 왼쪽에 있는 내부 수렴점이 필요한가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-013-S4 -->

## G-013-S4 · 변환의 유수를 없애는 란다우 논증

노드 [RH.1.1.2](../../skeleton/nodes/RH.1.1.2.json) · appeal-to-input · drafted
*provenance: ai*

β>0, 실수 가측성, IsPolar의 성장·유리형 연장 조건, 충분히 큰 v에서의 한쪽 상계와 모든 실수 t>β에서의 유수 부호를 사용한다. 마지막 부호 조건의 영역과 복소수 ρ에 대한 결론의 영역을 구별한다.
*provenance: ai*

**진술.** 실수값 가측함수 E가 v≥0에서 |E(v)|≤C exp v를 만족한다고 하자. Re s>2에서 Φ(s)=∫₀^∞ E(v)exp((1−s)v)dv인 변환이 전 평면에 유리형으로 연장되며, Re s>0의 가능한 극은 단순극이고 정칙점에서는 0으로 둔 유수를 r(s)라 하자. β>0, 충분히 큰 v에서 E(v)≤exp((β−1)v), 모든 실수 t>β에서 Re r(t)≥0이면, 모든 복소수 ρ에서 Re ρ>β일 때 r(ρ)=0이다.
*provenance: ai*

**증명 개요.** 꼬리에서는 E(v)≤exp((β−1)v)를 쓰고 남은 유계 구간에서는 |E(v)|≤C exp v를 써서 K≥1을 고른다. 그러면 K exp(βv)−exp(v)E(v)가 양의 측도의 밀도이다. 그 exp(−sv) 변환 F는 오른쪽에서 Ψ(s)=K/(s−β)−Φ(s)와 같다. β와 실수 비수렴점들을 합친 집합의 상한을 a라 한다. 충분히 오른쪽에서 수렴하므로 a는 유한하다. 지배 미분과 유리형 함수의 일치 정리를 쓰면 Re s>a에서 F는 해석적이고 제거 가능한 점을 연장한 Ψ와 같다.
*provenance: ai*

a>β라 하자. t가 오른쪽에서 a로 갈 때 (t−a)F(t)는 음이 아닌 실수이고 극한은 −r(a)이다. 가정 Re r(a)≥0을 더하면 그 극한은 0이다. 가능한 극은 단순극이므로 제거된다. a 근처의 해석적 연장에 앞 단계의 테일러 논증을 적용하면 a의 왼쪽 한 구간에서도 적분 가능하다. 이는 a가 정한 수렴 경계와 모순이므로 a=β이고 Re s>β에서 모든 유수는 0이다.
*provenance: ai*

`New.IsPolar.landau` · [grh/src/Lib/Analytic/Landau.lean:217–220](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Landau.lean#L217-L220)
*provenance: ai*

```lean
lemma IsPolar.landau {r : ℂ → ℂ} (h : IsPolar E r) {β : ℝ} (hβ : 0 < β)
    (hr : ∀ x : ℝ, β < x → 0 ≤ (r x).re) (hE_le : ∀ᶠ v : ℝ in atTop, E v ≤ Real.exp ((β - 1) * v))
    {ρ : ℂ} (hρ : β < ρ.re) :
    r ρ = 0
```

**확인 질문.** 왜 하나의 K로 반직선 전체에서 exp(v)E(v)≤K exp(βv)를 만들 수 있는가? 양의 변환의 수렴 경계 a가 β보다 크다면 왜 단순극 후보의 유수는 0이며 무엇이 a의 정의와 모순되는가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-013-S5 -->

## G-013-S5 · 닫힌 우반평면의 비소멸

노드 [RH.1.1.3.1](../../skeleton/nodes/RH.1.1.3.1.json) · case-split · drafted
*provenance: ai*

양의 법 q의 지표 χ를 고정한다. 주지표의 1에서의 극을 제거한 전해석 함수 Eχ와 원래의 L(s,χ)를 구별한다.
*provenance: ai*

**진술.** 양의 법 q의 디리클레 지표 χ와 Re s≥1인 복소수 s에 대해 χ가 주지표가 아니거나 s≠1이면 L(s,χ)≠0이다. 주지표의 s=1에서는 정칙화 함수 Eχ의 값이 q를 나누는 소수 p에 대한 (1−1/p)의 유한곱이어서 역시 0이 아니다. 따라서 Eχ는 닫힌 오른쪽 반평면 전체에서 비소멸이다.
*provenance: ai*

**증명 개요.** χ가 주지표가 아니거나 s≠1일 때 Re s≥1에서의 L(s,χ) 비소멸에 고정된 Mathlib 정리를 쓴다. 그 정리는 경계 Re s=1도 포함하며, 열린 반평면에서는 수렴하는 L 급수의 비소멸을 쓴다. 주지표의 s=1에서 정칙화한 값은 q의 서로 다른 소인수 p에 대한 (1−1/p)의 곱이다. 각 p≥2에서 인수가 양수이고 q=1의 빈 곱은 1이다. s≠1에서는 s−1을 곱해도 비소멸이 보존된다.
*provenance: ai*

`New.entireL_ne_zero` · [grh/src/Lib/Analytic/EntireLFunction.lean:131](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L131)
*provenance: ai*

```lean
lemma entireL_ne_zero (hs : 1 ≤ s.re) : entireL χ s ≠ 0
```

**확인 질문.** Re s=1에서 정칙화 함수의 값을 따로 계산해야 하는 (χ,s)는 무엇인가? 법이 1일 때도 그 값이 0이 아닌 이유는 무엇인가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-013-S6 -->

## G-013-S6 · 유수의 부호와 소멸에서 영점 차수 읽기

노드 [RH.1.1.3](../../skeleton/nodes/RH.1.1.3.json) · computation · drafted
*provenance: ai*

부호를 구할 때는 실수 반직선 전체, 결론에는 후보점 ρ에서 꼬인 지표들의 비소멸이 필요하다. 1에서는 변환의 제거 가능한 값을 쓴다.
*provenance: ai*

**진술.** β>1/2, q>0을 고정하고 법 q의 χ마다 Eχ의 s에서의 영점 차수를 mχ(s), 그 합을 n(s)라 하자. Eχ는 주지표일 때 (s−1)L(s,χ)의 해석적 연장이고 그 밖에는 L(s,χ)이다. 꼬인 지표들의 차수가 모두 0인 s≠0,1에서 변환의 유수는 n(s)/[φ(q)s(1−s)]이다. 모든 실수 t>β에서 꼬임이 비소멸이면 그 반직선에서 유수의 실수부는 음이 아니다. Re ρ>β, ρ≠1에서 꼬임들이 비소멸이고 유수가 0이면 모든 Eχ(ρ)가 0이 아니다. 1의 유수는 특이점 제거로 0이다.
*provenance: ai*

**증명 개요.** 앞 단계로 모든 Eχ가 Re s≥1에서 0이 아니므로 항등적으로 0인 경우도 없다. ρ 근방에서 Eχ는 (s−ρ)ᵐ과 0이 아닌 해석적 인자의 곱으로 쓸 수 있고, m은 음이 아닌 정수이다. 꼬인 지표가 모두 비소멸이면 분자는 원래 지표 차수들의 합 n(t)이다. β<t<1에서는 φ(q)t(1−t)>0이고, t>1에서는 분자가 0이다. t=1에서는 변환의 특이점이 제거되어 유수가 0이다. 이제 Re ρ>β>1/2, ρ≠1이면 분모 φ(q)ρ(1−ρ)가 0이 아니다. 유수가 0이면 n(ρ)=0이므로 각 m도 0이며, 국소 인수분해에서 Eχ(ρ)≠0을 얻는다.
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

**확인 질문.** 실수 t>β에서 1 미만, 1, 1 초과의 세 경우에 유수 부호를 각각 점검할 수 있는가? 꼬인 차수가 모두 0인 복소점 ρ≠1에서는 유수가 0이라는 사실이 왜 각 원래 지표의 영점 차수를 모두 0으로 만드는가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-013-S7 -->

## G-013-S7 · 한쪽 소수합 경계와 비소멸

노드 [RH.1.1](../../skeleton/nodes/RH.1.1.json) · assembly · drafted
*provenance: ai*

β>1/2, 8의 양의 배수 q와 조건에 맞는 d₀를 고정한다. 각 소수 d≡d₀ (mod q)에 대해 실수 가중 나머지 R_d(x)가 충분히 큰 x에서 상계 x^(β−1)를 만족한다고 가정하며 그 문턱은 d마다 다를 수 있다. 결론의 범위는 이 법의 모든 지표와 Re ρ>β, ρ≠1인 점들이다.
*provenance: ai*

**진술.** β>1/2, 8의 양의 배수 q, q와 서로소이고 d₀≡7 (mod 8)인 자연수 d₀를 고정한다. 소수 d≡d₀ (mod q)에 대해 λ(n)은 n≡1 (mod q)에서 Λ(n)(1−(n/d)), 그 밖에서 0이다. φ(q)는 오일러 피 함수, Λ는 폰 망골트 함수, (·/d)는 르장드르 기호이다. Eχ는 주지표일 때 (s−1)L(s,χ)를 1까지 연장한 함수, 그 밖에는 L(s,χ)이고, χ*=χ(·/d)이다. 법 q의 지표 전체에 대해 G(s)=[Σχ(E′_{χ*}/E_{χ*}−E′χ/Eχ)(s)−1]/φ(q), c=Re G(1)라 쓴다. x>0에서 R_d(x)=Σ_{1≤n≤x}λ(n)(1/n−1/x)−log(x)/φ(q)−c이다. 모든 해당 소수 d에 대해 실수 문턱 X(d)가 있어 x≥X(d)이면 R_d(x)≤x^(β−1)이라 하자. 그러면 모든 법 q의 지표 ψ와 모든 ρ≠1, Re ρ>β에서 L(ρ,ψ)≠0이다.
*provenance: ai*

**증명 개요.** ψ와 ρ를 고정하고 H=|Im ρ|로 잡는다. 앞의 공통 소수 정리로 지정된 류에서 d를 하나 고르면 그 꼬임은 ρ와 모든 실수 t>β에서 모든 지표에 대해 비소멸이다. 합동식으로 d≡7 (mod 8), gcd(d,q)=1을 얻는다. RH.1.2의 변환에서 가능한 극은 단순극이고 명시적 유수 식이 있다. 지금 고른 점들에서는 꼬인 차수가 모두 0이므로 유수는 원래 차수의 합을 φ(q)s(1−s)로 나눈 값이다. 1에서는 제거 가능성을 쓴다.
*provenance: ai*

RH.1.1.3에서 실수 반직선의 유수 부호를 얻는다. 고른 d에 대한 상계에 x=exp v를 대입하고 란다우 정리를 적용하면 ρ의 유수가 0이다. 다시 차수 합의 논증으로 Eψ(ρ)≠0을 얻는다. 주지표일 때는 ρ−1≠0을 써서 원래 L 함수의 비소멸을 얻는다.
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

**확인 질문.** ψ와 ρ를 고정하고 H=|Im ρ|로 놓자. d를 고르는 단계와 그 d의 문턱 X(d)를 사용하는 단계의 순서는 어떠한가? 8∣q, d₀≡7 (mod 8), gcd(d₀,q)=1이 선택에 충분한 이유와 ρ≠1이 쓰이는 곳은 어디인가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

## 판정의 범위

각 긍정 판정은 해당 단계의 진술·논증과 지정된 G 선언 사이의 대응에 한정된다. 입력 정리의 증명과 다른 노드의 판정은 별도로 기록한다. 소유자는 M1 통과 후 [판정 양식](VERDICTS.md)에 판정과 실제 읽은 시간을 적는다.
*provenance: ai*
