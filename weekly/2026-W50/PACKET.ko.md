# 2026-W50 · 한쪽에서 얻은 상계로 영점 없는 반평면 찾기

**소유자용 초안 · 2026년 12월 7–13일 · 예상 3시간.** 대상 G의 읽기용 판 `grh/`, 커밋 `72fead102f663d5c7a407964a13dc0cf9d977207`. Claude의 패킷 검토를 기다리는 초안이다.

## 이번 주에 읽을 내용

가중 소수합의 오차를 충분히 큰 곳에서 위로 제한하면, 주어진 반평면에서 디리클레 L-함수의 영점을 어떻게 배제할 수 있는지 읽는다. 이차 비틀기를 택하여 유수 식에서 빼는 항을 먼저 없애고, Landau 보조정리와 음이 아닌 영점 차수의 합을 차례로 적용하는 과정을 추적한다.

**전체 논증에서의 위치.** 공개 정리들은 `New.grh`를 직접 쓰거나 반사를 거쳐 쓴다. `New.grh`의 반평면 논증에서는 중간값 $\beta$를 고르고 더 큰 법에서 상계를 구한 다음, 유도된 문자에 `New.LFunction_ne_zero_of_primeRemainder_le`를 적용한 뒤 원래 문자로 돌아온다. 이번 주에는 그 판정법의 내부를 읽는다. [대상 G의 지도](../../targets/G/MAP.md) · [Main.lean:4–22](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L4-L22) · [OneSidedBound.lean:239–246](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L239-L246) · [OneSidedBound.lean:255–267](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L255-L267)

## 이번 주에 전제로 쓰는 결과

아래의 수학 설명과 질문은 연결된 선언을 따라 읽기 위한 비형식적 풀이이다. 확인할 정리의 정확한 Lean 진술은 S3에 있다. $R_{d,q}=$ `New.primeRemainder d q`로 쓰고, $\varphi$는 오일러 파이 함수이다.

