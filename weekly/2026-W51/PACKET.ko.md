# 2026-W51 · 소수 오차의 변환과 절단점의 점별 추정

상태는 초안이다. 판정 전 M1을 통과해야 한다. 편집상 주간 읽기 분량은 3–4시간이다. 아래 Lean 발췌는 고정된 G 원문의 선언부이며 M1의 타입 출력은 [기계 기록](M1_TYPES.md)에 둔다.
*provenance: ai*

RH.1은 정규화된 소수 나머지의 두 성질을 이용한다. RH.1.2는 판정법에 투입할 변환과 유수를 구하고 RH.1.3은 한쪽 경계 논증에서 쓸 두 번째 절단점에서의 점별 추정을 준다. [대상 G 지도](../../targets/G/MAP.md)
*provenance: ai*

고정 원문 G `72fead102f663d5c7a407964a13dc0cf9d977207` · 아틀라스 노드 판 `7725d493d7046052b2f4e2ee22c6cc022a260b42`.
*provenance: ai*

## 이번 주의 전제와 배경

법 q의 가역원에서 문자 직교성을 써서 합동류를 고른다. 절대수렴 반평면에서 디리클레 L-급수의 로그 미분은 폰 망골트 가중 급수로 표현된다. 국소 무영점 추정과 타우버 추정은 프로젝트 라이브러리 입력이다. 아래 단계에서 이들의 적용 영역을 대조한다. [소수 오차](../../skeleton/nodes/RH.1.2.json) · [점별 추정](../../skeleton/nodes/RH.1.3.json)
*provenance: ai*

<!-- step G-014-S1 -->

## G-014-S1 · 잉여류 가중치의 디리클레 급수

노드 [RH.1.2.1](../../skeleton/nodes/RH.1.2.1.json) · computation · drafted
*provenance: ai*

d는 홀수 소수, q는 d와 서로소인 양의 정수이다. Re s>1에서 지표 직교성을 적용한 뒤 폰 망골트 급수의 로그 미분 항등식을 적용한다.
*provenance: ai*

**진술.** 홀수 소수 d, d와 서로소인 양의 정수 q를 고정한다. φ(q)는 오일러 피 함수, Λ는 폰 망골트 함수이고 (·/d)는 르장드르 기호이다. λ(n)은 n≡1 (mod q)일 때 Λ(n)(1−(n/d)), 그 밖에는 0이다. 각 법 q 지표 χ에 대해 χ*=χ(·/d)라 쓰고, Eχ는 주지표이면 (s−1)L(s,χ)를 1까지 해석적으로 연장한 함수, 그 밖에는 L(s,χ)이다. G(s)=[Σχ(E′_{χ*}/E_{χ*}−E′χ/Eχ)(s)−1]/φ(q), c=Re G(1)라 놓는다. Re s>1에서 절대수렴하는 D(s)=Σ_{n≥1}λ(n)n^(−s)는 s/[φ(q)(s−1)]+G(s)와 같다.
*provenance: ai*

**증명 개요.** 법 q의 모든 지표에 대해 χ(n)−χ*(n)을 평균하면 단원에서는 지표 직교성에 의해 n≡1 (mod q)의 지시함수에 1−(n/d)를 곱한 값이 나오고, 비단원에서는 모든 지표가 0이다. Λ(n)을 곱하면 λ(n)을 얻는다. Re s>1에서 해당 급수들은 절대수렴한다. RH.1.2.1.1의 폰 망골트 급수는 −L′/L이다. 주지표일 때 Eχ=(s−1)L을 로그 미분하면 급수는 1/(s−1)−E′χ/Eχ이고 비주지표에서는 극 보정이 없다.
*provenance: ai*

중국인의 나머지 정리로 q에서는 1이고 d에서는 이차 비잉여인 수를 고르면 그 단원에서 χ*의 값은 −1이다. 따라서 꼬임에는 주지표가 없고 극 보정은 원래 주지표에서만 생긴다. φ(q)로 나누고 1/(s−1)=s/(s−1)−1을 대입하면 G 안의 −1까지 복원된다.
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

**확인 질문.** q에서 1이고 d에서 비제곱인 단원을 사용하여 꼬임이 주지표일 수 있는지 판별하라. 어떤 항에서 1/(s−1)이 나오며 이것이 어떻게 G의 −1을 만드는가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-014-S2 -->

## G-014-S2 · 최초 수렴 반평면의 라플라스 변환

