# 2026-W53 · 허용 자료에 대한 주부등식

상태는 초안이다. 판정 전 M1을 통과해야 한다. 편집상 주간 읽기 분량은 3–4시간이다. 아래 Lean 발췌는 고정된 G 원문의 선언부이며 M1의 타입 출력은 [기계 기록](M1_TYPES.md)에 둔다.
*provenance: ai*

RH.1.4는 정수 절단점에서 RH.2를 이용한다. 이번 주에는 허용 자료를 고정하고 같은 벡터족에 대한 그람 행렬식 상계와 하계를 비교한다. 독립 벡터를 고를 때 남는 차원과 지표 항의 계수를 추적한다. [대상 G 지도](../../targets/G/MAP.md)
*provenance: ai*

고정 원문 G `72fead102f663d5c7a407964a13dc0cf9d977207` · 아틀라스 노드 판 `7725d493d7046052b2f4e2ee22c6cc022a260b42`.
*provenance: ai*

## 이번 주의 전제와 배경

허용 자료와 척도 부등식을 가정한다. A는 짧은 생성 형식과 지표 상계를, B는 목표 차원의 대부분을 유지하는 평행이동 개수의 상계를, C는 충분히 큰 독립 벡터족에 대한 하계를 준다. 각 가정은 아래의 해당 단계에 적었으며 세 입력의 증명은 이번 판정 범위 밖이다. [허용 자료](../../skeleton/nodes/RH.2.D.json) · [비틀린 격자](../../skeleton/nodes/RH.2.T.json)
*provenance: ai*

<!-- step G-016-S1 -->

## G-016-S1 · 주부등식

노드 [RH.2](../../skeleton/nodes/RH.2.json) · assembly · drafted
*provenance: ai*

**진술.** 매개변수 P와 허용 자료 D : Data P를 고정한다. m은 올림 수, f는 무한 자리 수, a는 긴 차수, b는 가중치 척도, R은 이 자료의 부호 있는 총나머지다. 그러면 mR ≤ fa(log b)⁵이다. 필요한 절단점에서 이러한 D를 구성하는 것은 별도의 존재 단계다. (`New.star_inequality`, `grh/src/New/Reduction/MainInequality.lean:82–88`; `New.Data.totalRemainder`, `grh/src/New/Reduction/PrimeSums.lean:71–73`.)
*provenance: ai*

**증명 개요.** B에서 표적 차원 d의 (1−4/b²) 이상을 생성하는 소수의 평행이동을 고른다. A(a)가 주는 짧은 정수 원형식의 생성족을 평행이동한 상에서 n개 기저 벡터를 고른다. H를 주량, E=fa(log b)⁴, I=10 log(1+2b²) fa(log b)³이라 두자. 아다마르 부등식과 A(b)는 로그 제곱 공변부피의 상계 n(H−mR+E)와 지수의 상계 dI를 준다. C는 공변부피 항에 지수의 두 배를 더한 값이 d(H−3E) 이상임을 준다. n≤d, H+E≥0이므로 n·mR≤d(4E+2I)가 된다. 척도 조건으로 d/2≤n, d>0, |2(4E+2I)|≤fa(log b)⁵를 얻고 n으로 나눈다. A·B·C는 이 단계에서 진술을 입력으로 받는다. (`New.star_inequality`, `grh/src/New/Reduction/MainInequality.lean:89–156`.)
*provenance: ai*

`New.star_inequality` · [grh/src/New/Reduction/MainInequality.lean:87–88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L88)
*provenance: ai*

```lean
theorem star_inequality {P : Parameters} (D : Data P) :
    D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5
```

**확인 질문.** 고정한 원문의 D : Data P를 읽어라. mR ≤ fa(log b)⁵의 어느 양들이 주어진 D에 의존하는가? 이를 지정한 충분히 큰 정수 절단점에서 쓰려면 어떤 별도의 존재 진술이 필요한가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-016-S2 -->

## G-016-S2 · 두 절단점에서 기대 주항 빼기

노드 [RH.2.6](../../skeleton/nodes/RH.2.6.json) · computation · drafted
*provenance: ai*

**진술.** D의 총나머지를 R, 정규화한 소수 나머지를 Rq(z)라 하자. A=|Φa|, B=|Φb|, q=q₀이고 x와 x₁은 두 절단점, a는 긴 차수다. 그러면 R=a[B(Rq(x)−Rq(x₁))+A R₁(x₁)]이다. (`New.Data.sum_aPlaces_primeSum`, `grh/src/New/Reduction/PrimeSums.lean:132–182`)
*provenance: ai*

