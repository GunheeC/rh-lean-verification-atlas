# Verification targets

From 30 November 2026 the weekly packets follow target G. The original development, target O, remains available for comparison. Each packet identifies the exact source and Mathlib revisions it uses. Changing the G commit starts a new edition. [Weekly packets](../weekly/README.md) · [Machine-readable pins](targets.json).

| Target | Lean source | Lean | Mathlib | Atlas material |
|---|---|---|---|---|
| G · current | [lsernau/grh-lean, readable edition `grh/`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh) at `72fead102f663d5c7a407964a13dc0cf9d977207` | `v4.35.0` | [`56a005855ea17e0b0958f73ec801ae140b0a1679`](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679) | [Reduction map](G/MAP.md) · [Local machine checks](G/machine_checks.md) |
| O · historical | [Original Lean mirror](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005) at `40e56bab026552e089d7afcfeff08d2defb9c005` | `v4.33.1` | [`0df444a360eaa60ab8c11dca51a86af692955474`](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474) | [Historical map](../MAP.md) · [Paper v8](../editions/v0.1.0/paper_v8.pdf) · [Blueprint v13c](../editions/v0.1.0/blueprint_v13c.pdf) |

The maintainers of the rewriting identify Alpöge’s development as their source and describe changes to arguments within the proof. The same repository also contains a separate [compact edition](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact). The weekly packets use the readable one. Its source carries the Apache-2.0 license, with attribution details in the edition’s NOTICE. [Pinned README](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/README.md#L5-L12) · [License](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/LICENSE) · [NOTICE](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/NOTICE) · [Attribution](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/ATTRIBUTION.md).

## Measured size of the readable edition

| Source under `grh/src/` | Lean files | Physical lines | Code lines |
|---|---:|---:|---:|
| Lib | 495 | 285,088 | 177,492 |
| New + Main + Statements | 308 | 192,036 | 122,410 |
| Total | 803 | 477,124 | 299,902 |

We counted each .lean file under Lib or New recursively, adding Main.lean and Statements.lean to the second group. The physical count includes blank lines and comments. A code line contains at least one non-whitespace source character outside line and nested block comments. A line with code followed by a comment counts once. Imports count. Challenge.lean, build scripts, the compact edition and Mathlib are outside the source tree. The recomputation from the pinned Git blobs agrees with the two code-line totals in INDEX.md. [Upstream counts](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md#L3-L7) · [Counting script](G/count_lines.py).

To reproduce from the atlas root, pass the readable edition directory to the script.

```sh
python3 targets/G/count_lines.py /path/to/grh-lean/grh
```

To regenerate the [cited-file register](G/cited_files.json) from local source repositories, run `python3 scripts/weekly_sources.py --g /path/to/grh-lean --o /path/to/original --mathlib /path/to/mathlib4` from the atlas root, adding `--check` to compare without writing.
