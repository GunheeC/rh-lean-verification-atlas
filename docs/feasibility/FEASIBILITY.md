# What would support a ten-year human verification?

**On 2 December 2026 the evidence is insufficient.** The atlas will publish measured hours, completed judgments and unmet criteria each week. It will make a public feasibility claim only after G2 passes. Until then the public status is “measuring”. [provenance: ai] [Weekly observations](../../progress/indicators.json) · [Live criteria](../../progress/GATES.md) · [한국어](FEASIBILITY.ko.md)

## 1. Size of the task

The 1 December 2026 baseline uses grh-lean at `72fead1`. Counts of Lean files and theorem/lemma declarations describe source size. The table preserves the original assumptions about grouping and hours for comparison with the measured KH1 partition below. [provenance: ai]

| Work | Source census used by the draft | Assumed human workload |
|---|---|---|
| New arguments | 306 readable files, 7,098 theorems/lemmas; 1,484 in compact New | Group 10–20 readable declarations per node: roughly 350–710 nodes, central estimate 500. Allow 2–6 hours to judge and another 2–6 hours to rewrite each in human language. |
| Lib literature checks | 495 files, 10,325 theorems/lemmas | Estimate 250–400 matches, central estimate 300, at 1–3 hours each. The upstream reference table covers 228 citations with varying levels of source identification. |
| Second judgments | One third of New nodes | Budget the same time again for key nodes. |

<!-- BEGIN KH1 measurement -->
**KH1 measurement on 2026-12-02.** The five public proofs reach 6,938 source-named New theorems and 12,226 additional New declarations. The proposed partition gives 428 reading units. Of these, 428 contain 10–20 named theorems, 0 contain 1–9 and 0 contain helpers alone. A unit can own up to 232 helpers. Each includes measured dependency paths from a common statement to its members. The 2026-12-01 planning baseline assumed 500 New units. The remaining work formula now uses 428. The partition is an AI proposal. Its difficulty and human reading times remain unmeasured. [Grouping and witnesses](../../skeleton/proposed_grouping.json) · provenance: ai
<!-- END KH1 measurement -->

The 1 December staffing scenarios gave **2,100 hours** (low), **5,900 hours** (central) and **12,500 hours** (high). The draft's declaration-count convention is unspecified. The simple count of lines starting with optional whitespace and `theorem` or `lemma` gives 7,093, 1,481 and 10,302 respectively. Attributes and visibility modifiers affect such counts. The draft's original figures remain identifiable above. Upstream citation counts also include second-hand locations and unchecked works. [provenance: ai] [Pinned reference inventory](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md)

## 2. Available human hours

Assume 46 working weeks per year for 10 years. These are staffing scenarios. Each judge's actual minutes come from their own record.

| Participation | Capacity over 10 years |
|---|---:|
| Owner alone, 4 hours/week | 1,840 hours |
| Each additional regular judge, 3 hours/week | 1,380 hours |
| Owner + 3 | 5,980 hours |
| Owner + 5 | 8,740 hours |

Under those original assumptions, the low scenario fits with the owner + 1. The central scenario barely fits with + 3 and needs + 5 for a 30% margin. The draft calls for + 11 in the high scenario: + 8 cover the bare 12,500 hours, while + 11 cover 16,250 hours with the 30% margin. Congruences and UpperBound also require an estimated 2–3 specialists across Galois representations, p-adic Hodge theory and Shimura varieties. [provenance: ai]

<!-- BEGIN specialist counts -->
**Specialists needed · provenance: ai.** The 44 second-layer nodes can each require several fields. Node counts by field are analytic NT 9, automorphic forms/theta lifts 20, Galois representations 5, p-adic Hodge 2, Shimura varieties 1, harmonic analysis/representation theory 13, lattices/geometry of numbers 18, algebra/linear algebra 13. Across Paper II's 139 public, reduction and boundary-input nodes, 116 have field tags: analytic NT 68, automorphic forms/theta lifts 13, Galois representations 0, p-adic Hodge 0, Shimura varieties 0, harmonic analysis/representation theory 2, lattices/geometry of numbers 30, algebra/linear algebra 53. The scopes overlap. [Field assignments](../../skeleton/FIELDS.md)
<!-- END specialist counts -->