**증명 개요.** 자리 합과 정수 합을 맞바꾸고 (1,x₁), (q,x), (q,x₁)에 정규화 항등식을 쓴다. cq는 차에서 소거된다. 남는 주항은 a[A(log x₁+c₁)+B(log x−log x₁)/φ(q)]이다. f=Aφ(q)와 두 가중치의 로그 평균을 쓰면 기대값에 A를 곱한 것도 이 주항과 같다. 두 식을 빼면 결론이 나온다. (`New.Data.sum_aPlaces_primeSum`, `grh/src/New/Reduction/PrimeSums.lean:132–182`)
*provenance: ai*

`New.Data.totalRemainder_eq` · [grh/src/New/Reduction/PrimeSums.lean:177–180](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L177-L180)
*provenance: ai*

```lean
lemma totalRemainder_eq :
    D.totalRemainder =
      D.a * (#D.bPlaces * (primeRemainder P.d P.q₀ D.x - primeRemainder P.d P.q₀ D.x₁) +
        #D.aPlaces * primeRemainder P.d 1 D.x₁)
```

`New.Data.card_aPlaces_mul_mainPrimeSum` · [grh/src/New/Reduction/PrimeSums.lean:165–168](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L165-L168)
*provenance: ai*

```lean
lemma card_aPlaces_mul_mainPrimeSum :
    #D.aPlaces * D.mainPrimeSum =
      D.a * (#D.aPlaces * (D.logX₁ + (logDerivMean P.d 1 1).re) +
        #D.bPlaces * ((D.logX - D.logX₁) / P.q₀.totient))
```

**확인 질문.** q=q₀와 두 절단점 x, x₁을 써서 R/a를 |Φa|와 |Φb|의 계수까지 펼쳐라. x₁에서의 값을 빼면 q에 의존하는 상수가 왜 사라지며, |Φa|에 기대값을 곱한 항이 어느 주항을 지우는가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-016-S3 -->

## G-016-S3 · 정리 A. 짧은 정수적 형식과 지표

노드 [RH.2.A](../../skeleton/nodes/RH.2.A.json) · appeal-to-input · statement-only
*provenance: ai*

**진술.** 허용 자료 D에서 X를 분기 원공간, Bₛ를 정규화된 푸앵카레 사상, Θ₁을 자명한 꼬임의 올림이라 하자. 모든 p진 식별에서 정수적이고 모든 s와 모든 복소 자기동형 σ에서 ‖Θ₁Bₛφ‖²σ≤exp(H−mR+fa(log b)⁴)인 형식 φ가 X를 생성한다. H는 주량, R은 총나머지, m은 올림 수, f는 무한 자리 수, a는 긴 차수, b는 가중치 척도다. 또한 유한 집합 t와 유한 표적족 y에서 각 yᵢ가 어떤 s∈t와 어디서나 정수적인 φ∈X에 대해 Bₛφ이면, y의 로그 지수는 2|t|·dim(X)·fa(log b)³ 이하이다.
*provenance: ai*

**입력으로 쓰는 범위.** A(a)에서 모든 평행이동과 복소 자기동형에 대해 동시에 짧은 정수적 분기 형식들의 생성 성질을 받는다. A(b)는 유한 집합 t의 각 이동 아래 정수 형식의 상에서 고른 유한족에 지수 상계 2|t| dim(원공간)·fa(log b)³를 준다. New.star_inequality가 첫 입력을 쓰는 곳은 grh/src/New/Reduction/MainInequality.lean:98–109, 둘째를 쓰는 곳은 같은 파일 120–129행이다.
*provenance: ai*

`New.Data.span_short_integralRamified_eq_top` · [grh/src/New/Reduction/ShortAndEnough.lean:254–257](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L254-L257)
*provenance: ai*

```lean
theorem span_short_integralRamified_eq_top :
    span ℂ {φ ∈ D.integralRamified | ∀ (s : D.chosenGL) (σ : ℂ ≃+* ℂ),
      (D.Θ 1 (D.normalizedPoincare s φ)).normSqAt σ ≤
        exp (D.mainAmount - D.m * D.totalRemainder + D.f * D.a * D.logB ^ 4)} = ⊤
```

`New.Data.indexLe_normalizedPoincare` · [grh/src/New/Reduction/ShortAndEnough.lean:373–375](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L373-L375)
*provenance: ai*

```lean
theorem indexLe_normalizedPoincare (t : Finset D.chosenGL) {n : ℕ} {y : Fin n → D.targetForms}
    (hy : ∀ i : Fin n, ∃ s ∈ t, y i ∈ D.normalizedPoincare s '' D.integralRamified) :
    D.targetLattice.IndexLe y (#t * finrank ℂ D.ramifiedSourceForms * (2 * D.errorUnit))
```

