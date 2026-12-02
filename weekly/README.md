# Weekly verification programme

Gunhee Cho plans to read one packet personally each week from 30 November 2026. The packets follow the readable `grh/` edition. They identify the exact statements, list the assumptions a reader may take for the week, and ask a question at every inference. Progress is published in English and Korean. [Target and commit](../targets/README.md) · [Reduction map](../targets/G/MAP.md) · [한국어](README.ko.md)

<!-- weekly:index:start -->

| Week (US Central) | Status | Packet unit → map topics | Packet | Print | Owner’s form | Machine | Weekly log | Weekly report |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-W49 · 11-30–12-06 | released | [G-001](../targets/G/MAP.md#g-001) | [What exactly do the five theorems say?](2026-W49/PACKET.md) | [EN PDF](2026-W49/packet.pdf) | [2026-W49](2026-W49/VERDICTS.md) | [M0/M1/M2](2026-W49/MACHINE.md) | [2026-W49](2026-W49/LOG.md) | — |
| 2026-W50 · 12-07–12-13 | released | G-013 → [G-002](../targets/G/MAP.md#g-002) | [From a one-sided prime bound to nonvanishing](2026-W50/PACKET.md) | [EN PDF](2026-W50/packet.pdf) · [KO PDF](2026-W50/packet.ko.pdf) | [2026-W50](2026-W50/VERDICTS.md) | [M0/M1/M2](2026-W50/MACHINE.md) | — | — |
| 2026-W51 · 12-14–12-20 | draft | G-014 → [G-003](../targets/G/MAP.md#g-003), [G-004](../targets/G/MAP.md#g-004) | [The transform of the prime error and a pointwise cutoff estimate](2026-W51/PACKET.md) | [EN PDF](2026-W51/packet.pdf) · [KO PDF](2026-W51/packet.ko.pdf) | [2026-W51](2026-W51/VERDICTS.md) | [M0/M1/M2](2026-W51/MACHINE.md) | — | — |
| 2026-W52 · 12-21–12-27 | draft | G-015 → [G-005](../targets/G/MAP.md#g-005), [G-008](../targets/G/MAP.md#g-008), [G-001](../targets/G/MAP.md#g-001) | [Real cutoffs, character induction and reflection](2026-W52/PACKET.md) | [EN PDF](2026-W52/packet.pdf) · [KO PDF](2026-W52/packet.ko.pdf) | [2026-W52](2026-W52/VERDICTS.md) | [M0/M1/M2](2026-W52/MACHINE.md) | — | — |
| 2026-W53 · 12-28–01-03 | draft | G-016 → [G-006](../targets/G/MAP.md#g-006), [G-009](../targets/G/MAP.md#g-009), [G-010](../targets/G/MAP.md#g-010), [G-012](../targets/G/MAP.md#g-012) | [The main inequality for an admissible datum](2026-W53/PACKET.md) | [EN PDF](2026-W53/packet.pdf) · [KO PDF](2026-W53/packet.ko.pdf) | [2026-W53](2026-W53/VERDICTS.md) | [M0/M1/M2](2026-W53/MACHINE.md) | — | — |

<!-- weekly:index:end -->

The W49 PDF preserves its original draft cover. Use the status column and dated machine receipt above for its release state. The [statement comparison](../targets/G/checks/M1_PACKET_COMPARISON.md) connects the W49 and W50 packet steps with the exact types printed by Lean. *provenance: ai*

## Reading the earlier W50 edition

*provenance: ai*

The W50 criterion packet now has unit G-013. The first W50 packet (G-002) is preserved at atlas commit `7725d493d7046052b2f4e2ee22c6cc022a260b42`. Read the archived English packet from the atlas root with `git show 7725d49:weekly/2026-W50/PACKET.md`, or list its files with `git ls-tree --name-only 7725d49:weekly/2026-W50`. The table links to the current edition for each week. Its packet-unit IDs identify the owner forms; the linked map topics locate the mathematics.

## From draft to report

1. Claude proposes the week's work on Thursday. The owner chooses its scope on Friday. Over the weekend the drafts are checked against the pinned source and the M0 and M1 results are recorded.
2. The owner releases the reviewed edition on Monday after M0 and M1 pass for that edition. The week’s `meta.json` identifies its status, commit, source ranges and step editions. Read the statements, inputs, numbered steps and questions in either language.
3. In `VERDICTS.md` the owner enters a verdict, `time_minutes` (whole minutes personally spent on that step) and any notes for each row. The owner supplies the total time, AI assistance (`none`, `some` or `substantial`, with details) and an attestation in his own words. Commit this file personally on GitHub, or send the complete form in chat for verbatim transcription with the source line `transcribed from the owner's message of YYYY-MM-DD`. Only explicitly logged minutes enter the time series. Older receipts retain their original fields.
4. After receiving the completed form, Codex records the dated evidence and regenerates the counters, pages and English and Korean reports. Reports link the steps read, reservations, disputes and next assignment. The maintainer publishes commits and handles monthly releases.

| Verdict | Meaning |
|---|---|
| `checked-correct` | I followed and accept the stated step for this edition. |
| `correct-with-reservation` | I accept it subject to the qualification in my notes. |
| `gap-found` | I identified an inference needing an additional argument. |
| `error-found` | I identified a specific error. |
| `could-not-follow` | I tried to follow the step and could not decide it. |
| `not-attempted` | I did not attempt this step. |

A reservation stays attached to the edition. A gap or error opens a question and marks the step disputed. Resolution requires a revised step edition or review by a second reader. A second reader can document a dated response identifying the objection and the step hash under `questions/weekly-resolutions/`. Refresh the displayed status after an edition change or response with `python scripts/weekly_records.py --refresh-questions`. A blank row carries no verdict. Keep the owner’s wording, including any qualifications.

## How the counters are read

The denominator grows as steps are specified in packets on the top chain. A current `checked-correct` verdict counts once per step. Overlapping lines in the cited target-G Lean files count once. Mathlib lines and the historical edition have separate identities. A unit counts when every current step has a qualifying verdict from the maintainer. An unresolved objection keeps its step disputed. The owner’s exact verdict, attestation and declared AI assistance stay visible in the dated record.

## Recording a completed week

Run `python scripts/record_verdicts.py YYYY-Www --owner-commit FULL_SHA` for a committed owner form, or omit `--owner-commit` for a dated transcription. The commit route checks repository authorship metadata and the actual form change. The chat route relies on the transcriber’s account of receipt. The report command is `python scripts/weekly_report.py YYYY-Www`. [Progress](../PROGRESS.md) · [Packet metadata](meta.schema.json) · [Owner receipt format](record.schema.json)

## Building a packet PDF

*provenance: ai*

From the atlas root, run `python scripts/packet_pdf.py 2026-W50` with the desired week. The skeleton-based weeks produce `packet.pdf` from `PACKET.md` and `packet.ko.pdf` from `PACKET.ko.md`. W49 retains its English print edition. New editions embed their exact source Markdown. Rebuilding them uses Mistune 2, ReportLab, pypdf and the fonts used by the reading PDF renderer. W49 uses its original XeLaTeX renderer. Run `python scripts/packet_pdf.py --check` to verify the source and PDF hashes for every week without rebuilding the documents.

[Licenses, source notices and Mathlib authors](../targets/G/third_party/README.md)
