"""Generate bilingual week-end reports from the recorded owner submissions."""
import argparse

from weekly_records import (ROOT, get_metas, load_records, question_outputs, require,
                            safe_text, second_readers, summarize, week_name, write_atomic)


def write_reports(root, week, metas, records, resolutions):
    here = [entry for entry in records if entry[1]["week"] == week]
    require(here, "Week-end reports require a recorded owner form")
    before = [e for e in records if e[1]["week"] < week]
    earlier = {k: v for k, v in metas.items() if k <= week}
    # Use the same inventory for both columns; extensions to the top chain do not
    # count as owner activity in the week. Both figures use current text editions.
    pre, _ = summarize(earlier, before, resolutions)
    post, states = summarize(earlier, before + here, resolutions)
    next_week = next((w for w in sorted(metas) if w > week), None)
    questions = question_outputs(root, metas, here, resolutions)
    labels = {"checked_steps": ("Human-checked steps", "사람이 확인한 단계"),
              "total_steps": ("Catalogued top-chain steps", "등록된 상위 경로 단계"),
              "covered_lines": ("Distinct cited target-G Lean lines", "인용한 대상 G Lean 줄의 합집합"),
              "checked_units": ("Units fully checked by the maintainer", "소유자가 전 단계를 확인한 단위"),
              "open_disputes": ("Open disputes", "열린 이의 건수")}
    for ko in (False, True):
        l = int(ko)
        lines = [f"# {week} · " + ("주간 검증 보고" if ko else "Weekly verification report"), "",
                 ("같은 등록 단계와 현재 판본을 기준으로 이번 주 판정을 적용하기 전후를 집계했다."
                  if ko else "Both columns use the same step inventory through this week and its current text editions."), "",
                 "| 항목 | 이전 | 이후 |" if ko else "| Measure | Before | After |", "|---|---:|---:|"]
        lines.extend(f"| {title[l]} | {pre[k]} | {post[k]} |" for k, title in labels.items())
        for name, r in here:
            lines.extend(["", f"## {r['unit']} · {r['date']}", "", f"[{name}](../../signoffs/records/{name})", "",
                          "| 단계 | 소유자 판정 | 기록 시간(분) | 비고 | 현재 상태 |" if ko else
                          "| Step | Owner verdict | Logged minutes | Notes | Current state |", "|---|---|---:|---|---|"])
            for sid, row in r["rows"].items():
                minutes = row.get("time_minutes", "—")
                lines.append(f"| {sid} | {row['verdict']} | {minutes} | {safe_text(row['notes'])} | {states.get(sid, 'superseded')} |")
        lines.extend(["", "## 제기된 질문" if ko else "## Questions raised", ""])
        if questions:
            lines.extend(f"- [{p.stem}](../../questions/weekly/{p.name})" for p in questions)
        else:
            lines.append("없음." if ko else "None.")
        lines.extend(["", "## 다음 패킷" if ko else "## Next packet", ""])
        if next_week:
            dest = "PACKET.ko.md" if ko else "PACKET.md"
            lines.append(f"[{next_week} · {', '.join(metas[next_week]['units'])}](../{next_week}/{dest})")
        else:
            lines.append("다음 패킷이 아직 등록되지 않았다." if ko else "The next packet has not yet been catalogued.")
        out = root / "weekly" / week / ("REPORT.ko.md" if ko else "REPORT.md")
        write_atomic(out, ("\n".join(lines) + "\n").encode())


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("week")
    args = p.parse_args()
    try:
        week = week_name(args.week)
        metas = get_metas(ROOT)
        require(metas[week]["status"] == "recorded", "Week is not recorded")
        records = load_records(ROOT, metas)
        write_reports(ROOT, week, metas, records, second_readers(ROOT, records))
    except (ValueError, KeyError, OSError, TypeError) as err:
        p.exit(1, f"Weekly report: {err}\n")


if __name__ == "__main__":
    main()