**확인 질문.** A(a)에서 어느 하나의 원공간 집합이 모든 크기 검사를 동시에 통과해야 하는가? A(b)에서는 족의 원소에 따라 평행이동이 달라도 되는가? 그렇다면 이동 개수의 비용을 어느 인자가 부담하는가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-016-S4 -->

## G-016-S4 · 정리 B. 적은 수의 평행이동이 생성하는 부분공간

노드 [RH.2.B](../../skeleton/nodes/RH.2.B.json) · appeal-to-input · statement-only
*provenance: ai*

**진술.** 허용 자료 D에서 X는 분기 원공간, d는 표적 차원, b는 가중치 척도라 하자. d>0이며 선택된 군의 유한 부분집합 t가 존재하여 |t|·dim(X)≤5d·log(1+2b²)이고 동시에 s∈t에 대한 정규화 사상 Bₛ의 치역들의 합은 차원이 (1−4/b²)d 이상이다.
*provenance: ai*

**입력으로 쓰는 범위.** B에서 같은 t에 대한 생성공간 차원의 하계와 |t|에 분기 원공간 차원을 곱한 값의 상계를 받는다. New.star_inequality는 grh/src/New/Reduction/MainInequality.lean:91–94에서 표적 차원의 양수성과 이 두 조건을 함께 꺼낸다. 같은 t로 104–113행에서 기저를 고르고 120–129행에서 지수를 제한한다.
*provenance: ai*

`New.Data.enough_forms` · [grh/src/New/Reduction/ShortAndEnough.lean:448–452](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L448-L452)
*provenance: ai*

```lean
theorem enough_forms :
    0 < D.targetDim ∧
    ∃ t : Finset D.chosenGL,
      #t * finrank ℂ D.ramifiedSourceForms ≤ 5 * D.targetDim * log (1 + 2 * D.b ^ 2) ∧
      (1 - 4 / D.b ^ 2) * D.targetDim ≤ finrank ℂ ↥(⨆ s ∈ t, (D.normalizedPoincare s).range)
```

**확인 질문.** B의 양수 조건, 개수 상계, 차원 하계를 써 보라. 어느 두 부등식이 같은 유한 집합 t에서 성립해야 하는가? 서로 다른 두 집합에서 각각만 성립한다면, 나중에 선택한 벡터족에 관한 어떤 추정이 정당화되지 않는가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-016-S5 -->

## G-016-S5 · 평행이동한 상에서 독립족 고르기

노드 [RH.2.1](../../skeleton/nodes/RH.2.1.json) · assembly · drafted
*provenance: ai*

**진술.** 허용 자료 D에서 X는 분기 원공간, d는 표적 차원, b는 가중치 척도다. A(a)의 짧은 정수 벡터 집합 S가 X를 생성한다. B가 주는 유한 집합 t의 각 평행이동에 의한 S의 상들을 합치면 그 안에서 (1−4/b²)d ≤ n ≤ d인 독립 벡터 n개를 고를 수 있다. (`New.star_inequality`, `grh/src/New/Reduction/MainInequality.lean:89–113`)
*provenance: ai*

**증명 개요.** 선형사상으로 보낸 S의 상이 생성하는 공간은 각 사상의 치역이다. 따라서 상들의 합집합이 생성하는 공간은 치역들의 합이다. 그 합집합에서 기저를 택하면 B의 차원 하계가 곧 기저의 크기에 대한 하계가 된다. 표적 공간 안에서 독립이므로 n ≤ d이다. (`New.star_inequality`, `grh/src/New/Reduction/MainInequality.lean:89–113`)
*provenance: ai*

`New.star_inequality` · [grh/src/New/Reduction/MainInequality.lean:87–88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L88)
*provenance: ai*

```lean
theorem star_inequality {P : Parameters} (D : Data P) :
    D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5
```

**확인 질문.** 짧은 집합의 평행이동 상들을 합친 집합의 생성공간이 B의 치역들의 합과 같음을 보여라. 왜 그 합집합 자체에서 기저를 골라야 하는가? 같은 공간의 임의의 기저가 보존한다고 할 수 없는 원소별 성질은 무엇인가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-016-S6 -->

## G-016-S6 · 정리 C. 긴 정수적 형식의 하계

노드 [RH.2.C](../../skeleton/nodes/RH.2.C.json) · appeal-to-input · statement-only
*provenance: ai*