## 3. Historical comparisons

- **Flyspeck:** Hales announced the formalization in January 2003. The project records completion on 10 August 2014, roughly 11 years later. [Project account, p. 1](https://arxiv.org/pdf/1501.02155) · [Project repository](https://github.com/flyspeck/flyspeck)
- **Perelman:** The original preprints appeared in 2002–2003. Expositions by Kleiner–Lott, Cao–Zhu and Morgan–Tian circulated in 2006, about 3–4 years later. The date refers to circulated accounts. [Kleiner–Lott, first submission](https://arxiv.org/abs/math/0605667) · [Tao, p. 3](https://arxiv.org/pdf/math/0610903)
- **Liquid Tensor Experiment:** Scholze posed the challenge in December 2020. The Lean community records completion on 14 July 2022, about a year and a half later. [Challenge](https://xenaproject.wordpress.com/2020/12/05/liquid-tensor-experiment/) · [Completion report](https://leanprover-community.github.io/blog/posts/lte-final/)
- **Classification of finite simple groups:** The second-generation account reached ten volumes of AMS Surveys and Monographs 40 between 1994 and 2023. The draft describes that account as unfinished. Its status on 1 December 2026 and the publisher's full catalogue are **not re-checked offline**. The 2023 listing confirms volume 10. [AMS, vol. 1](https://doi.org/10.1090/surv/040.1) · [AMS, vol. 10](https://doi.org/10.1090/surv/040.10) · [2023 listing, p. 6](https://www.nieuwarchief.nl/serie5/pdf/naw5-2023-24-4-251.pdf)

These projects place a decade within historical experience. They involved different teams and different tasks, including formalization and exposition. A shortage of specialists could stretch this programme over decades.

## 4. Factors affecting the estimate

The planning draft describes a five-day change from about 17.37 million lines in O to 300,000 in G and 76,000 in G-compact. The latter two count code lines; O's figure counts physical lines. The five-day dating is **not re-checked offline**. Alpöge expressed an intention to explain the argument, write it up and explore simplifications. A shorter edition or an AI-assisted first draft could save writing time. The savings still require measurement. [Edition counts](../../progress/indicators.json) · [Alpöge's announcement](https://alpo.ge/remark.pdf)

Specialist judges are scarce. A weakened local definition in Lib needs a definition-level comparison with the published theorem. Lean directories cross mathematical dependencies, which makes estimating individual reading units difficult.

## 5. Decision dates

- **G1 · 31 March 2027.** Complete the top three skeleton layers, record at least 10 human-judged nodes with times and at least 20 Lib matches, and measure median hours per node.
- **G2 · 31 December 2027.** Judge the entire Reduction portion. Have at least 3 regular judges besides the owner, including at least 1 specialist in automorphic forms or Galois representations. The projection from measured work must finish by 2036 with a 30% margin.
- **Every December.** Recalculate. If the projected year exceeds 2036 for two successive annual reviews, publicly revise the ten-year claim.

## 6. Weekly measurements and calculation

Report total, statement-only, drafted and judged nodes. Publish actual human hours for the week and cumulatively by judge, separately from AI and machine time. Report the median hours per judged node once 10 timed judged nodes exist. Count active judges in the last 4 weeks and specialists among them. Record completed Lib matches against the estimated total, pinned edition sizes, and M0/M1/M2 status with per-checker results.

1. Remaining hours = (estimated New nodes − judged nodes) × measured median hours per node × 1.33 + remaining Lib units × measured median hours per Lib unit. Use the measured KH1 grouping count for New and the central estimate of 300 units for Lib. [provenance: ai]
2. Weekly capacity = mean actual hours logged across the most recent 8 weeks. Include weeks with zero logged hours.
3. Estimated years remaining = remaining hours ÷ (weekly capacity × 46). Add that duration to the observation date to obtain the projected finish. G2 applies its 30% margin to remaining work before converting to a date. The 1.33 factor specifically budgets a second judgment on one third of nodes.

Report **insufficient data** below 10 timed judged nodes, or while a required measured rate is unavailable. A ten-year projection cannot yet be calculated from the baseline.
