"""Render the measured Main-export checker outcomes from their dated K1 receipt."""
import argparse
from pathlib import Path

from k1_measurements import RECEIPT, validate_k1
from weekly_records import ROOT, read_json, require, write_atomic


def number(value, style):
    return "—" if value is None else format(value, style)


def render(record):
    export, host = record["export"], record["host"]
    lines = [
        "# K1 · Main export replay on Darwin", "",
        f"Observation {record['date']} · provenance: ai", "",
        f"The target is the readable G tree at `{record['target_commit']}` with Mathlib "
        f"`{record['mathlib_commit']}` and `{record['toolchain']}`. Its owner-built Main module "
        f"supplies the native exporter. The host is {host['model']}, {host['architecture']}, "
        f"{host['os']}, with {host['memory_bytes']:,} bytes of RAM. [provenance: ai]",
        "", "## Common input", "",
    ]
    if export["status"] == "completed":
        lines.append(
            "The pinned `leanexport Main` command wrote the exportable non-internal constants "
            "in the Main environment together with their dependencies. The completed NDJSON "
            f"has **{export['size_bytes']:,} bytes**, SHA-256 `{export['sha256']}`. "
            f"Export preparation took {export['wall_seconds']:.3f} wall seconds and peaked at "
            f"{export['peak_rss_bytes']:,} bytes RSS. The private run retained this input outside "
            "Git history. Each direct kernel received the same bytes. [provenance: ai]"
        )
    else:
        lines.append(
            f"The `leanexport Main` attempt ended with status **{export['status']}** after "
            f"{export['wall_seconds']:.3f} seconds, with {export['peak_rss_bytes']:,} bytes "
            f"peak RSS. The incomplete stream contains {export['partial_size_bytes']:,} bytes. "
            "A complete Main export was unavailable. [provenance: ai]"
        )
    lines += [
        "", "## Measurements", "",
        "The native checker commands follow the pinned Lake arguments and run one at a time. "
        f"The stop threshold is {record['rss_limit_bytes']:,} bytes per process group. "
        "A resource-limit result records the project’s “exceeded 32 GB machine” label. "
        "The exit column gives the checker’s own process exit or negative signal number. "
        "An interrupted replay leaves acceptance undetermined. [provenance: ai]", "",
        "| Command | Result | Wall (s) | Lifetime peak RSS (bytes) | Observed peak RSS¹ (bytes) | Process exit |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for row in record["measurements"]:
        args = " ".join(row["command"])
        lines.append(f"| `{args}` | {row['status']} | {number(row['wall_seconds'], '.3f')} | "
                     f"{number(row['peak_rss_bytes'], ',')} | {number(row.get('observed_peak_rss_bytes'), ',')} | "
                     f"{number(row['exit_code'], 'd')} |")
    lines += ["", "¹ The observed peak is the largest recorded RSS sample when lifetime process accounting is "
              "unavailable. It gives a lower bound on the lifetime peak. [provenance: ai]"]
    nanoda = next(r for r in record["measurements"] if r["name"] == "nanoda")
    if nanoda["status"] != "not-run":
        lines += ["", "Nanoda used Lake’s four-thread configuration, the three standard permitted axioms, "
                  "natural-number and string extensions, and the common Main file. Lake sets "
                  "`unpermitted_axiom_hard_error` to false. [provenance: ai]"]
    deferred = all(r["status"] == "not-run" and "M2" in r["cause"] for r in record["measurements"][3:6])
    if deferred:
        lines += ["", "The owner scheduled lean4lean, con-leche and con-ron for the monthly M2 run "
                  "on Linux. Their blank measurements are deliberate. [provenance: ai]"]
    if nanoda["status"] == "incomplete":
        lines += ["", "Nanoda’s elapsed time covers its run up to interruption. "
                  "Its proof-checking outcome is undetermined. [provenance: ai]"]
        if nanoda.get("observed_peak_rss_bytes") is not None:
            lines += ["", f"The recorded RSS observation window is {nanoda['rss_observation_started_at']} "
                      f"through {nanoda['rss_observation_ended_at']}. The original supervisor did not return "
                      "the child's lifetime peak or exit status. [provenance: ai]"]
        if early := nanoda.get("earlier_sparse_rss_observation"):
            lines += ["", f"An earlier spot observation at {early['observed_at']} recorded "
                      f"{early['rounded_decimal_gigabytes']:.2f} GB (decimal, rounded). [provenance: ai]"]
    for row in record["measurements"]:
        if row["cause"]:
            cause = row["cause"]
            if deferred and row["name"] in ("lean4lean", "con-leche", "con-ron"):
                cause = "Scheduled for measurement during monthly M2 on Linux."
            lines += ["", f"**{row['name']}** — {cause} [provenance: ai]"]
    plan = " --through-nanoda" if deferred else ""
    if deferred and nanoda["status"] == "incomplete":
        plan += f" --nanoda-time-limit {round(nanoda['wall_seconds'])}"
    lines += [
        "",
        "Each standalone replay tests the saved bytes. Lake’s secure wrapper requires Linux namespaces "
        "and bubblewrap. Its isolation and its scan of axiom uses cover additional properties. Monthly "
        "M2 and the five public theorems’ axiom inventories have separate receipts. [provenance: ai]",
    ]
    attempted = [export, *[r for r in record["measurements"] if r["exit_code"] is not None]]
    if any(r.get("time_l_clockrate_denied") for r in attempted):
        lines += [
            "",
            "Every attempted command ran under `/usr/bin/time -l`. This host denied access to "
            "`kern.clockrate` while BSD time formatted its extended statistics. The table uses the "
            "child’s monotonic wall time and the Darwin kernel’s wait4 maximum resident set size in "
            "bytes when available. The receipt preserves BSD time’s outer wall measurement and exit code "
            "for runs where it completed. [provenance: ai]",
        ]
    lines += [
        "",
        f"The watchdog sampled each process group every {record['sampling_interval_seconds']:.2f} seconds "
        "using Darwin libproc. It sent SIGKILL when total sampled resident memory exceeded the budget. "
        "The receipt gives the highest group sample separately. The tabulated process wall time includes "
        "up to one polling interval of latency. Each checker timing excludes input preparation and hashing. "
        "[provenance: ai]",
        "",
        "The round-14b export used the existing Main olean. Its preparation temporarily paused to give "
        "the weekly M1 checks more memory. Individual checker measurements started after M1 finished. "
        "[provenance: ai]",
        "",
        "## Reproduction", "",
        "Point the runner at the pinned checkout, the installed toolchain bin directory, and a fresh private "
        "directory with space for the export. W49 and W50 bind this dated receipt by SHA-256. Preserve "
        "the receipt and supply a new output path for later measurements. [provenance: ai]",
        "", "```sh",
        "python3 scripts/k1_macos.py --checkout /path/to/grh-lean --bin /path/to/pinned-toolchain/bin \\",
        "  --work /path/to/private/run --output /path/to/private/K1.json" + plan,
        "python3 scripts/k1_report.py --check",
        "```", "",
        "[Machine-readable receipt](K1.json) · [macOS runner](../../../scripts/k1_macos.py) · "
        "[Kernel Arena proposal](KERNEL_ARENA.md)", "",
    ]
    if deferred and nanoda["status"] == "incomplete":
        lines += ["The replay command uses the observed whole-run duration rounded to a second. "
                  "On the original run, the owner set the additional 20-minute limit after Nanoda had "
                  "already started. [provenance: ai]", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    record = read_json(args.root / RECEIPT)
    validate_k1(args.root, record)
    text = render(record).encode()
    path = (args.root / RECEIPT).with_suffix(".md")
    if args.check:
        require(path.read_bytes() == text, "K1.md differs from the dated measurements")
    else:
        write_atomic(path, text)
    print(f"{record['date']} · {len(record['measurements'])} K1 outcomes rendered from the verified receipt")


if __name__ == "__main__":
    main()
