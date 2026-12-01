# The three weekly tracks

On 1 December 2026 the owner decided to publish three kinds of work each week. A reader should be able to reconstruct a mathematical inference, find the Lean statement that a particular edition assigns to it, and see which checks have actually run. The [Korean plan](THREE_TRACKS.ko.md) and the [feasibility criteria](../feasibility/FEASIBILITY.md) accompany this programme.

## T1 · Rewrite the argument

Give each mathematical step a stable node in the [skeleton](../../skeleton/schema.json). Its statement, prose proof and mathematical verdict belong to that node. Its anchors identify the declaration, source span and statement digest separately in O, G, G-compact and any later edition. When a pin changes, rebuild the correspondence and review the new anchors. A mathematical verdict carries forward only for the same mathematical argument. Give a genuinely different proof its own branch and review it on its merits.

Build the first three layers in the first month. Thereafter expand one node by one layer each week, following mathematical dependencies across Lean directories. An AI drafts a node, a second reader challenges its assumptions and reasoning, and the owner records a decision in their own words. The drafter and judge must be distinct. A human rewrites each key node in their own words. Keep the hypotheses used at each inference visible, including any input still awaiting a literature match.

After a reading, obtain the identity of the text from `python3 scripts/skeleton_check.py --subject RH.0 --scope math`, substituting the node read. For an edition comparison use `--scope anchor --edition G` and the edition read. The owner adds a dated receipt to the array in `skeleton/owner-records/<node-id>.json` in an ordinary commit. The fields are `node_id`, `scope`, `content_sha256`, `judge`, `date`, `verdict` and `time_minutes`, plus `edition` for an anchor review. If the same time was already reported on a weekly step, identify it with `weekly_receipt` (form SHA-256, a slash and step ID). Transcribe the submitted entry into the node’s matching verdict array with its full `owner_commit`. The checker replays the receipt against the mathematical text or the edition seen. A change to a source locator alone preserves the mathematical reading.
 For the receipt fields and their file location see the [source and verdict record guide](../../skeleton/evidence/README.md).

## T2 · Publish the reader's documents

Generate the weekly blueprint from the skeleton so its prose, edition anchors, authorship and verdict status agree. Publish a weekly log in English and Korean, and preserve a monthly atlas snapshot. The paper series starts with the existing paper I (v8). Planned papers II–V cover, respectively, the statements and reduction, comparisons with the literature for Lib, the structure of the main inequality, and machine verification and the kernel.

## T3 · Check the pinned editions and study the kernel

| When | Evidence to publish |
|---|---|
| Every week | M0 compares source hashes. M1 checks types, axioms and dependencies and runs leanchecker for the packet. Record each result against the pinned edition. |
| Every month | M2 uses a clean rebuild and `lake check --paranoid`. K1 records elapsed time and peak memory for each checker, with the pin and environment. Preserve the atlas snapshot. |
| At a new pin | M3 builds the new edition and regenerates candidate correspondences for human anchor review. |
| Each weekly log | Carry the latest K1 run date and measurements, or show that they are pending. Update K2 with the evidence for an RH-scale Kernel Arena benchmark proposal. Only the owner submits the proposal. |

The longer-term kernel projects are K3, a streaming checker that can run within 32 GB, K4, an account of the kernel metatheory that a human can read, and K5, an independently developed kernel requiring dedicated personnel.

## The weekly handoff

| Day | Responsibility and output |
|---|---|
| Thursday | Claude scans the current status and proposes the next scope. |
| Friday | The owner decides the scope. |
| Friday–Sunday | Prepare the three tracks and run M0 and M1 as their prerequisites become available. |
| Monday | Prepare the release. The owner pushes to GitHub. The W49 statements packet stays in draft until M1 passes. |
| Monday–Thursday | The owner reads, enters each verdict, and records the minutes spent. |
| Thursday | Record submitted judgments, publish both weekly logs, and refresh indicators from dated evidence. |

The current [weekly indicators](../../progress/indicators.json) and [milestones](../../progress/GATES.md) report what has been measured.

**provenance: ai** · Read [What kernel acceptance means](../kernel/KERNEL_FOR_HUMANS.md) and the [per-declaration instrumentation design](../../tools/kh2/DESIGN.md) for the scope of the checking evidence and the planned measurement.
