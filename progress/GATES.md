# Ten-year feasibility gates

Evidence through 2026-12-02 (2026-W49).

The programme is measuring feasibility. A ten-year claim requires G2 to pass.
[Method and assumptions](../docs/feasibility/FEASIBILITY.md) · [Weekly measurements](indicators.json).

| Gate and deadline | Criterion | Current result |
|---|---|---|
| G1 · 2027-03-31 | Three top layers have statements, readable-edition anchors and links | PASS |
| G1 · 2027-03-31 | At least 10 mathematically judged nodes with recorded time | FAIL |
| G1 · 2027-03-31 | At least 20 matched Lib units | FAIL |
| G1 · 2027-03-31 | Median hours per judged node measured | FAIL |
| G2 · 2027-12-31 | Owner-scoped Reduction inventory fully covered by mathematically judged nodes | FAIL |
| G2 · 2027-12-31 | At least three active regular participants other than the owner | FAIL |
| G2 · 2027-12-31 | At least one of those participants specializes in automorphic forms or Galois representations | FAIL |
| G2 · 2027-12-31 | Measured finish by 2036 with a 30% workload reserve | FAIL |

## Annual review

No pair of consecutive December forecasts above 2036 has been recorded.

Each December uses the latest available December snapshot. An insufficient-data year does not qualify.

## Reading the measurements

A submitted weekly form contributes each timed step once. The latest form for the same judge, packet and unchanged step replaces its earlier time. A correction retains the first logged date. A new step edition or separately recorded reading can add hours. A step-to-node correspondence alone earns no mathematical judgement. Anchor decisions and AI work earn no judged nodes. The median requires ten distinct timed nodes. The first timed, accepted reading per node supplies its sample. The 1.33 multiplier prices repeated independent readings separately.

On 2026-12-02 the KH1 partition of the five public proofs supplied 428 proposed New units, including 0 short units and 0 helper-only units. The 2026-12-01 planning assumption was 500. [KH1 proposed grouping](../skeleton/proposed_grouping.json) · provenance: ai

The latest four ISO weeks identify active judges. Regular status and specialties come from dated owner records. The forecast retains the estimate of 300 Lib units, the measured Lib median, the mean logged hours over eight ISO weeks including zero weeks, and 46 working weeks per year. G2 adds 30% to the remaining hours. The initial 0 hours are a sum over empty evidence.

G1 counts the presence of the seven named nodes, readable G anchors and the RH.0 → RH.1 → RH.2 → A/B/C and C → T links. A statement-only node has no proof draft. G2 requires a complete, owner-scoped map of every pinned Reduction source file to judged nodes. AI outlines alone cannot satisfy that criterion.

## Evidence inputs

The weekly recorder validates packet receipts. The skeleton records separate mathematical and anchor verdicts. The human-only supplementary inputs live in [feasibility_inputs.json](feasibility_inputs.json). Each profile, match or scope entry carries a date and the exact dated owner-transcription source. A judge profile records judge, regular and specialties. A Lib match records unit, citation and receipt. A scope entry maps each Reduction source file to its complete list of node IDs under files. For reproducible edition sizes see [the source counts](../targets/README.md); the same counter applies to grh-compact/src.