노드 [RH.1.2.2](../../skeleton/nodes/RH.1.2.2.json) · computation · drafted
*provenance: ai*

변환에서 순서를 교환하는 반평면 Re s>2와 디리클레 급수 항등식의 반평면 Re s>1을 구별한다.
*provenance: ai*

**진술.** 홀수 소수 d와 서로소인 양의 법 q를 고정한다. φ(q)는 오일러 피 함수, Λ는 폰 망골트 함수이고 (·/d)는 르장드르 기호이다. λ(n)은 n≡1 (mod q)일 때 Λ(n)(1−(n/d)), 그 밖에는 0이다. 각 법 q 지표 χ에 대해 χ*=χ(·/d)라 쓰고, Eχ는 주지표이면 (s−1)L(s,χ)를 1까지 해석적으로 연장한 함수, 그 밖에는 L(s,χ)이다. G(s)=[Σχ(E′_{χ*}/E_{χ*}−E′χ/Eχ)(s)−1]/φ(q), c=Re G(1)라 놓는다. 양의 실수 x에서 R(x)=Σ_{1≤n≤x}λ(n)(1/n−1/x)−log(x)/φ(q)−c라 놓는다. Re s>2이면 ∫₀^∞R(exp v)exp((1−s)v)dv=(G(s)/s−c)/(s−1)이다.
*provenance: ai*

**증명 개요.** r=0,1에 대해 Sᵣ(y)=y^(−r)Σ_{1≤n≤y}λ(n)n^(r−1)라 쓰면 y=exp v일 때 n번째 항은 v=log n에서 시작한다. n^(r−1)exp((1−s−r)v)를 그곳부터 무한대까지 적분하면 n^(−s)/(s+r−1)이다. λ(n)≤2n이고 Σn^(1−Re s)가 수렴해 합과 적분을 교환할 수 있다. 따라서 S₀−S₁의 변환은 D(s)/(s−1)−D(s)/s이다.
*provenance: ai*

v와 1의 변환은 각각 1/(s−1)²와 1/(s−1)이다. 계수 1/φ(q)와 c를 붙여 빼고 앞 단계의 D(s)=s/[φ(q)(s−1)]+G(s)를 대입한다. 이차 극 모양의 항이 정확히 상쇄되어 표시한 변환을 얻는다.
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

**확인 질문.** r=0,1에 대해 v=log n에서 시작하는 n번째 항의 적분을 구하라. Re s>2에서 어떤 가합 상계가 합·적분 순서 교환을 정당화하는가? 중심화하는 두 항의 변환을 따라가며 이차 극 모양의 항을 소거할 수 있는가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-014-S3 -->

## G-014-S3 · 가중 소수합 나머지의 유리형 연장

노드 [RH.1.2](../../skeleton/nodes/RH.1.2.json) · assembly · drafted
*provenance: ai*

유수 계산은 RH.1.2.3의 New.tendsto_logDerivMean_residue(grh/src/New/Reduction/Zeros/PrimeError.lean:387–391), 중심화는 RH.1.2.4의 New.ofReal_re_logDerivMean_one(같은 파일:335–336)를 함께 읽는다. 후자에서는 x>2에서 변환이 실수라는 사실과 [1,∞)를 따른 해석성을 써서 Im G(1)=0을 얻는다.
*provenance: ai*

**진술.** 법 8에서 7인 소수 d와 d에 서로소인 양의 정수 q를 고정한다. φ(q)는 오일러 피 함수, Λ는 폰 망골트 함수이고 (·/d)는 르장드르 기호이다. λ(n)은 n≡1 (mod q)일 때 Λ(n)(1−(n/d)), 그 밖에는 0이다. 각 법 q 지표 χ에 대해 χ*=χ(·/d)라 쓰고, Eχ는 주지표이면 (s−1)L(s,χ)를 1까지 해석적으로 연장한 함수, 그 밖에는 L(s,χ)이다. G(s)=[Σχ(E′_{χ*}/E_{χ*}−E′χ/Eχ)(s)−1]/φ(q), c=Re G(1)라 놓는다. 양의 실수 x에서 R(x)=Σ_{1≤n≤x}λ(n)(1/n−1/x)−log(x)/φ(q)−c라 놓는다. v↦R(exp v)는 가측이고 v≥0에서 |R(exp v)|≤(|c|+5)exp v이다. 핵 exp((1−s)v)에 대한 변환은 Re s>2에서 전 평면으로 유리형 연장되며 Re ρ>0에서 가능한 극은 단순극이다. ρ≠1인 이 반평면에서 유수는 Σχ(ordρ Eχ−ordρ E_{χ*})/[φ(q)ρ(1−ρ)]이다. 1에서는 특이점이 제거 가능하고 Lean의 0으로 나누기 정의에서도 유수 식은 값 0을 갖는다.
*provenance: ai*

