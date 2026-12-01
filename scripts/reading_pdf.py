#!/usr/bin/env python3
"""Lay out reading documents directly in PDF and verify their visible Unicode text.

The caller supplies the same semantic paragraphs it uses for its source document.
Only a rebuild needs ReportLab, pypdf and the open TrueType fonts below.
"""
from functools import lru_cache
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from xml.sax.saxutils import escape, quoteattr


def runtime():
    if importlib.util.find_spec("reportlab") and importlib.util.find_spec("pypdf"):
        return sys.executable
    candidates = [os.environ.get("ATLAS_PDF_PYTHON"), os.environ.get("CODEX_PRIMARY_RUNTIME_PYTHON"),
                  Path.home() / ".cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python"]
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return os.fspath(candidate)
    raise ValueError("Rendering a new reading PDF needs a Python with ReportLab and pypdf (ATLAS_PDF_PYTHON).")


def render_reading_pdf(blocks, title, attachments):
    """Return PDF bytes. Blocks = (kind, text[, URL]), attachments = {name: bytes}."""
    with tempfile.TemporaryDirectory(prefix="atlas-reading-pdf-") as work:
        folder = Path(work)
        for name, content in attachments.items():
            if Path(name).name != name:
                raise ValueError("Attachment names must be plain filenames")
            (folder / name).write_bytes(content)
        (folder / "job.json").write_text(json.dumps([title, list(blocks), list(attachments)], ensure_ascii=False))
        env = os.environ.copy()
        mpl = importlib.util.find_spec("matplotlib")
        if mpl and mpl.origin:
            env.setdefault("ATLAS_PDF_STIX_DIR", str(Path(mpl.origin).parent / "mpl-data/fonts/ttf"))
        proc = subprocess.run([runtime(), str(Path(__file__).resolve()), str(folder)],
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
        if proc.returncode:
            raise ValueError("Reading PDF renderer failed:\n" + proc.stdout[-4000:])
        print(proc.stdout.strip())
        return (folder / "rendered.pdf").read_bytes()


def font_path(filename, family):
    for override in (os.environ.get("ATLAS_PDF_FONT_DIR"), os.environ.get("ATLAS_PDF_STIX_DIR")):
        if override and (Path(override) / filename).is_file():
            return str(Path(override) / filename)
    # File discovery only. Neither tool performs any typesetting.
    for tool, arguments in [("kpsewhich", [filename]), ("fc-match", ["-f", "%{file}", family])]:
        if shutil.which(tool):
            result = subprocess.run([tool, *arguments], capture_output=True, text=True)
            name = result.stdout.strip()
            if name and Path(name).name == filename:
                return name
    raise ValueError(f"Missing TrueType font {filename} (ATLAS_PDF_FONT_DIR)")


def draw(folder):
    from pypdf import PdfReader, PdfWriter
    from reportlab import rl_config
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_LEFT
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics, ttfonts
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import SimpleDocTemplate, Paragraph, PageBreak

    title, blocks, attachments = json.loads((folder / "job.json").read_text())
    rl_config.invariant = 1
    # Keep compressed page content binary. ASCII85 creates spurious contact
    # strings in random-looking printable bytes seen by raw-file privacy scans.
    rl_config.useA85 = 0
    # ToUnicode maps store UTF-16BE code units, including surrogate pairs for
    # supplementary-plane Lean identifiers. Older ReportLab emits a scalar there.
    cmap = ttfonts.makeToUnicodeCMap

    def utf16_cmap(fontname, subset):
        return re.sub(r"<([0-9A-F]{5,6})>", lambda m: "<" + chr(int(m[1], 16)).encode("utf-16be").hex().upper() + ">",
                      cmap(fontname, subset))

    ttfonts.makeToUnicodeCMap = utf16_cmap
    font_specs = {"serif": ("FreeSerif.ttf", "FreeSerif"), "bold": ("FreeSerifBold.ttf", "FreeSerif:style=Bold"),
                  "code": ("FreeMono.ttf", "FreeMono"), "sans": ("DejaVuSans.ttf", "DejaVu Sans"),
                  "ko": ("UnBatang.ttf", "UnBatang"), "math": ("STIXGeneral.ttf", "STIXGeneral")}
    glyphs = {}
    for name, (filename, family) in font_specs.items():
        font = TTFont(name, font_path(filename, family))
        pdfmetrics.registerFont(font)
        glyphs[name] = font.face.charToGlyph

    @lru_cache(maxsize=None)
    def font_char(base, ch):
        for name in dict.fromkeys((base, "serif", "sans", "ko", "code", "math")):
            if ch.isspace() or glyphs[name].get(ord(ch)):
                return name
        raise ValueError(f"No readable glyph for U+{ord(ch):04X} {ch} in source document")

    def formatted(value, base):
        runs = []
        for ch in value:
            name = font_char(base, ch)
            if not runs or runs[-1][0] != name:
                runs.append((name, []))
            runs[-1][1].append(ch)
        return "".join(f'<font name="{name}">{escape("".join(chars)).replace(chr(10), "<br/>")}</font>'
                       for name, chars in runs)

    def style(name, font, size, lead, **kwargs):
        return ParagraphStyle(name, fontName=font, fontSize=size, leading=lead, alignment=TA_LEFT,
                              textColor=colors.HexColor("#1a2830"), splitLongWords=True, **kwargs)

    styles = {
        "title": style("title", "bold", 21, 25, spaceBefore=12, spaceAfter=12, keepWithNext=True),
        "heading": style("heading", "bold", 15, 19, spaceBefore=14, spaceAfter=7, keepWithNext=True),
        "subhead": style("subhead", "bold", 11.5, 15, spaceBefore=7, spaceAfter=4, keepWithNext=True),
        "paragraph": style("paragraph", "serif", 10.5, 14, spaceAfter=7),
        "code": style("code", "code", 8.0, 10.8, spaceAfter=5, leftIndent=8),
        "link": style("link", "sans", 8.2, 11.4, spaceAfter=3, leftIndent=8),
    }
    flow = []
    expected = []
    # ReportLab collapses paragraph whitespace. Preserve logical lines in excerpts.
    for kind, value, *url in blocks:
        if kind == "pagebreak":
            flow.append(PageBreak())
            continue
        spec = styles[kind]
        value = value.strip()
        if not value:
            continue
        body = formatted(value, spec.fontName)
        if url and url[0]:
            body = f'<a href={quoteattr(url[0])} color="#174c65">{body}</a>'
        flow.append(Paragraph(body, spec))
        expected.append(value)
    output = io.BytesIO()
    doc = SimpleDocTemplate(output, pagesize=A4, leftMargin=57, rightMargin=52,
                            topMargin=47, bottomMargin=45, title=title, author="OpenAI Codex (AI draft)")

    def running_page(canvas, doc):
        canvas.saveState()
        canvas.setFont("sans", 8)
        canvas.setFillColor(colors.HexColor("#536569"))
        canvas.drawRightString(A4[0] - 52, 25, f"Page {doc.page}")
        canvas.restoreState()

    doc.build(flow, onFirstPage=running_page, onLaterPages=running_page)
    writer = PdfWriter(clone_from=PdfReader(io.BytesIO(output.getvalue())))
    for name in attachments:
        writer.add_attachment(name, (folder / name).read_bytes())
    path = folder / "rendered.pdf"
    with path.open("wb") as handle:
        writer.write(handle)
    check = PdfReader(path)
    for name in attachments:
        if (folder / name).read_bytes() not in check.attachments.get(name, []):
            raise ValueError(f"PDF does not carry {name}")
    # The attachment and digest cannot establish that the reader sees the proofs.
    # Audit the full sequence of visible paragraphs, stripped only of layout spaces.
    def normalized(s):
        return "".join(unicodedata.normalize("NFKC", s).split())
    visible = []
    for i, page in enumerate(check.pages, 1):
        value = page.extract_text().replace(f"Page {i}\n", "", 1)
        visible.append(value)
    actual = normalized("".join(visible))
    pos = 0
    for value in expected:
        visible_para = normalized(value)
        if not actual.startswith(visible_para, pos):
            mismatch = next((j for j, pair in enumerate(zip(visible_para, actual[pos:])) if pair[0] != pair[1]), 0)
            a = max(mismatch - 12, 0)
            raise ValueError(f"Visible paragraph differs: expected {visible_para[a:mismatch+45]!r}, "
                             f"read {actual[pos+a:pos+mismatch+45]!r}")
        pos += len(visible_para)
    if pos != len(actual):
        raise ValueError("Unexpected trailing PDF content")
    print(f"Verified {len(expected)} visible text blocks across {len(check.pages)} PDF pages.")


if __name__ == "__main__":
    draw(Path(sys.argv[1]))
