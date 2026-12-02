# Kernel dependencies of the five public G theorems

**provenance: ai** · The five roots are the declarations in `grh/src/Main.lean` of G at `72fead102f663d5c7a407964a13dc0cf9d977207`. This census reads the private kernel environment of the owner's Lean 4.35.0 build. It records which constants occur in the elaborated terms. Human reading time and mathematical judgments have separate owner records. [Measured counts, toolchain and checksums](summary.json)

| File | How to read it |
|---|---|
| [nodes.tsv.gz](nodes.tsv.gz) | One row for each reachable declaration. Use its one-based ID to join the edges. The name is the full kernel name. The user name removes Lean's private module prefix. |
| [edges.tsv.gz](edges.tsv.gz) | Each row points from a declaration to one direct dependency. The roles on the same pair are joined by a vertical bar. |
| [unused_project.tsv.gz](unused_project.tsv.gz) | Every New or Lib kernel declaration in the imported project environment that no root reaches, including generated helpers. |
| [summary.json](summary.json) | Union and per-root counts, file identities, axiom sets, source-location availability, component counts, and the count of unused declarations in each project folder. |

**provenance: ai** · The probe takes the types of declarations from `env.checked` and applies Lean's `Expr.getUsedConstants` (including the structure name of a projection). A `type` edge comes from the type. A `value` edge comes from the definition, theorem proof or opaque value, using `allowOpaque := true`. A `structural` edge records the inductives in a mutual inductive family, their constructors, the inductive of a constructor, and the recursor's family, constructors and reduction-rule expressions. Type and value edges traverse imports down through Mathlib and the toolchain. The union traversal starts from the five public declarations. A separate walk from each root recovers the per-root totals. The union using type and value edges only contains 219,969 declarations. Structural edges add six Init and seven Mathlib declarations. The reached New and Lib sets are identical in both conventions. Each root's reachable axiom set is compared with the owner's axiom print. [Lean probe](../../targets/G/checks/ProofDAG.lean)

**provenance: ai** · The raw graph can contain cycles. For example, an inductive declaration lists its constructors and each constructor has a type depending on the inductive. For the DAG, identify rows with the same `component` and collapse them into one vertex. Every edge between distinct strongly connected components goes from a larger to a smaller component number. Self-dependencies stay in the raw edge table. The raw graph preserves local direction, whereas the component number gives a dependency order for the quotient. [Packaging and integrity checks](../../scripts/proof_dag.py)

**provenance: ai** · A source file under `grh/src/` belongs to G. The `packages/<name>/` prefix denotes a package at the revision recorded in G's Lake manifest. The prefix `lean4/src/lean/` denotes the pinned toolchain sources. A `declaration` range starts on the selected declaration name and ends at the end of the declaration, with one-based inclusive line numbers. A `parent` range identifies the nearest enclosing kernel name in the same module with an exported range. A `builtin-or-parent` range was recovered by Lean's general declaration-range lookup. A blank line field means a range was unavailable. Generated constants with a shared parent range have their own names and graph edges.

**provenance: ai** · `internal` is Lean's `Name.isInternal` flag. For New, Lib and the root project modules, `named_source_theorem` separately marks theorem constants with their own stored range whose name matches an explicit `theorem` or `lemma` at that position in the fixed source. This spelling check does not include theorem constants introduced by derived instances, generated proof helpers, aliases or other commands. Both classes remain available in the tables. The probe also checks the full imported project-module inventory against all `.lean` files under `grh/src` before computing unused New/Lib declarations.

**provenance: ai** · The measured union has 219,982 declarations and 9,715,003 direct pairs. Of the declarations, 132,949 have a direct stored range, 65,182 have a same-module parent range, and 21,851 have only a source file. For every unlocated name, the packager checked its defining module's compiled `.ilean` declaration index and searched the local source for an explicit declaration with a matching name. Across 3,193 affected modules there were zero matches. These include 281 project New and 336 project Lib constants, all with generated names such as `eq_1`, `hcongr_2`, `congr_simp` and `splitter`. Their generating tactics or later uses can have line numbers elsewhere. Those positions would not establish a line for the generated declaration itself.

**provenance: ai** · The probe wrote its completion receipt after visiting all five roots. The optional host timing wrapper printed 157.22 seconds and then returned an error while reading the restricted macOS clock-rate sysctl. The completion receipt, graph consistency checks, and independently recomputed axiom sets supply the graph evidence. The KH1 run has no peak-RSS measurement.

## Reproduce on the existing G build

**provenance: ai** · Use absolute paths for the local atlas, the pinned G checkout, the pinned toolchain installation and an empty writable scratch directory outside the build. Run the extraction with the already-installed `lake` and `lean` on the path. The source file is evaluated directly. Git file transport is sufficient. Raw JSON Lines can be large and belong in scratch. The last command validates the public tables and probe hash without access to the original build. It streams all 9,715,003 pairs, independently checks internal strong connectivity and the order of the quotient, and recomputes each root's count and axioms.

```sh
export PATH="$TOOLCHAIN/bin:$PATH" GIT_ALLOW_PROTOCOL=file GIT_NO_LAZY_FETCH=1
export ATLAS_DAG_OUT="$SCRATCH"
mkdir -p "$ATLAS_DAG_OUT"
(cd "$G/grh" && lake env lean -j1 --tstack=400000 "$ATLAS/targets/G/checks/ProofDAG.lean")
python3 "$ATLAS/scripts/proof_dag.py" --raw "$ATLAS_DAG_OUT" --g "$G" --toolchain "$TOOLCHAIN"
python3 "$ATLAS/scripts/proof_dag.py"
```