**증명 개요.** 유한합의 각 항을 지시함수로 써서 가측성을 얻고, λ(n)≤2n과 바닥 첨자를 이용해 성장 상수를 얻는다. 두 변환 공식을 대입하면 (G(s)/s−c)/(s−1)이 남는다. 0과 1 밖에서는 로그 도함수의 유수 계산을 적용한다. 1에서는 G가 해석적이고 G(1)=c이므로 특이점이 제거된다.
*provenance: ai*

z>0, A≥⌊z⌋이면 1/n−1/z의 양의 부분은 n≤z에서 원래 가중치이고 n>z에서는 0이다. A≥z이면 A를 괄호 안에 곱하고 합을 A로 나눌 수 있다. 법이 1이면 지표가 하나여서 정칙화한 제타 함수의 1에서의 로그 도함수와 꼬인 항을 직접 대입한다. 이로부터 Re G₁(1)=−1−chowlaSelbergConst(d)를 얻는다.
*provenance: ai*

별도의 크기 추정에서는 N=0을 먼저 처리한다. 1≤n≤N이면 N/n≤2⌊N/n⌋이다. 양변에 Λ(n)≥0을 곱하여 더한다. 약수 합성곱 공식으로 ∑Λ(n)⌊N/n⌋=∑log k이고, 오른쪽은 N log N 이하이다. N>0으로 나누면 ∑Λ(n)/n≤2 log N이 된다.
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

**확인 질문.** ρ≠0,1일 때 u(ρ)≠0인 인수분해 E(z)=(z−ρ)ᵐu(z)에서 유수 식의 빼기 순서를 유도하라. 1에서 c=Re G(1)는 정의상 실수이다. G(1)=c임을 별도로 증명해 특이점을 제거하는 논증은 무엇인가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-014-S4 -->

## G-014-S4 · 두 절단점 사이의 차와 로그 변수의 변화량

노드 [RH.1.3.1](../../skeleton/nodes/RH.1.3.1.json) · inequality · drafted
*provenance: ai*

이 단계는 소수 d, 양의 법 q에 대해 쓸 수 있다. 체비쇼프 입력은 RH.1.3.1.1을 참조하며 중심화 상수 c는 두 값을 뺄 때 사라진다.
*provenance: ai*

**진술.** 소수 d와 양의 정수 q를 고정한다. φ(q)는 오일러 피 함수, Λ는 폰 망골트 함수이고 (·/d)는 르장드르 기호이다. λ(n)은 n≡1 (mod q)일 때 Λ(n)(1−(n/d)), 그 밖에는 0이다. 각 법 q 지표 χ에 대해 χ*=χ(·/d)라 쓰고, Eχ는 주지표이면 (s−1)L(s,χ)를 1까지 해석적으로 연장한 함수, 그 밖에는 L(s,χ)이다. G(s)=[Σχ(E′_{χ*}/E_{χ*}−E′χ/Eχ)(s)−1]/φ(q), c=Re G(1)라 놓는다. 양의 실수 x에서 R(x)=Σ_{1≤n≤x}λ(n)(1/n−1/x)−log(x)/φ(q)−c라 놓는다. 1≤y≤z이면 |R(z)−R(y)|≤13(z−y)/y이다. 0≤u≤v≤u+1이면 |R(exp v)−R(exp u)|≤26(v−u)이다.
*provenance: ai*

**증명 개요.** A(t)=Σ_{0≤n≤t}λ(n)−t/φ(q)라 놓으면 n=0 항은 0이다. 0≤λ(n)≤2Λ(n)와 RH.1.3.1.1의 체비쇼프 상계에서 Σλ(n)≤12t와 |A(t)|≤13t를 얻는다. 1에서 y까지 A(t)/t²를 적분하면 각 n의 기여는 λ(n)(1/n−1/y)이고 연속항의 적분은 −log y/φ(q)이다. 따라서 이 적분은 R(y)+c이며 정수 y에도 성립한다.
*provenance: ai*

