# 2026-W49 · 주간 기록

**2026년 12월 1일.** 소유자는 논증 풀어쓰기, 영·한 문서화, 고정된 Lean 판본 및 커널의 기계 검증을 매주 GitHub에 갱신하기로 했다. 공개는 소유자가 담당하고, 자신의 판정과 시간은 직접 기록한다. [세 트랙 계획](../../docs/plan/THREE_TRACKS.ko.md) · [English](LOG.md)

| 트랙 | 이번 주에 확인할 수 있는 근거 |
|---|---|
| T1 · 논증 풀어쓰기 | 다섯 공개 정리, 한쪽 상계에서 영점으로 가는 환원, 주부등식, 정리 A–C, 꼬임을 AI 진술 초안 7개 노드로 정리했다. 기존 O 단위 217개와 W49의 14단계·W50의 9단계를 대응표에 싣고 불명확한 대응을 표시했다. 수학 판정과 판본별 대응 판정은 따로 기록한다. [기존 자료 대응표](../../skeleton/legacy_map.json) |
| T2 · 문서화 | 골격의 문장과 작성자를 블루프린트에 표시한다. 첫 측정은 **사람 판정 0노드, 기록된 사람 시간 0시간**이다. 중앙 시간과 예상 완료 연도는 아직 산출할 수 없다. 새 양식에는 판정과 함께 실제 소요 시간을 분 단위로 적을 수 있다. [블루프린트](../../site/blueprint/index.ko.html) · [추정의 가정](../../docs/feasibility/FEASIBILITY.ko.md) · [지표](../../progress/indicators.json) |
| T3 · 기계 및 커널 | G의 `72fead10`에서 M0를 통과했다. 인용 범위는 중복을 포함해 W49 60건, W50 19건이며 양쪽 모두 최상위 파일 4개의 해시도 일치했다. M1은 소유자의 빌드 완료를 기다리고 있어 W49 다섯 정리 패킷은 **초안**이다. 월간 M2와 K1은 아직 실행·실측 전이다. K2 벤치마크 제안 자료를 준비했고 제출은 소유자가 맡는다. [W49 기계 기록](MACHINE.md) · [W50 기계 기록](../2026-W50/MACHINE.md) · [커널 기록](kernel.json) |

10년 가능성은 2027년 3월과 12월의 관문에서 점검한다. 소유자의 사람 판정은 패킷의 M1 통과와 소유자의 공개 이후에 진행한다. [관문별 기준](../../progress/GATES.md) · [진술 패킷](PACKET.ko.md)

## 외부 소식

- [https://leanprover-community.github.io/blog/posts/riemann-hypothesis/](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
- [https://hexagonmath.org/2611.01389v1](https://hexagonmath.org/2611.01389v1)

## 12월 1일 · 14라운드

**provenance: ai** · 이번 환원 초안은 고정된 허용 데이터에서 출발해 두 번째 절단점의 소수정리 추정과 반사 단계까지 잇는다. 2층 지도에는 각 가지의 검토에 필요한 분야를 표시했다. [논문 II](../../papers/II/paper_II.pdf) · [두 쪽 한국어 요약](../../papers/II/summary.ko.md) · [해설 1·2부 대조](../../skeleton/evidence/rubinstein_divergences.md) · [분야별 지도](../../skeleton/FIELDS.md) · [Lib 문헌 대조표](../../progress/lib_matching.md)

## 12월 2일 · 읽기 범위 측정과 판정 패킷 공개 준비

**provenance: ai** · W49와 개정 W50은 소유자가 읽고 판정할 수 있는 상태다. W49 M1은 선언 64개를 조회하고 해당 모듈 22개를 재검사했다. W50은 선언 31개와 모듈 24개를 검사했다. 교체된 W50 구판의 42개 선언도 별도 기록으로 남겼다. 현행 두 양식의 21개 판정·시간 칸은 비어 있다. [W49 타입](M1_TYPES.md) · [W50 타입](../2026-W50/M1_TYPES.md) · [패킷 진술 대조표](../../targets/G/checks/M1_PACKET_COMPARISON.md)

**provenance: ai** · 다섯 공개 정리에서 도달하는 New 상수 19,164개를 읽기 단위 428개로 묶었다. 단위마다 원문에 이름이 명시된 정리 10–20개가 들어간다. 단위당 읽기 시간은 아직 측정할 자료가 없다. K1 기록에서는 이번 빌드의 검사기별 입력·장비·메모리 한도·결과를 확인할 수 있다. [의존 그래프](../../progress/proof_dag/README.md) · [진술별 정의](../../skeleton/evidence/definition_exposure.md) · [10년 가능성 측정](../../docs/feasibility/FEASIBILITY.ko.md) · [K1](../../targets/G/checks/K1.md)