- **대상 G의 가정.** 합동류에 속하는 각 소수에 대하여 충분히 큰 곳에서의 상계를 가정한다. `New.grh`에서 이 상계를 얻는 과정은 후속 패킷에서 읽는다. [Criterion.lean:37–42](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L37-L42) · [OneSidedBound.lean:255–264](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L255-L264)
- **대상 G의 New 입력(W51 예정).** `New.isPolar_primeRemainder`는 S2의 차수 차로 유수를 나타내는 변환을 준다. 그 근원이 되는 급수 항등식도 S2에 함께 실었다. 두 명제의 가정과 정확한 진술은 S2에서 볼 수 있다. [PrimeError.lean:263–266](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L263-L266) · [PrimeError.lean:405–418](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L405-L418)
- **대상 G의 Lib 입력.** `New.IsPolar E r`는 가측성, 양의 실수축에서의 지수 성장 상계, $\Re s>2$에서 변환과 일치하는 유리형 함수를 요구한다. $\Re\rho>0$에서는 이 함수에 $s-\rho$를 곱하고 $\rho$를 뺀 근방에서 극한을 취한 값이 $r(\rho)$이다. [EntireLFunction.lean:76–85](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L76-L85)
- **대상 G의 Lib 입력.** `New.quadTwist_apply`는 정수에서 비튼 문자의 값을 원래 문자와 르장드르 기호의 곱으로 나타낸다. 가역인 합동류에 속한 모든 소수가 법 8로 7이고 주어진 법과 서로소라고 하자. $\beta>1/2$이면 `New.exists_entireL_quadTwist_ne_zero`는 S4에서 모든 문자에 공통으로 쓸 소수와 높이 범위에서의 비소멸을 준다. [EntireLFunction.lean:39–46](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L39-L46) · [QuadraticTwist.lean:796–800](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean#L796-L800)
- **대상 G의 Lib 입력.** `New.analyticOrderNatAt_entireL_eq_zero_iff`에 따르면 차수가 0인 것과 함수값이 0이 아닌 것은 동치이다. `New.entireL_ne_zero`는 $\Re s\ge1$에서 비소멸을 준다. `New.IsPolar.landau`는 $\beta>0$, 그 오른쪽 실수점에서 유수의 실수부가 음이 아니라는 조건, $E$의 궁극적 상계로부터 $\Re\rho>\beta$인 곳에서 $r(\rho)=0$을 준다. [EntireLFunction.lean:130–138](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L130-L138) · [EntireLFunction.lean:172–175](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L172-L175) · [Landau.lean:217–220](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Landau.lean#L217-L220)
- **증명에 쓰이는 Mathlib 성질.** 자연수를 법 $q$로 보낸 값이 같으면 두 수는 합동이고, 서로소 조건은 가역성을 준다. $v$가 무한대로 가면 지수함수도 무한대로 가며, $e^v$의 실수 거듭제곱은 지수가 $(\beta-1)v$인 지수함수로 바뀐다. 자연수의 유한합이 0이면 각 항이 0이다. 각각의 사용 위치는 [Criterion.lean:47–55](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L47-L55), [Criterion.lean:75–77](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L75-L77), [Criterion.lean:81–84](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L81-L84)이다.

배경 개념은 디리클레 문자, 로그 미분, 영점의 차수, 유수, 라플라스 변환의 단측 상계이다.

<!-- step G-002-S1 -->

### G-002-S1 · 오차항을 정의하는 네 함수

*definition-unfolding* · 소수 $d$와 양의 정수 $q$에 대해 $n\equiv1\pmod q$이면 $\lambda(n)=\Lambda(n)(1-(n/d))$이고 다른 합동류에서는 0이다. $x\ge1$일 때 `New.lambdaKSum`의 $r=0$인 합에서 $r=1$인 합을 빼면 $\sum_{1\le n\le x}\lambda(n)(1/n-1/x)$가 된다. `New.primeRemainder`에서 빼는 상수는 $G_q=$ `New.logDerivMean d q`의 $\Re G_q(1)$이다. $G_q$의 분자에서는 각 문자의 비튼 함수와 원래 함수의 로그 미분의 차를 모두 더한 뒤 1을 뺀다.

**확인 질문.** 유한합에 $r=0,1$을 대입하라. 두 가중치 $1/n$, $1/x$, 로그항의 부호, $1$에서 취한 실수부가 위 오차항과 일치하는가?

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

**근거.** [PrimeError.lean:39–50](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L39-L50)

<!-- /step -->

<!-- step G-002-S2 -->

### G-002-S2 · 소수합에서 넘겨받는 두 명제

*appeal-to-input* · $d$가 $q$와 서로소인 홀수 소수이면 $\Re s>1$에서 가중치의 디리클레 급수는 $s/(\varphi(q)(s-1))+G_q(s)$이다. $d\equiv7\pmod8$이고 $d$와 $q$가 서로소이면 `New.isPolar_primeRemainder`는 $E(v)=R_{d,q}(e^v)$의 변환에 대한 유수를 준다. 분자에서 각 항은 원래 함수의 영점 차수에서 비튼 함수의 영점 차수를 $\mathbb C$ 안에서 뺀 값이다. 판정법이 직접 호출하는 것은 두 번째 명제다. 두 입력의 증명은 소수합 오차를 다루는 다음 패킷의 읽기 범위다.

**확인 질문.** 두 선언의 가정을 대조하라. 유수의 분모가 $\varphi(q)s(1-s)$인가? Lean에서 0으로 나눌 때의 정의에 따르면 $s=1$에서 식의 값은 얼마인가?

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

**근거.** [PrimeError.lean:405–418](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L405-L418)

<!-- /step -->

<!-- step G-002-S3 -->

### G-002-S3 · 판정법의 양화 순서

*definition-unfolding* · $8$의 배수인 양의 정수 $q_0$, $q_0$와 서로소이고 $d_0\equiv7\pmod8$인 자연수 $d_0$, 실수 $\beta>1/2$를 고정한다. $d\equiv d_0\pmod{q_0}$인 각 소수 $d$에 대하여 충분히 큰 모든 실수 $x$에서 $R_{d,q_0}(x)\le x^{\beta-1}$라고 가정한다. 그러면 법 $q_0$의 모든 문자 $\psi$와 $\Re\rho>\beta$, $\rho\ne1$인 모든 $\rho$에서 $L(\rho,\psi)\ne0$이다. 아래는 증명 시작 기호를 포함한 Lean 선언의 머리 부분이다.

**확인 질문.** $x$의 하한이 $d$에 의존해도 되는 이유는 양화 순서의 어디에 드러나는가? 원시 문자 조건, 오차항의 하계, 실수 영점에 대한 사전 가정이 들어 있는가?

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

### G-002-S4 · 한 소수로 모든 문자를 동시에 비틀기

*appeal-to-input* · $\mathbb Z/q_0\mathbb Z$에서 나머지가 같으면 두 자연수는 법 $q_0$로 합동이다. $8\mid q_0$이므로 이 합동류에 속하는 소수들은 모두 법 8로 7이고 $q_0$와 서로소이다. 비틀기에 관한 입력을 $H=|\Im\rho|$로 적용하면, $\Re s\ge\beta$, $|\Im s|\le H$ 전체에서 모든 문자의 비튼 정칙함수를 동시에 영이 아니게 하는 소수 $d$ 하나를 얻는다.

**확인 질문.** 서로소 조건이 가역원 조건을 주는가? $\exists d$의 위치를 두 전칭 양화사와 비교하고 경계를 포함하는 두 부등호를 확인하라.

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

**근거.** [QuadraticTwist.lean:796–800](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean#L796-L800)

<!-- /step -->

<!-- step G-002-S5 -->

### G-002-S5 · 띠 안에서 유수의 식 정리

*computation* · 법 $q_0$의 모든 문자의 원래 정칙함수에 대해 자연숫값 영점 차수를 더한 값을 $n(s)$라 두자. 정해진 높이 범위 안에서 $\Re s>\beta$이면 비튼 함수가 영이 아니므로 차수가 모두 0이다. 유수 공식에 대입하면 $r(s)=n(s)/(\varphi(q_0)s(1-s))$가 남는다. 이 정리에는 허수부의 범위가 쓰인다.

**확인 질문.** 실수부에 대한 엄격한 부등호로 비틀기 입력의 약한 부등호를 얻을 수 있는가? 유수 공식에서 차를 취하는 순서와 $n$의 정의를 비교하라.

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

**근거.** [EntireLFunction.lean:172–175](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L172-L175)

<!-- /step -->

<!-- step G-002-S6 -->

### G-002-S6 · 실수축에서 유수의 부호

*case-split* · 실수 $x>\beta$에서는 허수부가 0이다. $x\le1$이면 $x$와 $1-x$가 모두 음이 아니며 분자는 자연수의 합이다. $x\ge1$이면 `New.entireL_ne_zero`에 따라 모든 차수가 0이므로 $r(x)=0$이다. $x=1$에서 Lean의 나눗셈 정의에 따른 몫은 0이다.

**확인 질문.** 첫 분기에서 $x=1$일 때 음이 아님만으로 충분한 이유는 무엇인가? $x>1$에서는 두 번째 분기가 음수인 분모의 부호 문제를 어떻게 처리하는가?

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

**근거.** [EntireLFunction.lean:130–138](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L130-L138)

<!-- /step -->

<!-- step G-002-S7 -->

### G-002-S7 · 단측 Landau 보조정리 적용

*appeal-to-input* · $x=e^v$로 둔다. $v\to+\infty$에서 선택한 $d$의 가정은 충분히 큰 $v$에 대해 $E(v)\le e^{(\beta-1)v}$를 준다. $\beta>0$이므로 유수에 대한 입력, 실수축의 부호, 방금 얻은 상계를 `New.IsPolar.landau`에 적용하여 $r(\rho)=0$을 얻는다.

**확인 질문.** `h_polar.landau` 다음의 인자 네 개를 보조정리의 가정에 하나씩 대응시켜라. $\Re\rho>\beta$라는 엄격한 부등호는 어디에서 쓰이는가?

[Criterion.lean:75–78](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L75-L78)

```lean
  have h_exp : ∀ᶠ v : ℝ in atTop, primeRemainder d q₀ v.exp ≤ Real.exp ((β - 1) * v) := by
    filter_upwards [tendsto_exp_atTop.eventually (h_bound d (h_mod d hd))] with v hv
    rwa [mul_comm, exp_mul]
  have h_landau : r ρ = 0 := h_polar.landau (by linarith) h_nonneg h_exp hρ_re
```

**근거.** [Landau.lean:217–220](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Landau.lean#L217-L220)

<!-- /step -->

<!-- step G-002-S8 -->

### G-002-S8 · 차수의 합에서 주어진 문자로

*assembly* · $|\Im\rho|$가 허용된 높이의 경계값이므로 $\rho$에서도 유수 공식을 쓸 수 있다. $q_0>0$, $\Re\rho>\beta>0$, $\rho\ne1$이므로 분모의 각 인자는 0이 아니다. 자연수인 영점 차수들의 합이 0이면 $\psi$의 차수도 0이다. 차수에 관한 보조정리로부터 $\mathrm{entireL}(\psi)(\rho)\ne0$을 얻는다.

**확인 질문.** `le_rfl`은 높이 조건을 어떻게 충족하는가? 합의 각 항이 부호를 갖는 정수여도 개별 항의 소멸을 유도할 수 있는가?

[Criterion.lean:79–84](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L79-L84)

```lean
  have hρ_ne_zero : ρ ≠ 0 := ne_zero_of_re_pos (by linarith)
  rw [hr ρ hρ_re le_rfl] at h_landau
  have h_count : n ρ = 0 := by
    simpa [hρ_ne_zero, sub_ne_zero.2 hρ_ne.symm, NeZero.ne] using h_landau
  have h_entire : entireL ψ ρ ≠ 0 := (analyticOrderNatAt_entireL_eq_zero_iff ψ ρ).1
    (Finset.sum_eq_zero_iff.1 h_count ψ (Finset.mem_univ ψ))
```

**근거.** [EntireLFunction.lean:172–175](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/EntireLFunction.lean#L172-L175)

<!-- /step -->

<!-- step G-002-S9 -->

### G-002-S9 · 주문자의 극을 제거한 함수에서 원래 함수로

*case-split* · `New.entireL`의 정의를 편다. $\psi=1$이면 $\rho\ne1$이므로 $1$에서 바꾼 값은 영향을 주지 않는다. 이 점에서 함수값은 $(\rho-1)L(\rho,\psi)$이다. 곱이 0이 아니므로 두 번째 인자도 0이 아니다. $\psi\ne1$이면 정칙함수의 값이 곧 $L(\rho,\psi)$이다.

**확인 질문.** $\rho\ne1$은 어느 식을 고쳐 쓰는 데 필요한가? 주문자 분기의 결론과 `exact h_entire`로 끝나는 분기의 결론을 대조하라.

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

## 이 패킷에서 확인할 수 있는 범위

긍정적 판정이 내려진다면, 명시된 상계와 해석적 입력으로부터 주어진 $\rho$에서의 비소멸을 얻는 조건부 추론이 그 범위이다. 상계를 만드는 증명, 가져다 쓴 각 해석적 결과의 증명, `New.grh`에서 임의의 법으로 돌아가는 추론은 별도로 읽는다. 각 단계에 대한 본인의 판정은 [소유자 양식](VERDICTS.md)에 적는다.