y,z의 식을 빼면 [y,z]에서 적분함수의 절댓값은 13/t≤13/y이다. 이것이 첫 부등식을 준다. y=exp u, z=exp v로 두고 h=v−u∈[0,1]에서 볼록성으로 exp h−1≤(e−1)h≤2h를 쓰면 두 번째 부등식을 얻는다.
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

**확인 질문.** 체비쇼프 상계 ΣΛ(n)≤6t로부터 중심화 항 t/φ(q)를 남겨 둔 채 적분함수의 상계 13/t를 유도하라. 상수 13과 26을 얻을 때 y≥1과 0≤v−u≤1은 각각 어디에 쓰이는가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-014-S5 -->

## G-014-S5 · 고정 지표의 영점 없는 영역

노드 [RH.1.3.2](../../skeleton/nodes/RH.1.3.2.json) · inequality · drafted
*provenance: ai*

문턱은 개별 지표에 대한 것이다. 명시적 판본에서는 χ를 고정하고 ℓ≥10¹⁰, N≤exp ℓ를 요구한다. 실수 지표의 근방 조건은 |z−1|≤1/ℓ이면 1/ℓ≤|regularL(χ,z)|라는 것이다.
*provenance: ai*

**진술.** 양의 법 N과 그 법의 지표 χ를 고정한다. 주지표이면 Eχ는 (s−1)L(s,χ)의 1에서의 연장이고, 그 밖에는 Eχ=L(s,χ)이다. χ와 법에 의존할 수 있는 문턱 ℓ₀가 있어 모든 실수 ℓ≥ℓ₀와 모든 s에서 Re s≥1−ℓ⁻²⁵, |s|≤exp ℓ이면 Eχ(s)≠0이고 |E′χ(s)/Eχ(s)|≤2ℓ²⁵이다.
*provenance: ai*

**증명 개요.** η=ℓ⁻²⁵라 놓고 보조 정칙화 함수 regularL의 값을 s와 s+2η에서 비교한다. 지정 영역에서 이동한 점의 절댓값 하계는 12/ℓ²²이고 두 점을 잇는 선분에서 도함수 상계를 적분한 변화량은 4/ℓ²² 이하이다. 이로써 비소멸과 로그 미분 상계를 얻는다. 실수 지표의 1 근방에는 χ에 의존하는 초기 근방 추정을 쓰고, 보조 정칙화를 Eχ와 그 로그 미분으로 바꾼다. ℓ≥10¹⁰, 고정 법의 크기 조건, 그 근방 조건을 동시에 만족하도록 문턱을 올리면 결론이 성립한다.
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

**확인 질문.** 명시적 보조정리에서 χ²=1일 때의 1 근방 가정을 찾아라. χ를 먼저 고정하고 ℓ₀를 택하면 그 가정을 어떻게 충족하는가? 뒤의 원판을 다룰 때 |Im s|뿐 아니라 |s|의 상계가 필요한 이유는 무엇인가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-014-S6 -->

## G-014-S6 · 분할차 변환의 타우버 정리

노드 [RH.1.3.3](../../skeleton/nodes/RH.1.3.3.json) · appeal-to-input · drafted
*provenance: ai*

타우버 정리는 해석 영역의 A를 하나 고정하고 각 B의 문턱은 달라도 되게 한다. 원판이 영역에 포함되는지 실수부 조건과 |s|≤exp ℓ 조건을 모두 써서 검사한다.
*provenance: ai*

**진술.** 가측 실수함수 R와 복소함수 F, 실수 L을 주고 0≤u≤v≤u+1에서 |R(v)−R(u)|≤L(v−u)라 하자. Re s>2에서 ∫₀^∞R(v)exp((1−s)v)dv=(F(s)−F(1))/(s−1)이라 가정한다. 어떤 고정 자연수 A가 있어 충분히 큰 모든 실수 ℓ 및 Re s≥1−ℓ^(−A), |s|≤exp ℓ인 모든 s에서 F가 복소 미분 가능하고 |F(s)|≤ℓ^A라고 하자. 그러면 각 자연수 B마다 모든 충분히 큰 실수 u에서 |R(u)|≤1/u^B이다.
*provenance: ai*

**증명 개요.** 큰 u에서 k=⌊u^(2B+4)⌋, H=(k+1)/u로 둔다. 1+H에서 변환을 k회 미분하고 정규화하면 vᵏexp(−Hv)에 비례하는 감마 확률밀도로 R를 평균한 계수를 얻는다. 평균은 u이고 표준편차는 u/√(k+1)이다. 단위 길이의 립시츠 추정을 이어 붙이면 반직선 전체에서 쓸 수 있다. 모멘트 추정을 적용하면 평균과 R(u)의 차이는 2L/u^(B+1) 이하이다.
*provenance: ai*

