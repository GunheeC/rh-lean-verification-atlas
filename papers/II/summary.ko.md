# 논문 II · 진술과 환원층

## 1. 공개 진술과 예외점

**provenance: ai** · 논문 II는 고정한 Lean 진술과 사람의 말로 서술한 논증을 대조하는 AI 초안이다. 각 항목의 수학 판정과 판본 대응 판정은 따로 기록한다. 이 판은 동료 심사를 거치지 않았고, 리만 가설이 증명되었다고 주장하지 않는다. [RH.0](../../skeleton/nodes/RH.0.json)

**provenance: ai** · **조건부로 읽을 진술.** 아래에는 고정한 Lean 선언이 주장하는 내용을 적었다. G가 결론을 끌어내려면 주어진 자료의 주부등식(RH.2, `New.star_inequality`, grh/src/New/Reduction/MainInequality.lean:87–88)과 그 자료의 존재(RH.1.4.2, `New.eventually_exists_data_scales`, grh/src/New/Reduction/OneSidedBound.lean:74–76)가 필요하다. 자료 구성의 손증명은 열려 있고, 고정한 빌드의 공리 검사도 대기 중이다. [RH.0](../../skeleton/nodes/RH.0.json)

**provenance: ai** · 리만 제타 함수의 영점 s가 1과 음의 짝수들을 제외한 점이면 Re(s) = 1/2이다. 다섯 결론 중 두 개가 이 명제를 각각 리만 가설의 이름과 양화 조건을 풀어 쓴 형태로 나타낸다. [RH.0](../../skeleton/nodes/RH.0.json)

**provenance: ai** · 양의 정수 N, 법 N의 복소 디리클레 지표 χ, 복소수 s를 잡는다. Re(s) > 1/2이고 χ가 주지표가 아니거나 s ≠ 1이면 L(s,χ) ≠ 0이다. 또 0 < Re(s) < 1에 있는 모든 영점은 Re(s) = 1/2를 만족한다. 마지막 결론은 이 띠에 관한 진술을 원시 지표로 제한한다. [RH.0](../../skeleton/nodes/RH.0.json)

**provenance: ai** · 공개 결론의 수학적 의미는 Statements.lean의 술어와 그 술어가 사용하는 Mathlib 정의에서 결정된다. 소수합 나머지, 정칙화한 L 함수, 보조 데이터는 그 결론에 이르는 논증을 읽는 데 필요하다. 중간 정의를 바꾸거나 압축판의 중간 정리와 대조할 때는 같은 결론까지 가는 데 필요한 가정을 다시 확인해야 한다. [RH.0](../../skeleton/nodes/RH.0.json)

**provenance: ai** · β > 1/2, 8의 양의 배수 q, q와 서로소이고 8로 나눈 나머지가 7인 잉여류 d₀를 고정한다. 이 잉여류의 각 소수 d마다 충분히 큰 x에서 가중 소수합 나머지가 R(d,q,x) ≤ x^(β−1)을 만족한다고 하자. 시작점은 d에 따라 달라도 된다. 그러면 법 q의 모든 지표 ψ와 Re(ρ) > β인 모든 ρ ≠ 1에 대해 L(ρ,ψ) ≠ 0이다. [RH.1](../../skeleton/nodes/RH.1.json)

**provenance: ai** · 18480의 양의 배수 q와 d ≡ q/2−1 (mod q)인 소수 d에 대해, G는 RH.2와 RH.1.4.2를 거쳐 모든 ε > 0과 충분히 큰 모든 실수 y에서 한쪽 상계 R(d,q,y) ≤ y^(−1/2+ε)을 주장한다(`New.eventually_primeRemainder_le_rpow`, grh/src/New/Reduction/OneSidedBound.lean:200–202). 이 상계가 GRH의 반평면 형식에 필요한 산술 입력이다. 임의의 원래 법 N에 대해 q = 18480N, 1/2 < β < Re(ρ), ε = β−1/2로 기준을 적용한 뒤 원래 지표로 돌아간다. ρ = 1일 때 비주지표에는 별도의 비소멸 정리를 쓴다(`New.grh`, 같은 파일 239–267줄). [RH.1](../../skeleton/nodes/RH.1.json)

<!-- pagebreak -->

## 2. 주부등식에서 영점까지

**provenance: ai** · 각 q₀, d, ε에 대해 충분히 큰 모든 실수 y에서 R_{q₀}(y) ≤ y^(−1/2+ε)이다. [RH.1.4](../../skeleton/nodes/RH.1.4.json)

**provenance: ai** · 법과 홀수 소수를 고정하면 모든 충분히 큰 절단점에서 나머지가 임의의 고정 로그 거듭제곱보다 작아진다. [RH.1.3](../../skeleton/nodes/RH.1.3.json)

**provenance: ai** · 소수합 나머지의 변환 유수는 정칙화한 L 함수와 이차 꼬임의 영점 차수 차로 주어진다. s=1에서는 특이점이 제거 가능하며 Lean의 0으로 나누기 관례에서도 유수 공식의 값은 0이다. [RH.1.2](../../skeleton/nodes/RH.1.2.json)

**provenance: ai** · 소수 d마다 문턱이 달라도, 합동류 전체의 한쪽 경계는 Re ρ>β, ρ≠1에서 모든 법 q 지표의 비소멸을 준다. [RH.1.1](../../skeleton/nodes/RH.1.1.json)

**provenance: ai** · 임의 지표의 반평면, 임의·원시 지표의 열린 띠, 제타의 비자명 영점이라는 다섯 공개 형식을 연결한다. [RH.1.5](../../skeleton/nodes/RH.1.5.json)

**provenance: ai** · 주부등식의 논리적 입력은 이미 주어진 데이터 D다. 모든 충분히 큰 정수 x에서 나머지를 제어하려면 x에 맞는 D를 고르고, 두 번째 절단점에서 두 가지 법에 대한 소수정리 오차를 각각 제어해야 한다. D의 존재를 보이는 Lean 선언은 찾았으나, 희박 집합과 체의 구성, 노름 추정까지 사람의 논증으로 풀어쓰는 일은 남아 있다. [RH.1.4.2](../../skeleton/nodes/RH.1.4.2.json)

**provenance: ai** · 꼬임의 영밀도 추정은 프로젝트가 Lib에서 증명하는 정리다. 상류 참고문헌의 Heath-Brown·Jutila 항목과 이 추정 사이의 정확한 대응은 미확인이다. [RH.1.1.1.1](../../skeleton/nodes/RH.1.1.1.1.json)

**provenance: ai** · 마지막으로 열린 띠의 영점을 반사할 때는 감마 인자의 비소멸과 반사된 지표를 추적한다. 각 절의 각주로 해당 선언을 찾을 수 있다. 문헌 후보와 Lean 명제 사이의 대응이 미확인인 곳은 TODO로 남으며, 이번 초안에서 그 대응을 승인한 것으로 집계하지 않는다. [RH.1.5](../../skeleton/nodes/RH.1.5.json)