**진술.** 허용 자료 D에서 표적 차원을 d, 주량을 H, 가중치 척도를 b라 하자. y는 n≥(1−4/b²)d를 만족하는 복소 선형독립인 표적 형식 n개의 족이다. y의 로그 지수가 δ 이하이고 자명한 꼬임에서 올린 족의 그람 행렬식 절댓값이 모든 복소 켤레에서 exp(c) 이하이면, d(H−3fa(log b)⁴)≤c+2δ이다.
*provenance: ai*

**입력으로 쓰는 범위.** New.Data.integral_forms_long(grh/src/New/Determinant/Twist/LongForms.lean:214–217)은 같은 y에 대한 하계 입력이다. New.star_inequality(grh/src/New/Reduction/MainInequality.lean:114–134)에서 공변부피 인수는 n(H−mR+E), 지수 인수는 dI이고, 받아 오는 부등식은 d(H−3E) ≤ n(H−mR+E)+2dI이다. 여기서 E=fa(log b)⁴, I=10log(1+2b²)fa(log b)³이다.
*provenance: ai*

`New.Data.integral_forms_long` · [grh/src/New/Determinant/Twist/LongForms.lean:214–217](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L214-L217)
*provenance: ai*

```lean
theorem integral_forms_long {n : ℕ} {y : Fin n → D.targetForms} {δ c : ℝ}
    (hy : LinearIndependent ℂ y) (hn : (1 - 4 / D.b ^ 2) * D.targetDim ≤ n)
    (hδ : D.targetLattice.IndexLe y δ) (hc : D.targetLattice.CovolumeLe y c) :
    D.targetDim * (D.mainAmount - 3 * (D.f * D.a * D.logB ^ 4)) ≤ c + 2 * δ
```

**확인 질문.** 선택한 독립족 y에 대해 C의 어느 가정은 족의 크기로, 어느 가정은 모든 켤레에서의 아다마르 부등식으로, 어느 가정은 A(b)로 확인하는가? 로그 지수의 두 배는 비교식의 어느 쪽에 들어가는가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

<!-- step G-016-S7 -->

## G-016-S7 · 같은 벡터족의 상·하계에서 주항 소거하기

노드 [RH.2.2](../../skeleton/nodes/RH.2.2.json) · inequality · drafted
*provenance: ai*

**진술.** 자료 D를 고정하고 H를 주량, R을 총나머지, m을 올림 횟수라 하자. 무한 자리 수 f와 긴 차수 a에 대해 E=fa(log b)⁴, I=10 log(1+2b²)·fa(log b)³이다. 고른 n개 벡터의 로그 제곱 공변부피 상계는 n(H−mR+E), 지수 상계는 dI이다(d는 표적 차원). 이로부터 mR ≤ fa(log b)⁵를 얻는다. (`New.star_inequality`, `grh/src/New/Reduction/MainInequality.lean:114–156`)
*provenance: ai*

**증명 개요.** 각 켤레에서 아다마르 부등식을 쓰면 공변부피 상계가 나온다. 지수에는 A(b)와 B의 개수 상계를 쓴다. C를 적용하면 d(H−3E) ≤ n(H−mR+E)+2dI이다. H+E ≥ 0과 n ≤ d로부터 n·mR ≤ d(4E+2I)가 따른다. 척도 조건 4/b² ≤ 1/2로 0 < d ≤ 2n이다. 오차의 절댓값을 취한 뒤 |2(4E+2I)| ≤ fa(log b)⁵를 대입하고 n으로 나눈다. R의 부호는 가정하지 않는다. (`New.star_inequality`, `grh/src/New/Reduction/MainInequality.lean:114–156`)
*provenance: ai*

`New.star_inequality` · [grh/src/New/Reduction/MainInequality.lean:87–88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L88)
*provenance: ai*

```lean
theorem star_inequality {P : Parameters} (D : Data P) :
    D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5
```

**확인 질문.** C의 비교식에서 n·mR ≤ d(4E+2I)를 유도하되 n을 d로 바꾸려면 어느 항의 부호를 알아야 하는지 써라. B와 척도 조건으로 n>0을 유도하라. 오차의 절댓값 추정은 R이 음수일 때에도 마지막 나눗셈을 어떻게 정당화하는가?
*provenance: ai*

| 판정 · 소유자 | time_minutes · 소유자 |
|---|---|
|  |  |

<!-- /step -->

## 판정의 범위

각 긍정 판정은 해당 단계의 진술·논증과 지정된 G 선언 사이의 대응에 한정된다. 입력 정리의 증명과 다른 노드의 판정은 별도로 기록한다. 소유자는 M1 통과 후 [판정 양식](VERDICTS.md)에 판정과 실제 읽은 시간을 적는다.
*provenance: ai*
