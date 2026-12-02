# Target G · machine checks

## Owner build on 1 December 2026

**provenance: ai** · The owner’s local build used G `72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Lake reported 9,852 jobs completed successfully. The timer reported 12,622.87 seconds wall time and 8,590,802,944 bytes maximum resident set size for the build. The setup then ran `lake env lean scripts/PrintAxioms.lean` and `lake env leanchecker Main`. Its stop-on-error script reached the completion marker at 12:08:27 UTC on 1 December. The SHA-256 of the original local log `G_setup_20261201T082536Z.log` is `2975379fa0fbcf5bd37a5d614e0f16aaf809b7af9736070e27400e45cb31262a`.

**provenance: ai** · The five lines below are the axiom output from the setup log. The subsequent dated packet receipts contain the module-level replays and printed declaration types. [W49 machine record](../../weekly/2026-W49/MACHINE.md) · [W50 machine record](../../weekly/2026-W50/MACHINE.md)

```text
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**provenance: ai** · The 2 December measurements follow the same readable G target. The dependency table records the constants reached from the five results. The definition inventory starts from the type of each anchored statement. [K1 checker measurements](checks/K1.md) · [Five-theorem dependency table](../../progress/proof_dag/README.md) · [Statement definitions](../../skeleton/evidence/definition_exposure.md) · [Proposed reading groups](../../skeleton/proposed_grouping.json)

## Historical attempt on 26 November 2026

**26 November 2026, 14:55 US Central (20:55 UTC).** The pinned Lean toolchain could not be downloaded on this host. The cache, build and axiom query therefore produced no independent result for the five theorems.

The target is the readable edition at commit `72fead102f663d5c7a407964a13dc0cf9d977207`. Its toolchain file specifies `leanprover/lean4:v4.35.0` and its Lake manifest pins Mathlib to `56a005855ea17e0b0958f73ec801ae140b0a1679`. A separate source checkout returned this full commit from `git rev-parse HEAD`. The probe used a separate writable directory containing byte copies of the pinned edition’s toolchain file, Lake configuration and manifest. The install and cache commands used an isolated `ELAN_HOME`. [Toolchain](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/lean-toolchain) · [Manifest](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/lake-manifest.json)

| Command | Exit | Elapsed | Observation |
|---|---:|---:|---|
| `sysctl hw.memsize` | 1 | 0.008 s | The execution environment denied this query. |
| `system_profiler -json SPHardwareDataType` | 0 | 0.460 s | MacBook Pro (model 18,2), Apple M1 Max, 32 GB physical memory. |
| `df -h .` | 0 | 0.014 s | Work volume 926 GiB, 237 GiB available. |
| `uname -srm` | 0 | 0.009 s | Darwin 23.4.0 arm64. |
| `elan --version` | 0 | 0.029 s | elan 4.4.0. |
| `elan toolchain list` | 0 | 0.027 s | Existing installation lists only Lean v4.33.1. |
| `elan toolchain install leanprover/lean4:v4.35.0` | 1 | 0.031 s | Hostname resolution failed. |
| `lake exe cache get` | 1 | 0.042 s | The launcher failed while acquiring Lean, before the cache program ran. |
| `lake build` | — | — | Not started. The required Lean executable was unavailable. |
| `lake env lean scripts/PrintAxioms.lean` | — | — | Not started. The toolchain and a built `Main` were unavailable. |
| Comparator | — | — | Not started. The round requires at least 64 GB for this check. |

The upstream macOS arm64 toolchain archive was listed at 570,422,530 bytes. Direct reads of its release URL and the Mathlib cache host (`lakecache.blob.core.windows.net`) both returned curl exit 6 (DNS failure). The source-retrieval service supplies UTF-8 repository files and release metadata only. No matching offline compiler archive was found in the local toolchain, project, download or cache directories searched. The two prebuilt project Mathlib directories inspected specify other toolchains (v4.33.1 and v4.29.0-rc3). [Lean v4.35.0 release](https://github.com/leanprover/lean4/releases/tag/v4.35.0)

Both failed launch attempts printed the following diagnostic on standard error and nothing on standard output.

```text
warning: could not check for elan self-update: error during download
error: error during download
info: caused by: [6] Couldn't resolve host name (Could not resolve host: release.lean-lang.org)
```

**Independent axiom output:** none. The pinned script queries five named declarations. No local run reached those queries. [PrintAxioms.lean, lines 1–7](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/scripts/PrintAxioms.lean#L1-L7)
