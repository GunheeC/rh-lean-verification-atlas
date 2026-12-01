# 주간 검증 절차

Gunhee Cho는 2026년 11월 30일부터 매주 한 패킷씩 직접 읽고 수학을 확인할 계획이다. 대상은 `grh/` 읽기용 판이다. 각 패킷에는 정확한 정리 진술, 그 주에 받아들이는 가정, 추론마다 확인할 질문이 있다. 진행 상황과 주간 보고서는 한국어와 영어로 공개한다. [대상과 고정 커밋](../targets/README.md) · [환원 단계 지도](../targets/G/MAP.md) · [English](README.md)

<!-- weekly:index:start -->

| 주간 (미국 중부) | 상태 | 패킷 | 인쇄본 | 소유자 기록지 | 기계 검사 | 주간 기록 | 주간 보고 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-W49 · 11-30–12-06 | draft | [다섯 정리는 정확히 무엇을 말하는가?](2026-W49/PACKET.ko.md) | [PDF](2026-W49/packet.pdf) | [2026-W49](2026-W49/VERDICTS.md) | [M0/M1/M2](2026-W49/MACHINE.md) | [2026-W49](2026-W49/LOG.ko.md) | — |
| 2026-W50 · 12-07–12-13 | draft | [한쪽에서 얻은 상계로 영점 없는 반평면 찾기](2026-W50/PACKET.ko.md) | [PDF](2026-W50/packet.pdf) | [2026-W50](2026-W50/VERDICTS.md) | [M0/M1/M2](2026-W50/MACHINE.md) | — | — |

<!-- weekly:index:end -->

## 한 주의 진행

1. 목요일에 Claude가 이번 주 작업을 제안하면 금요일에 소유자가 범위를 정한다. 주말 동안 초안을 고정된 Lean 원문과 대조하고 M0·M1 결과를 기록한다.
2. 소유자는 해당 판본이 M0와 M1을 통과하고 검토가 끝나면 월요일에 배포한다. 그 주의 `meta.json`에서 상태와 커밋, 인용 범위와 단계별 지문을 확인할 수 있다. 독자는 편한 언어를 골라 정리와 전제를 확인하고 각 단계의 질문을 따라간다.
3. 소유자는 `VERDICTS.md`에 단계별 판정과 직접 쓴 시간(`time_minutes`, 정수 분), 메모를 적는다. 총 소요 시간, AI 도움의 정도(`none`, `some`, `substantial`)와 내용, 직접 읽었다는 확인 문구도 본인이 작성한다. GitHub에서 직접 커밋하거나 채팅으로 작성한 양식을 보내면 Codex가 원문대로 옮기고 `transcribed from the owner's message of YYYY-MM-DD`로 출처를 표시한다. 시간 지표는 명시적으로 기록된 분을 집계한다. 이전 기록은 원래 형식으로 보존한다. [판정 기록 형식](record.schema.json)
4. 작성이 끝난 기록지를 받은 뒤 Codex가 판정과 근거를 보관하고 집계와 화면을 갱신한다. 한영 주간 보고서에는 읽은 단계, 유보·쟁점 및 다음 과제를 싣는다. 저장소에 올리는 일과 월간 릴리스는 소유자가 맡는다.

| 판정값 | 기록하는 뜻 |
|---|---|
| `checked-correct` | 해당 판본의 추론을 직접 따라갔고 옳다고 판단했다. |
| `correct-with-reservation` | 메모에 적은 유보 조건 아래 받아들인다. |
| `gap-found` | 결론에 도달하려면 논증을 보충해야 한다. |
| `error-found` | 구체적인 오류를 찾았다. |
| `could-not-follow` | 읽어 보았으나 추론을 따라가 판단하기 어려웠다. |
| `not-attempted` | 이 단계의 검증을 시도하지 않았다. |

집계의 분모는 지금까지 패킷으로 작성한 상위 경로의 단계 수다. 현 판본에서 `checked-correct`로 기록된 단계는 한 번씩 센다. 해당 단계들이 인용한 대상 G의 Lean 파일에서 겹치는 줄도 한 번만 센다. Mathlib와 역사 판본에는 별도 지문이 있다. 한 단위의 현재 단계 전체가 소유자 확인을 받아야 완료 단위에 더한다. 미해결 이의가 있는 단계는 쟁점으로 남고, 소유자의 판정 원문과 AI 도움에 대한 신고는 날짜가 붙은 기록에서 볼 수 있다.

유보 내용은 판본과 함께 보관한다. 공백이나 오류가 보고되면 질문을 열고 해당 단계를 쟁점으로 표시한다. 해결하려면 단계 본문을 수정해 새 판본을 만들거나 두 번째 독자의 검토가 있어야 한다. 두 번째 독자의 응답은 날짜와 원래 이의, 해당 단계의 지문을 함께 적어 `questions/weekly-resolutions/`에 둔다. 판본이나 응답이 바뀌면 `python scripts/weekly_records.py --refresh-questions`로 화면에 표시할 상태를 갱신한다. 빈칸에는 판정이 없다. [집계와 진척](../PROGRESS.md) · [기록 명령 및 양식](README.md#recording-a-completed-week)

## 패킷 PDF 만들기

아틀라스 루트에서 `python scripts/packet_pdf.py 2026-W49`의 주차를 바꾸어 실행한다. 전체 TeX Live의 XeLaTeX와 `mistune>=2,<3`이 설치된 Python을 사용한다. 영문 Markdown에서 직접 PDF를 조판하고 두 파일의 SHA-256을 `packet.sha256`에 저장한다. PDF의 주제 메타데이터에도 영문 원문의 지문이 들어간다. `python scripts/packet_pdf.py --check`를 실행하면 Python 표준 라이브러리만으로 모든 주차의 파일 쌍을 대조할 수 있다.

[Lean 인용문의 라이선스·출처 및 Mathlib 저자](../targets/G/third_party/README.md)
