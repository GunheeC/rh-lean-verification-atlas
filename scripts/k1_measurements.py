"""Validate the bounded native K1 measurements, independently of monthly rebuilds."""
from datetime import datetime
import math
from pathlib import Path
import re
from zoneinfo import ZoneInfo

from k1_macos import LIMIT, checker_commands
from weekly_records import ROOT, digest, read_json, require


RECEIPT = Path("targets/G/checks/K1.json")


def metered(row):
    seconds, rss = row["wall_seconds"], row["peak_rss_bytes"]
    return (type(seconds) in (int, float) and math.isfinite(seconds) and seconds >= 0 and
            type(rss) is int and rss > 0)


def largest_rss(row):
    return max(row["peak_rss_bytes"], row.get("group_rss_sample_peak_bytes", 0))


def validate_k1(root, receipt):
    target = read_json(root / "targets/targets.json")["targets"]["G"]
    require(receipt["schema_version"] == 1 and receipt["provenance"] == "ai" and
            receipt["target_commit"] == target["commit"] and receipt["mathlib_commit"] == target["mathlib_commit"] and
            receipt["toolchain"] == "leanprover/lean4:" + target["lean"], "Wrong K1 version, provenance or pin")
    end = datetime.fromisoformat(receipt["completed_at"])
    require(end.utcoffset() is not None and end.astimezone(ZoneInfo("America/Chicago")).date().isoformat() == receipt["date"],
            "K1 date differs from the completion date in Chicago")
    limit = receipt["rss_limit_bytes"]
    require(limit == LIMIT, "Wrong K1 stop threshold")
    require(type(receipt["host"].get("memory_bytes")) is int and receipt["host"]["memory_bytes"] > 0,
            "Missing K1 host memory")
    export = receipt["export"]
    require(export["roots"] == ["Main"] and export["command"] == ["leanexport", "Main"] and
            export["scope"] == "all-exportable-declarations" and
            not export.get("selected_constants") and export["status"] in {"completed", "failed", "resource-limit"} and metered(export),
            "Invalid Main export scope or measurements")
    if export["status"] == "resource-limit":
        require(largest_rss(export) > limit, "Export needs evidence of exceeding the RSS limit")
    if export["status"] == "completed":
        require(type(export["size_bytes"]) is int and export["size_bytes"] > 0 and
                isinstance(export["sha256"], str) and re.fullmatch(r"[0-9a-f]{64}", export["sha256"]),
                "Completed Main export needs its size and SHA-256")
    else:
        require(export["size_bytes"] is None and export["sha256"] is None,
                "Incomplete Main export cannot have a final artifact digest")
    rows = receipt["measurements"]
    require([(r["name"], r["command"]) for r in rows] == checker_commands(),
            "K1 inventory, commands or export inputs differ from the pinned plan")
    for row in rows:
        name, status = row["name"], row["status"]
        require(status in {"passed", "failed", "incomplete", "not-run", "unavailable", "resource-limit"},
                f"{name}: unknown checker status")
        if status == "not-run":
            require(all(row[k] is None for k in ("exit_code", "peak_rss_bytes", "wall_seconds")),
                    f"{name}: unrun checker has measurements")
        elif status == "incomplete":
            seconds, code = row["wall_seconds"], row["exit_code"]
            require(export["status"] == "completed" and type(seconds) in (float, int)
                    and math.isfinite(seconds) and seconds > 0,
                    f"{name}: an interrupted replay requires a completed input and observed runtime")
            require(code is None or (type(code) is int and code != 0), f"{name}: checker outcome disagrees with exit code")
            peak, observed = row["peak_rss_bytes"], row.get("observed_peak_rss_bytes")
            if peak is not None:
                require(type(peak) is int and 0 < peak <= limit, f"{name}: invalid interrupted process peak")
            if observed is not None or peak is None:
                require(type(observed) is int and 0 < observed <= limit, f"{name}: missing sampled RSS")
                start = datetime.fromisoformat(row["rss_observation_started_at"])
                end = datetime.fromisoformat(row["rss_observation_ended_at"])
                require(start.utcoffset() is not None and end.utcoffset() is not None and
                        start <= end and (end - start).total_seconds() <= seconds + 1,
                        f"{name}: invalid RSS sampling interval")
        else:
            require(row["command"] and metered(row) and type(row["exit_code"]) is int,
                    f"{name}: missing checker command or measurements")
            require(status == "resource-limit" or (row["exit_code"] == 0) == (status == "passed"),
                    f"{name}: checker outcome disagrees with exit code")
            if status == "resource-limit":
                require(largest_rss(row) > limit, f"{name}: missing evidence of exceeding the RSS limit")
            else:
                require(largest_rss(row) <= limit, f"{name}: unrecorded RSS limit crossing")
        if status == "passed":
            require(row["cause"] is None, f"{name}: unexpected failure reason for passing checker")
            require(export["status"] == "completed", f"{name}: checker passed without its Main export")
        else:
            require(isinstance(row["cause"], str) and row["cause"].strip(), f"{name}: missing checker outcome reason")
    if rows[-1]["status"] != "not-run":
        require(all(r["status"] in {"passed", "failed"} and largest_rss(r) <= limit
                    for r in rows[1:-1]), "Paranoid run requires all individual checks to fit")
    complete = export["status"] == "completed" and all(r["status"] == "passed" for r in rows)
    require(receipt["status"] == ("passed" if complete else "partial"), "K1 aggregate overstates or understates measured coverage")


def native_summary(root):
    path = root / RECEIPT
    record = read_json(path)
    validate_k1(root, record)
    # The packet preserves a digest of the complete commands, host and export evidence.
    checkers = [{"checker": row["name"], "status": row["status"], "exit": row["exit_code"],
                 "elapsed_seconds": row["wall_seconds"], "peak_rss_bytes": row["peak_rss_bytes"],
                 "reason": row["cause"]} for row in record["measurements"]]
    for checker, row in zip(checkers, record["measurements"]):
        if row.get("observed_peak_rss_bytes") is not None:
            for key in ("observed_peak_rss_bytes", "rss_observation_started_at", "rss_observation_ended_at"):
                checker[key] = row[key]
        if "prior_sparse_rss_observations" in row:
            checker["prior_sparse_rss_observations"] = row["prior_sparse_rss_observations"]
    return record["date"], {"status": record["status"], "measured_at": record["completed_at"],
                            "method": "bounded-native", "evidence": RECEIPT.as_posix(),
                            "sha256": digest(path.read_bytes()), "rss_limit_bytes": record["rss_limit_bytes"],
                            "export": {key: record["export"][key] for key in
                                       ("status", "scope", "sha256", "size_bytes", "wall_seconds", "peak_rss_bytes")},
                            "checkers": checkers}


if __name__ == "__main__":
    day, result = native_summary(ROOT)
    print(f"K1 {day}: {result['status']}, {len(result['checkers'])} recorded checker outcomes, SHA-256 {result['sha256']}")