ℓ=(2B+5)log u, η=ℓ^(−A)로 잡으면 큰 u에서 중심 1+H, 반지름 H+η인 원판이 제어 영역에 들어간다. 1에서 제거 가능하게 정의한 F의 분할차에 코시 추정을 쓰면 반지름의 여분 η 덕에 k차 계수에 기하급수적 이득이 생겨 같은 정규화 계수의 절댓값이 1/u^(B+1) 이하이다. 두 오차를 더한 (1+2L)/u^(B+1)는 결국 1/u^B 이하이다.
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

**확인 질문.** H=(k+1)/u일 때 감마 평균의 중심이 u가 되는 이유와 단위 구간 립시츠 추정이 제어하는 오차는 무엇인가? 별도의 코시 추정에서 반지름에 무엇을 더해야 Hᵏ에 비해 이득이 생기는가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-014-S7 -->

## G-014-S7 · 두 번째 절단점에서의 점별 소수 정리

노드 [RH.1.3](../../skeleton/nodes/RH.1.3.json) · assembly · drafted
*provenance: ai*

d,q,B를 고정한 뒤 절단점 y를 변화시킨다. 여기서 얻는 것은 충분히 큰 모든 절단점에 대한 점별 추정이다.
*provenance: ai*

**진술.** 홀수 소수 d와 서로소인 양의 정수 q를 고정한다. φ(q)는 오일러 피 함수, Λ는 폰 망골트 함수이고 (·/d)는 르장드르 기호이다. λ(n)은 n≡1 (mod q)일 때 Λ(n)(1−(n/d)), 그 밖에는 0이다. 각 법 q 지표 χ에 대해 χ*=χ(·/d)라 쓰고, Eχ는 주지표이면 (s−1)L(s,χ)를 1까지 해석적으로 연장한 함수, 그 밖에는 L(s,χ)이다. G(s)=[Σχ(E′_{χ*}/E_{χ*}−E′χ/Eχ)(s)−1]/φ(q), c=Re G(1)라 놓는다. 양의 실수 x에서 R(x)=Σ_{1≤n≤x}λ(n)(1/n−1/x)−log(x)/φ(q)−c라 놓는다. 모든 자연수 B에 대해 Y(d,q,B)가 존재하여 모든 실수 y≥Y에서 |R(y)|≤1/(log y)^B이다. 따라서 y→∞이면 R(y)→0이다.
*provenance: ai*

**증명 개요.** E(v)=R(exp v)는 가측이고 RH.1.3.1에 의해 단위 구간 립시츠 조건을 만족한다. RH.1.2.2와 RH.1.2.4를 합하면 이 함수의 라플라스 변환은 F(s)=G(s)/s의 1에서의 분할차이다. G에 나오는 법 q의 지표와 그 꼬임 각각에서 RH.1.3.2의 상계 2ℓ²⁵를 쓴다. 유한 개 문턱의 최댓값을 취하고 N이 법 q의 지표 수일 때 ℓ≥8N+2도 요구한다.
*provenance: ai*

더 좁은 영역 Re s≥1−ℓ⁻²⁶, |s|≤exp ℓ에서는 |s|≥1/2이고 모든 분모가 0이 아니다. 2N개의 로그 미분과 상수항 1을 삼각부등식으로 합하면 |F(s)|≤(8N+2)ℓ²⁵≤ℓ²⁶이고 F는 이곳에서 해석적이다. 따라서 A=26으로 RH.1.3.3을 적용한 뒤 v=log y로 바꾼다. B=1을 택하면 극한도 얻는다.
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

**확인 질문.** 유한 개 지표 문턱의 최댓값을 취한 뒤 지수 26이 어떻게 상수를 흡수하면서 지수 25의 영점 없는 영역 안에 머무르는가? 어떤 변수 치환으로 모든 큰 절단점에서의 점별 상계를 얻으며, 그 문턱은 무엇에 의존할 수 있는가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

## 판정의 범위

각 긍정 판정은 해당 단계의 진술·논증과 지정된 G 선언 사이의 대응에 한정된다. 입력 정리의 증명과 다른 노드의 판정은 별도로 기록한다. 소유자는 M1 통과 후 [판정 양식](VERDICTS.md)에 판정과 실제 읽은 시간을 적는다.
*provenance: ai*
