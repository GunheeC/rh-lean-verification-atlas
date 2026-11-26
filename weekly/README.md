# Weekly verification programme

Gunhee Cho plans to read one packet personally each week from 30 November 2026. The packets follow the readable `grh/` edition. They identify the exact statements, list the assumptions a reader may take for the week, and ask a question at every inference. Progress is published in English and Korean. [Target and commit](../targets/README.md) · [Reduction map](../targets/G/MAP.md) · [한국어](README.ko.md)

<!-- weekly:index:start -->

| Week (US Central) | Status | Packet | Print | Owner’s form | Weekly report |
| --- | --- | --- | --- | --- | --- |
| 2026-W49 · 11-30–12-06 | draft | [What exactly do the five theorems say?](2026-W49/PACKET.md) | [PDF](2026-W49/packet.pdf) | [2026-W49](2026-W49/VERDICTS.md) | — |
| 2026-W50 · 12-07–12-13 | draft | [A one-sided criterion for a zero-free half-plane](2026-W50/PACKET.md) | [PDF](2026-W50/packet.pdf) | [2026-W50](2026-W50/VERDICTS.md) | — |

<!-- weekly:index:end -->

## From draft to report

1. On the preceding Thursday or Friday, Codex prepares a 2–4 hour draft. Claude compares it with the pinned Lean source. Corrections are incorporated before the packet is marked `reviewed`.
2. The reviewed edition is released on Monday. The week’s `meta.json` identifies its status, commit, source ranges and step editions. Read the statements, inputs, numbered steps and questions in either language.
3. In `VERDICTS.md` the owner enters a verdict and any notes for each step, total time, AI assistance (`none`, `some` or `substantial`, with details), and his attestation. Commit this file personally on GitHub. Alternatively send the exact answers and attestation in chat for verbatim transcription with the source line `transcribed from the owner's message of YYYY-MM-DD`.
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

Run `python scripts/record_verdicts.py YYYY-Www --owner-commit FULL_SHA` for a committed owner form, or omit `--owner-commit` for a dated transcription. The commit route checks repository authorship metadata and the actual form change. The chat route relies on the transcriber’s account of receipt. The report command is `python scripts/weekly_report.py YYYY-Www`. Refresh the published views using `python scripts/front_counts.py`, `python scripts/snapshot.py --render`, `python scripts/dashboard.py` and `python scripts/build_site.py`, then run the checks in the atlas workflow. [Progress](../PROGRESS.md) · [Record format](meta.schema.json)

## Building a packet PDF

From the atlas root, run `python scripts/packet_pdf.py 2026-W49` with the desired week. Building uses XeLaTeX from full TeX Live and Python with `mistune>=2,<3`. The PDF is typeset directly from the English Markdown. The build records the SHA-256 digests of both files in `packet.sha256` and embeds the English source digest in the PDF's subject. Run `python scripts/packet_pdf.py --check` to check all published file pairs using the Python standard library.

[Licenses, source notices and Mathlib authors](../targets/G/third_party/README.md)
