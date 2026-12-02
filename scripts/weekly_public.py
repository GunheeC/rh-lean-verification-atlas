"""Render target G's public census from current weekly editions and owner records."""
from pathlib import Path
from datetime import date, timedelta
import json
import re

OWNER_NOTICE = "AI cross-reviewed; not a claim that RH is proved"
PROGRAMME_NOTICE = "Target G weekly programme · Target O historical atlas"
PROGRAMME_NOTICE_KO = "대상 G 주간 검증 · 대상 O 역사 판본"
START = "<!-- weekly:programme:start -->"
END = "<!-- weekly:programme:end -->"


def evidence_notice(path, historical):
    """Expected front notice for Markdown or the matching offline page."""
    path = Path(path)
    name = path.as_posix()
    if name in {"README.md", "index.html"}:
        return OWNER_NOTICE
    if name in {"STATUS.md", "STATUS.html", "OVERVIEW.md", "OVERVIEW.html",
                "PROGRESS.md", "PROGRESS.html", "dashboard/README.md", "dashboard/index.html"}:
        return PROGRAMME_NOTICE
    if name in {"README.ko.md", "README.ko.html", "docs/ko/README.md", "docs/ko/index.html",
                "docs/ko/STATUS.md", "docs/ko/STATUS.html", "docs/ko/OVERVIEW.md", "docs/ko/OVERVIEW.html"}:
        return PROGRAMME_NOTICE_KO
    if (path.parts[0] in {"weekly", "targets", "blueprint", "skeleton", "papers"} or name.startswith(("questions/weekly",
            "docs/plan/", "tools/kh2/", "docs/kernel/", "docs/feasibility/", "progress/GATES.", "progress/lib_matching.", "progress/kernel/", "progress/proof_dag/"))):
        return None
    return historical


def programme(counts, korean=False, prefix=""):
    checked, total = counts["checked_steps"], counts["total_steps"]
    lines, units, disputes = (counts[k] for k in ("covered_lines", "checked_units", "open_disputes"))
    if korean:
        title = "## 주간 검증 프로그램"
        intro = ("2026년 11월 30일부터 Gunhee Cho가 매주 대상 G의 읽기용 판 `grh/`에서 한 패킷씩 직접 검증할 계획이다. "
                 "패킷과 판정 기록지를 주별로 두고, 읽기를 마친 뒤 진행 상황을 한국어와 영어로 공개한다.")
        metrics = (f"지금까지 패킷에 수록한 {total}단계 중 소유자가 확인한 단계는 **{checked}개**다. "
                   f"확인된 단계가 인용한 G의 Lean 원문은 중복을 제외하고 {lines:,}줄이다. "
                   f"모든 단계가 확인된 단위는 {units}개, 열린 쟁점은 {disputes}건이다.")
        scope = "아래 기존 아틀라스와 v0.1.0 논문·블루프린트 PDF는 역사 자료인 대상 O를 다룬다."
        links = f"[주별 패킷과 기록]({prefix}weekly/README.ko.md) · [G의 환원 단계 지도]({prefix}targets/G/MAP.md) · [두 판본]({prefix}targets/README.md)"
    else:
        title = "## Weekly verification programme"
        intro = ("Starting 30 November 2026, Gunhee Cho plans to check one packet per week in the readable "
                 "`grh/` edition of target G. Packets and verdict forms are filed by week. Progress reports appear in English and Korean after the reading.")
        metrics = (f"The maintainer has checked **{checked} of {total}** steps currently specified in top-chain packets. "
                   f"The checked steps cover {lines:,} distinct Lean lines in target G. "
                   f"The record shows {units} fully checked units and {disputes} open disputes.")
        scope = "The earlier atlas and both v0.1.0 PDFs document target O, retained as the historical edition."
        links = f"[Packets, verdicts and reports]({prefix}weekly/README.md) · [Target G reduction map]({prefix}targets/G/MAP.md) · [Edition register]({prefix}targets/README.md)"
    return "\n\n".join((START, title, intro, metrics, scope + " " + links, END))


