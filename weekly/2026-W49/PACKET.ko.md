# 2026-W49 · 다섯 정리는 정확히 무엇을 말하는가?

**소유자 읽기용 초안 · 2026년 11월 30일–12월 6일 · 예상 3시간.** 검증 대상은 G의 읽기용 판 `grh/`, 커밋 `72fead102f663d5c7a407964a13dc0cf9d977207`이다. Mathlib은 `56a005855ea17e0b0958f73ec801ae140b0a1679`에 고정한다. Claude의 패킷 검토는 대기 중이다.

## 이번 주에 읽을 내용

다섯 공개 정리를 제타 함수와 디리클레 $L$함수의 영점에 관한 명제로 풀어 읽는다. 임계선 오른쪽에서 비소멸을 가정하면 반사를 통해 명시된 결론이 어떻게 따라오는지 추적한다.

**전체 논증에서의 위치.** Main의 공개 정리에서 반사 보조정리 두 개를 거쳐 공통 입력 `New.grh`까지 거슬러 올라간다. 이후 [대상 G의 지도](../../targets/G/MAP.md)는 한쪽 부등식 판정법, 소수합의 오차항, 주부등식, 정리 A–C와 비틀림 항등식으로 이어진다. [G · INDEX:15–23](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md#L15-L23)

**이번 주의 입력과 표기.** 각 단계의 수학적 산문은 비형식적 해설이다. 정확한 진술은 링크한 Lean 원문에서 확인한다. 반평면 비소멸 정리 `New.grh`(S3, S6), 유도 지표·오일러 인자·영점 대칭에 관한 G의 Lib 결과(S5, S9), 각 단계에서 인용하는 Mathlib의 정의와 결과를 입력으로 사용한다. S1–S7은 진술과 입력을, S8–S13은 두 조건부 증명을, S14는 판본 차이를 다룬다. 배경 주제는 해석적 연속, 단순극과 유수, 디리클레 지표와 도체이다.

<!-- step G-001-S1 -->

### G-001-S1 · RH는 어떤 영점에 관한 명제인가?

*정의 풀기* · 복소수 $s$에 대해 $\zeta(s)=0$이고, 모든 자연수 $n$에 대해 $s\ne-2(n+1)$이며, $s\ne1$이라고 가정한다. 결론은 $\Re s=1/2$이다. `RiemannZetaZerosOnLine`의 가정을 Mathlib의 `RiemannHypothesis`와 대조한다. 음의 짝수가 실제 영점이라는 사실은 `riemannZeta_neg_two_mul_nat_add_one`에 있다.

**직접 확인할 질문.** 두 명제가 고전적 RH의 예외와 결론을 똑같이 담는가? 음의 짝수를 제외하는 조건만으로 0도 제외되는가? S11에서 따로 확인할 점은 무엇인가?

[Statements 3–4](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L3-L4)

```lean
def RiemannZetaZerosOnLine : Prop :=
  ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2
```

[RiemannZeta 185–186](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L185-L186)

```lean
def RiemannHypothesis : Prop :=
  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2
```

**관련 원문** [RiemannZeta 173–174](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L173-L174)

<!-- /step -->

<!-- step G-001-S2 -->

### G-001-S2 · 해석적 연속으로 얻은 제타 함수

*입력 적용* · Mathlib은 매개변수 0에서의 짝수 Hurwitz 제타 함수로 `riemannZeta`를 정의한다. 지표를 1만큼 옮긴 급수는 $\Re s>1$에서 $\sum_{n\ge1}n^{-s}$이다. `analyticOn_riemannZeta`는 1 이외에서의 해석성을, `riemannZeta_residue_one`은 뚫린 근방에서의 극한 $(s-1)\zeta(s)\to1$을 준다. Lean 함수는 1에서도 값을 가지며, 그 값은 오일러 상수 $\gamma$를 사용한 $(\gamma-\log(4\pi))/2\ne0$이다.

**직접 확인할 질문.** 급수 표현에 필요한 가정은 무엇인가? 1을 빼도 고전적 영점을 놓치지 않는 이유와, Mathlib이 지정한 1에서의 값이 갖는 성질을 각각 확인했는가?

[RiemannZeta 214–215](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L214-L215)

```lean
theorem zeta_eq_tsum_one_div_nat_add_one_cpow {s : ℂ} (hs : 1 < re s) :
    riemannZeta s = ∑' n : ℕ, 1 / (n + 1 : ℂ) ^ s := by
```

**관련 원문** [RiemannZeta 121](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L121) · [RiemannZeta 146–148](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L146-L148) · [RiemannZeta 242–243](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L242-L243) · [ZetaAsymp 418–420](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/Harmonic/ZetaAsymp.lean#L418-L420) · [ZetaAsymp 442–443](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/Harmonic/ZetaAsymp.lean#L442-L443)

<!-- /step -->

<!-- step G-001-S3 -->

### G-001-S3 · 반평면 명제의 양화사

*정의 풀기* · 각 $N\ge1$과 법 $N$의 모든 지표 $\chi$에 대해, $\Re s>1/2$이고 $\chi\ne1\lor s\ne1$이면 $L(\chi,s)\ne0$이라는 명제다. 여기서 $1$은 주지표다. Mathlib의 `LFunction`은 Hurwitz 제타 함수의 유한합에 $N^{-s}$를 곱한 함수다. $\Re s>1$에서 디리클레 급수와 같고 $s\ne1\lor\chi\ne1$이면 복소미분 가능하다. 주지표의 경우에도 정의식은 1에서 복소숫값을 부여한다. 고전적 극점의 유수는 $\prod_{p\mid N}(1-1/p)$이며 이 지표와 점의 조합은 명제에서 제외된다.

**직접 확인할 질문.** 논리합은 1에서의 비주지표와 1 이외에서의 주지표를 모두 포함하는가? 비원시 지표까지 포함한다는 점을 어느 양화사에서 읽을 수 있는가?

[Statements 6–8](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L6-L8)

```lean
def DirichletLNonvanishingRightOfHalf : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0
```

**관련 원문** [DirichletContinuation 59–60](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L59-L60) · [ZMod 85–86](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/ZMod.lean#L85-L86) · [DirichletContinuation 74–76](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L74-L76) · [DirichletContinuation 91–93](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L91-L93) · [DirichletContinuation 179–183](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L179-L183)

<!-- /step -->

<!-- step G-001-S4 -->

### G-001-S4 · 임계 띠에 대한 두 명제

*정의 풀기* · 두 명제 모두 $0<\Re s<1$인 영점을 다룬다. 첫째는 모든 지표에 대해 말하고, 둘째는 지표의 도체가 법과 같다는 `χ.IsPrimitive`를 추가한다. 첫째를 해당 지표에 적용할 때 이 추가 가정을 사용할 필요가 있는지 살펴본다.

**직접 확인할 질문.** 원시 지표로 특수화할 때 띠의 두 엄격부등식이 그대로 남는가? 공개 정리의 어느 인수가 쓰이지 않는가?

[Statements 10–16](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L10-L16)

```lean
def DirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2

def PrimitiveDirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), χ.IsPrimitive →
    ∀ s : ℂ, 0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
```

**관련 원문** [Basic 290–293](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/DirichletCharacter/Basic.lean#L290-L293) · [src/Main 21–22](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L21-L22)

<!-- /step -->

<!-- step G-001-S5 -->

### G-001-S5 · 비원시 지표의 오일러 인자

*입력 적용* · `New.exists_isPrimitive_changeLevel_eq`에 따르면 $\chi$는 $N$의 약수를 법으로 하는 원시 지표 $\psi$에서 유도된다. 주지표의 극점을 제외하면 `LFunction_changeLevel`은 $L(\psi,s)$에 $\prod_{p\mid N}(1-\psi(p)p^{-s})$를 곱한다. G의 Lib 보조정리는 $\Re s\ne0$이면 이 곱이 0이 아님을 말한다. 인자가 사라지면 $\psi(p)=p^s$이고, 켤레와 역원을 비교하면 $p^{\Re s}=p^{-\Re s}$이므로 $\Re s=0$이다.

**직접 확인할 질문.** 이 인자들이 $\Re s>1/2$에서 영점을 바꾸는가? 이를 근거로 S3를 유도 지표까지 포함한 디리클레 GRH의 반평면 형태로 읽을 수 있는가?

[ZeroSymmetry 24–25](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/ZeroSymmetry.lean#L24-L25)

```lean
lemma New.prod_euler_factor_ne_zero {M : ℕ} {s : ℂ} (h_re : s.re ≠ 0) :
    ∏ p ∈ M.primeFactors, (1 - χ p * (p : ℂ) ^ (-s)) ≠ 0 := by
```

**관련 원문** [ZeroSymmetry 26–38](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/ZeroSymmetry.lean#L26-L38) · [ZeroSymmetry 40–46](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/ZeroSymmetry.lean#L40-L46) · [DirichletContinuation 149–152](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L149-L152)

<!-- /step -->

<!-- step G-001-S6 -->

### G-001-S6 · 다섯 공개 정리와 각각의 입력

*조립* · 첫 두 정리는 Mathlib의 RH와 이를 풀어 쓴 제타 명제를 제시한다. 셋째는 모든 지표에 대한 반평면 명제이고, 넷째는 이를 반사해 얻은 임계 띠의 결론이다. 다섯째는 넷째를 원시 지표로 제한한다. 여기서 받아들이는 상위 입력의 진술은 정확히 `New.grh : DirichletLNonvanishingRightOfHalf`이다.

**직접 확인할 질문.** 다섯 정리의 유형을 S1·S3·S4의 정의와 짝짓고, 각각에서 `New.grh`가 어디에 들어가는지 추적할 수 있는가?

[src/Main 5](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L5)

```lean
theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh
```

[src/Main 8](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L8)

```lean
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := riemannHypothesis
```

[src/Main 13](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L13)

```lean
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf := New.grh
```

[src/Main 17](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L17)

```lean
theorem LFunction_eq_zero_re : DirichletLZerosOnLine := New.zeros_on_line New.grh
```

[src/Main 21–22](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L21-L22)

```lean
theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine :=
  fun N _ χ _ ↦ LFunction_eq_zero_re N χ
```

**관련 원문** [OneSidedBound 237–239](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L237-L239)

<!-- /step -->

<!-- step G-001-S7 -->

### G-001-S7 · Comparator의 비교 대상을 읽기

*조립* · `Challenge`는 `Statements`를 불러오고 다섯 정리의 증명 자리를 비워 둔다. 설정은 `Challenge`와 `Main`, 다섯 이름, 빈 추가 정의 목록, 허용 공리 세 개와 nanoda 옵션을 지정한다. 허용 공리 목록은 비교 시 적용할 조건이다. 실제 실행 결과는 별도의 기록에서 확인해야 한다.

**직접 확인할 질문.** Challenge의 다섯 유형이 공개 정리와 일치하는가? 설정과 실제 검사 결과를 어떻게 구분하는가?

[Challenge 7–8](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/Challenge.lean#L7-L8)

```lean
theorem riemannHypothesis : RiemannHypothesis := by
  sorry
```

**관련 원문** [Challenge 1–5](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/Challenge.lean#L1-L5) · [Challenge 10–20](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/Challenge.lean#L10-L20) · [comparator.json 1–18](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/comparator.json#L1-L18)

<!-- /step -->

<!-- step G-001-S8 -->

### G-001-S8 · 반사를 적용하기 전에 끝점 제외하기

*경우 나누기* · `New.zeros_on_line`의 절 변수 $h$는 반평면 가정이다. 임계 띠 내부의 영점 하나와 그 지표를 잡는다. 위쪽 부등식에서 $s\ne1$을 얻고 아래쪽 부등식에서 $s\ne0$, 따라서 $1-s\ne1$을 얻는다. 아래쪽 부등식은 $\Re s\ne0$도 준다.

**직접 확인할 질문.** `h_pos`와 `h_lt`가 각각 어느 끝점을 제외하는가? 주지표에서도 양쪽 조건을 사용할 수 있는 이유는 무엇인가?

[New/Main 28–31](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L28-L31)

```lean
lemma New.zeros_on_line : DirichletLZerosOnLine := by
  intro N _ χ s h_pos h_lt h_zero
  have hs0 : 1 - s ≠ 1 := by aesop
  have hs1 : s ≠ 1 := by aesop
```

**관련 원문** [New/Main 21–23](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L21-L23) · [Statements 10–12](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L10-L12)

<!-- /step -->

<!-- step G-001-S9 -->

### G-001-S9 · 디리클레 영점의 반사

*입력 적용* · 실수 자리의 감마 인자는 $\Gamma_{\mathbb R}(s)=\pi^{-s/2}\Gamma(s/2)$이다. 짝지표에서는 인수가 $s$이고 다른 경우에는 $s+1$이다. 지금은 두 인수 모두 실수부가 양수다. 원시 지표의 함수방정식 `IsPrimitive.completedLFunction_one_sub`는 $\chi$와 $\chi^{-1}$의 완비 $L$함수를 연결한다. Lib의 대칭 보조정리는 임의의 지표에서 $L(\chi,s)=0$, $\Re s\ne0$, $s\ne1$이면 감마 인자가 0이거나 $L(\chi^{-1},1-s)=0$이라고 말한다. 감마 인자의 비소멸로 첫 경우를 배제한다.

**직접 확인할 질문.** `resolve_left`가 배제하는 것은 정확히 감마 인자의 소멸인가? Lib 보조정리의 세 가정, 반사점, 역지표를 대조했는가?

[New/Main 34–37](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L34-L37)

```lean
  have h_gamma : χ.gammaFactor s ≠ 0 := by
    grind [gammaFactor, Gammaℝ_ne_zero_of_re_pos, add_re, one_re]
  have h_zero' : LFunction χ⁻¹ (1 - s) = 0 :=
    (gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero χ s h_pos.ne' hs1 h_zero).resolve_left h_gamma
```

**관련 원문** [DirichletContinuation 206–207](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L206-L207) · [Deligne 46](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Analysis/SpecialFunctions/Gamma/Deligne.lean#L46) · [Deligne 69–74](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Analysis/SpecialFunctions/Gamma/Deligne.lean#L69-L74) · [DirichletContinuation 283–284](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L283-L284) · [ZeroSymmetry 61–65](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/ZeroSymmetry.lean#L61-L65)

<!-- /step -->

<!-- step G-001-S10 -->

### G-001-S10 · 띠 안에서 실수부 결정하기

*부등식* · $\Re s>1/2$이면 $(\chi,s)$에 $h$를 적용해 처음 영점과 모순을 얻는다. $(\chi^{-1},1-s)$에도 $h$를 적용하면 $1-\Re s$에 대해서도 같은 상계를 얻는다. 따라서 $\Re s\le1/2$와 $1-\Re s\le1/2$가 동시에 성립해 등호가 따른다.

**직접 확인할 질문.** $h$를 두 번 적용할 때 각각 극점 예외 조건을 어디서 확보하는가? `sub_re`로 다시 쓰면 둘째 상계에서 어떻게 $\Re s$의 하계가 나오는가?

[New/Main 39–42](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L39-L42)

```lean
  have h_le : s.re ≤ 1 / 2 := le_of_not_gt fun hlt ↦ h N χ s hlt (.inr hs1) h_zero
  have h_le' : (1 - s).re ≤ 1 / 2 := le_of_not_gt fun hlt ↦ h N χ⁻¹ (1 - s) hlt (.inr hs0) h_zero'
  rw [sub_re, one_re] at h_le'
  linarith
```

**관련 원문** [New/Main 29–31](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L29-L31)

<!-- /step -->

<!-- step G-001-S11 -->

### G-001-S11 · 제타의 경우 감마 인자의 모든 극점 제외하기

*경우 나누기* · `New.zeta_zeros_on_line`은 S1의 가정을 만족하는 제타 영점에서 출발한다. $\zeta(0)=-1/2$이므로 $s\ne0$이다. Mathlib에서 $\Gamma_{\mathbb R}(s)=0$인 점은 정확히 $s=-2n$ ($n\ge0$)으로, 고전적 감마 인자의 극점이다. $n=0$이면 $s\ne0$과 모순이고 $n=m+1$이면 자명한 영점을 배제한 가정과 모순이다.

**직접 확인할 질문.** 처음부터 영점이 임계 띠에 있다고 가정하지 않고도 이 분기로 0과 모든 음의 짝수를 빠짐없이 다루는가?

[New/Main 47–53](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L47-L53)

```lean
lemma New.zeta_zeros_on_line : RiemannZetaZerosOnLine := by
  intro s h_zero h_nontriv hs1
  have hs0 : s ≠ 0 := by grind [riemannZeta_zero]
  -- The poles of `Gammaℝ` are `0, -2, -4, …`, all excluded.
  have h_gamma : Gammaℝ s ≠ 0 := by
    intro h_pole
    obtain ⟨_ | n, rfl⟩ := Gammaℝ_eq_zero_iff.1 h_pole <;> grind
```

**관련 원문** [RiemannZeta 151–152](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L151-L152) · [Deligne 76–77](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Analysis/SpecialFunctions/Gamma/Deligne.lean#L76-L77)

<!-- /step -->

<!-- step G-001-S12 -->

### G-001-S12 · 완비 제타 함수를 거쳐 반사하기

*입력 적용* · Mathlib의 `completedRiemannZeta`를 $\Lambda$라 쓰자. $s\ne0$에서 $\zeta(s)=\Lambda(s)/\Gamma_{\mathbb R}(s)$이다. S11에 의해 분모가 0이 아니므로 $\Lambda(s)=0$이다. 함수방정식 $\Lambda(1-s)=\Lambda(s)$과 $1-s\ne0$을 사용해 $1-s$에도 몫 공식을 적용하면 $\zeta(1-s)=0$이다.

**직접 확인할 질문.** 첫 추론에서는 왜 분모의 비소멸이 필요한가? 돌아오는 방향에서는 분모의 값과 관계없이 왜 `zero_div`이면 충분한가?

[New/Main 55–59](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L55-L59)

```lean
  have h_completed : completedRiemannZeta s = 0 := by
    simpa [riemannZeta_def_of_ne_zero hs0, h_gamma] using h_zero
  have h_zero' : riemannZeta (1 - s) = 0 := by
    simp [riemannZeta_def_of_ne_zero (sub_ne_zero.2 hs1.symm), completedRiemannZeta_one_sub,
      h_completed]
```

**관련 원문** [RiemannZeta 68](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L68) · [RiemannZeta 154–156](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L154-L156) · [RiemannZeta 106–108](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L106-L108)

<!-- /step -->

<!-- step G-001-S13 -->

### G-001-S13 · 법 1의 지표를 두 번 적용하기

*부등식* · 법 1의 유일한 지표에 대해 `LFunction_modOne_eq`가 그 $L$함수를 $\zeta$와 동일시한다. 따라서 $z\ne1$인 영점에 $h$를 특수화하면 $\Re z\le1/2$이다. $s$와 $1-s$에 이를 각각 적용한다. 둘째 적용에서 극점이 제외되는 근거는 $s\ne0$이다. 두 부등식을 합치면 $\Re s=1/2$이다.

**직접 확인할 질문.** 각 점에서 어느 앞선 사실이 극점 예외를 처리하는가? 두 부등식에서 얻은 결론이 첫 공개 정리의 Mathlib RH와 어디서 연결되는가?

[New/Main 61–65](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean#L61-L65)

```lean
  have h_le (z : ℂ) (hz1 : z ≠ 1) (hz : riemannZeta z = 0) : z.re ≤ 1 / 2 :=
    le_of_not_gt fun hlt ↦ h 1 1 z hlt (.inr hz1) (by simpa using hz)
  have h_upper : s.re ≤ 1 / 2 := h_le s hs1 h_zero
  have h_lower : 1 - s.re ≤ 1 / 2 := by simpa using h_le (1 - s) (by simpa using hs0) h_zero'
  linarith
```

**관련 원문** [DirichletContinuation 66–68](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L66-L68) · [src/Main 5](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L5) · [Statements 3–4](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L3-L4)

<!-- /step -->

<!-- step G-001-S14 -->

### G-001-S14 · 두 판본의 진술 비교

*조립* · G의 `Statements.lean`에 있는 네 정의와 다섯 정리의 유형을 O의 대응 항목과 대조한다. 유형을 비교할 때만 증명 본문을 떼어 낸다. [기계 대조표](comparison.md)에서 O에서 G로의 변화와 두 Mathlib 커밋 간 선언별 차이를 확인한다. 기계 비교 결과 두 진술 파일과 다섯 정리의 머리부는 같고 다섯 증명항은 모두 다르다. 선택한 Mathlib 선언 31개에서 정의 본문과 정리 유형은 같다. 증명 본문이 달라진 것은 `riemannZeta_zero`와 `DirichletCharacter.LFunction_changeLevel` 두 개다.

**직접 확인할 질문.** 원문 차이에서 RH, 극점에서의 값, 감마 인자에 대한 대응을 실제로 확인할 수 있는가? 선언 문구와 줄 번호, 증명 본문에 생긴 차이를 구분했는가?

[src/Main 8](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L8)

```lean
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := riemannHypothesis
```

**관련 원문** [O Statements 3–16](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L3-L16) · [O Main 4–12](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4-L12) · [Statements 3–16](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L3-L16) · [O RiemannZeta 185–186](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L185-L186) · [RiemannZeta 185–186](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L185-L186)

<!-- /step -->

## 이 범위를 확인하면 알 수 있는 것

이 단계들을 직접 확인하면 다섯 정리의 진술, 예외가 되는 점, 명시한 입력에서 결론까지의 유도를 점검한 셈이다. `New.grh` 자체의 증명, Lib와 Mathlib 입력의 증명, 독립적인 기계 검사는 별도의 과제다. 읽고 내린 판정과 관찰은 [VERDICTS.md](VERDICTS.md)에 직접 기록한다.
