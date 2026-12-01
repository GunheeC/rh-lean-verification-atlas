# 2026-W50 · Machine stage

Target G `72fead102f663d5c7a407964a13dc0cf9d977207` · Packet edition `c02e27f976a2c0bcad47e6fa6f1c4d328d796a984e31eaf0e3c95503d9023793`.

**Weekly gate** · not-run (awaiting completion of the owner's pinned G build).

[Machine evidence](machine.json) · [Packet metadata](meta.json)

## M0 · Source integrity

Passed at 2026-12-01T09:12:44Z. The checkout matched the target commit. All 19 cited range instances and the four top files matched the pin.

| Pinned file | SHA-256 |
|---|---|
| `grh/Challenge.lean` | `b729a3ccbc3290cf9d9356d8dd8009ad19b5bad10bb50d5a4711ff3d5133b055` |
| `grh/comparator.json` | `af227d4d6a09bd1449d297a745a7a28d1ecd22ecf85ec62deb2825bd0f164304` |
| `grh/src/Main.lean` | `40da180aea415129d3f2c2f374c6ba4606be91a199871efc84a1d19a67a17c6d` |
| `grh/src/Statements.lean` | `79ef7ca776e42abe1f46caee13ea09bd19f1e2d0b1620d8d5d200258f33b47bf` |

Upstream main · local tracking ref; freshness unknown. Observed commit: `72fead102f663d5c7a407964a13dc0cf9d977207`.

To repeat M0 from the atlas, supply the pinned local source repositories.

```
python3.11 scripts/machine_m0.py 2026-W50 --checkout G_CHECKOUT --mathlib MATHLIB_GIT --original O_ARCHIVE
```

Add `--record` to record a new observation.

## M1 · Declarations and kernel replay

[Declaration and input inventory](machine_inputs.json) · [Lean type output](M1_TYPES.md)

After the owner's pinned build finishes, run the offline weekly M1 command.

```
python3.11 scripts/machine_m1.py 2026-W50 --checkout G_CHECKOUT
```

Not run · awaiting completion of the owner's pinned G build.

## M2 · Monthly whole-development check

Not run · no monthly Linux/bubblewrap run recorded by this date.
Snapshot at the weekly M0 check (2026-12-01T09:12:44Z).

The monthly check uses a clean target build with pinned dependencies on Linux and sandboxed kernel replay. [Build history and reported upstream revision](../../targets/G/machine_checks.md) · [Current programme counters](../../PROGRESS.md)

[Weekly K1/K2 evidence](kernel.json) · [Kernel Arena proposal](../../targets/G/checks/KERNEL_ARENA.md)