def update_programme(text, block):
    if text.count(START) != 1 or text.count(END) != 1 or text.index(END) < text.index(START):
        raise ValueError("Missing or duplicate weekly programme section")
    before, _, rest = text.partition(START)
    return before + block + rest.partition(END)[2]


def check_programme(text, block):
    """A rendered count must be inside its generated edition-specific section."""
    if update_programme(text, block) != text:
        raise ValueError("Stale target G weekly census")
    outside = text.partition(START)[0] + text.partition(END)[2]
    claims = (
        r"(?:the maintainer|Gunhee Cho) (?:has )?(?:personally )?(?:checked|verified|approved)\s+\**(?:\d+|one|zero|all)",
        r"(?:target G|G packet)\b[^.\n]{0,80}\b(?:human.checked|signed off|personally checked|approved)\b",
        r"(?:대상 G|소유자)[^.\n]{0,55}(?:확인한 단계는|단계를 확인했|단계를 검증했|단계가 확인되)",
        r"no human (?:has|sign.off)|no human, the author included|currently records zero human checks",
    )
    if any(re.search(pattern, outside, re.I) for pattern in claims):
        raise ValueError("Human-check claim outside the generated weekly census")


def dashboard_table(g):
    return [
        "## Target G weekly checks", "",
        "| Measure | Target G · maintainer |",
        "|---|---:|",
        f"| Checked steps / steps in current top-chain packets | {g['checked_steps']} / {g['total_steps']} |",
        f"| Distinct cited G Lean lines in checked steps | {g['covered_lines']:,} |",
        f"| Units with all current steps checked | {g['checked_units']} |",
        f"| Open disputes | {g['open_disputes']} |", "",
        "[Packets and owner records](../weekly/README.md) · [Target G map](../targets/G/MAP.md)", "",
        "## Target O historical units", "",
    ]


def week_index(root, metas, ko=False):
    headings = (["주간 (미국 중부)", "상태", "패킷 단위 → 지도 항목", "패킷", "인쇄본", "소유자 기록지", "기계 검사", "주간 기록", "주간 보고"]
                if ko else ["Week (US Central)", "Status", "Packet unit → map topics", "Packet", "Print", "Owner’s form", "Machine", "Weekly log", "Weekly report"])
    target = json.loads((root / "targets/targets.json").read_bytes())["targets"]["G"]
    topics = target.get("packet_topic_units", {})
    rows = [headings, ["---"] * len(headings)]
    for week, meta in sorted(metas.items()):
        monday = date.fromisocalendar(int(week[:4]), int(week[-2:]), 1)
        sunday = monday + timedelta(days=6)
        name = "PACKET.ko.md" if ko else "PACKET.md"
        heading = (root / "weekly" / week / name).read_text().splitlines()[0].removeprefix("# ")
        title = heading.split(" · ", 1)[-1].replace("|", "\\|")
        report = "REPORT.ko.md" if ko else "REPORT.md"
        result = (f"[{week}]({week}/{report})" if meta["status"] == "recorded" else "—")
        log = "LOG.ko.md" if ko else "LOG.md"
        def optional_link(filename, label):
            return f"[{label}]({week}/{filename})" if (root/"weekly"/week/filename).is_file() else "—"
        unit_topics = []
        for unit in meta["units"]:
            mapped = topics.get(unit, [unit])
            links = ", ".join(f"[{topic}](../targets/G/MAP.md#{topic.lower()})" for topic in mapped)
            unit_topics.append(f"{unit} → {links}" if unit in topics else links)
        pdf_links = [f"[{'영어 PDF' if ko else 'EN PDF'}]({week}/packet.pdf)"]
        if (root/"weekly"/week/"packet.ko.pdf").is_file():
            pdf_links.append(f"[{'한국어 PDF' if ko else 'KO PDF'}]({week}/packet.ko.pdf)")
        rows.append([f"{week} · {monday:%m-%d}–{sunday:%m-%d}", meta["status"], ", ".join(unit_topics), f"[{title}]({week}/{name})",
                     " · ".join(pdf_links), f"[{week}]({week}/VERDICTS.md)", optional_link("MACHINE.md", "M0/M1/M2"),
                     optional_link(log, week), result])
    return "\n".join("| " + " | ".join(row) + " |" for row in rows)
