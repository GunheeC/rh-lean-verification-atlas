#!/usr/bin/env python3
"""Render a weekly English packet, or check committed packet/PDF pairs offline.

Build: Python with mistune>=2,<3, XeLaTeX (full TeX Live), and its fonts.
Check: Python standard library only. Run from any directory.
"""
import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import urljoin


ATLAS = Path(__file__).resolve().parents[1]
WEEK = re.compile(r"[0-9]{4}-W[0-5][0-9]")
WEB = "https://github.com/GunheeC/rh-lean-verification-atlas/blob/main/weekly/"
CODE_OR_SPAN = re.compile(r"(^```[^\n]*\n.*?^```[ \t]*$|`[^`\n]+`)", re.M | re.S)
MATH = re.compile(r"\$\$.*?\$\$|(?<!\\)\$(?!\s).*?(?<!\s)(?<!\\)\$", re.S)
ESCAPES = str.maketrans({
    "\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "#": r"\#", "%": r"\%",
    "&": r"\&", "_": r"\_", "^": r"\textasciicircum{}", "~": r"\textasciitilde{}", "$": r"\$",
})
PREAMBLE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[a4paper,left=18mm,right=18mm,top=20mm,bottom=20mm,headsep=6mm]{geometry}
\usepackage{fontspec,amsmath,mathtools,unicode-math,booktabs,tabularx,enumitem,fvextra,xcolor,titlesec,fancyhdr}
\setmainfont{texgyrepagella}[Extension=.otf,UprightFont=*-regular,BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]
\setsansfont{texgyreheros}[Extension=.otf,UprightFont=*-regular,BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]
\setmonofont{DejaVuSansMono.ttf}[Scale=0.92,BoldFont=DejaVuSansMono-Bold.ttf,ItalicFont=DejaVuSansMono-Oblique.ttf]
\newfontfamily\extramono{FreeMono.otf}[Scale=0.92]
\newcommand{\dividesglyph}{{\extramono ∣}}
\setmathfont{STIXTwoMath-Regular.otf}
\definecolor{navy}{HTML}{143E59}
\definecolor{sea}{HTML}{12605E}
\usepackage[colorlinks=true,linkcolor=sea,urlcolor=sea,pdfauthor={},pdfcreator={},pdftitle={Weekly verification packet, WEEK},pdfsubject={English source SHA-256 DIGEST}]{hyperref}
\pagestyle{fancy}\fancyhf{}\fancyhead[L]{\sffamily\small\color{navy} RH Lean Verification Atlas}\fancyhead[R]{\sffamily\small WEEK}\fancyfoot[R]{\sffamily\small\thepage}
\setlength{\headheight}{14pt}\renewcommand{\headrulewidth}{0.35pt}\setlength{\parindent}{0pt}\setlength{\parskip}{4pt plus 0.4pt minus 0.6pt}
\raggedbottom\emergencystretch=2em
\titleformat{\section}{\sffamily\bfseries\LARGE\color{navy}}{}{0pt}{}
\titleformat{\subsection}{\sffamily\bfseries\large\color{navy}}{}{0pt}{}
\titleformat{\subsubsection}{\sffamily\bfseries\normalsize\color{navy}}{}{0pt}{}
\titlespacing*{\section}{0pt}{0pt}{6pt}\titlespacing*{\subsection}{0pt}{9pt}{3pt}\titlespacing*{\subsubsection}{0pt}{7pt}{2pt}
\setlist{leftmargin=1.45em,nosep,topsep=2pt}
\DefineVerbatimEnvironment{LeanBlock}{Verbatim}{commandchars=§«»,breaklines=true,breakanywhere=true,breaksymbolleft={},breaksymbolright={},fontsize=\small,baselinestretch=0.98,formatcom=\color{navy},xleftmargin=0.6em}
\begin{document}
"""


class Renderer:
    """Render the Markdown nodes used by packets. Fail on unhandled content."""

    def __init__(self, week):
        self.web = WEB + week + "/"
        self.math = []

    def math_placeholder(self, match):
        self.math.append(match.group())
        return f"ZQMATH{len(self.math) - 1}QZ"

    def document(self, source, week, digest):
        import mistune
        if mistune.__version__.split(".")[0] != "2":
            raise ValueError("The packet renderer requires mistune>=2,<3")
        if "ZQMATH" in source:
            raise ValueError("Source contains the reserved marker ZQMATH")
        # Preserve TeX escapes in math without interpreting dollar signs in code.
        chunks = CODE_OR_SPAN.split(source)
        for index in range(0, len(chunks), 2):
            chunks[index] = MATH.sub(self.math_placeholder, chunks[index])
        parse = mistune.create_markdown(renderer="ast", plugins=["table"])
        nodes = parse("".join(chunks))
        body = "".join(self.node(node) for node in nodes)
        return PREAMBLE.replace("WEEK", week).replace("DIGEST", digest) + body + "\n\\end{document}\n"

    def prose(self, text):
        parts = re.split(r"(ZQMATH\d+QZ)", text)
        return "".join(self.math[int(p[6:-2])] if p.startswith("ZQMATH") else p.translate(ESCAPES)
                       for p in parts)

    def children(self, item):
        return "".join(self.node(node) for node in item.get("children", []))

    def table(self, item):
        head, body = item["children"]
        rows = [head["children"]] + [r["children"] for r in body["children"]]
        columns = "X" * len(rows[0])
        tex = [r"\begin{tabularx}{\linewidth}{@{}" + columns + r"@{}}\toprule"]
        for i, row in enumerate(rows):
            tex.append(" & ".join(self.children(cell) for cell in row) + r"\\")
            if i == 0:
                tex.append(r"\midrule")
        return "\n".join(tex) + "\n\\bottomrule\\end{tabularx}\n"

    def node(self, item):
        kind = item["type"]
        value = item.get("text", "")
        if kind in ("text", "escape"):
            return self.prose(value)
        if kind == "codespan":
            # Give long Lean names natural breakpoints in surrounding prose.
            words = re.split(r"([._/-])", value)
            pieces = [r"\allowbreak{}".join(w[i:i+13].translate(ESCAPES)
                                         for i in range(0, len(w), 13)) for w in words]
            return r"{\ttfamily\small " + r"\allowbreak{}".join(pieces) + "}"
        if kind == "heading":
            cmd = ("section", "subsection", "subsubsection")[min(item["level"], 3) - 1]
            return "\\" + cmd + "*{" + self.children(item) + "}\n"
        if kind in ("emphasis", "strong"):
            cmd = "emph" if kind == "emphasis" else "textbf"
            return "\\" + cmd + "{" + self.children(item) + "}"
        if kind == "link":
            url = urljoin(self.web, item["link"]).replace("%", r"\%").replace("#", r"\#")
            return r"\href{" + url + "}{" + self.children(item) + "}"
        if kind in ("block_text", "paragraph"):
            return self.children(item) + "\n\n"
        if kind in ("newline", "softbreak"):
            return " "
        if kind == "linebreak":
            return r"\\" + "\n"
        if kind in ("block_html", "inline_html"):
            # Keep the full question, source and excerpt together when paging.
            if re.fullmatch(r"\s*<!-- step G-\d+-S\d+ -->\s*", value):
                return r"\par\noindent\begin{minipage}{\linewidth}\setlength{\parskip}{4pt}" + "\n"
            if value.strip() == "<!-- /step -->":
                return r"\end{minipage}\par" + "\n"
            if re.fullmatch(r"\s*<!--.*?-->\s*", value, re.S):
                return ""
            if value.strip() in ("<br>", "<br/>", "<br />"):
                return r"\\"
            raise ValueError(f"Unrecognised packet HTML: {value}")
        if kind == "block_code":
            if any(c in value for c in "§«»"):
                raise ValueError("Lean excerpt contains a reserved Verbatim delimiter")
            # U+2223 is missing in DejaVu Sans Mono. FreeMono supplies this glyph.
            code = value.rstrip("\n").replace("∣", "§dividesglyph«»")
            return "\n\\begin{LeanBlock}\n" + code + "\n\\end{LeanBlock}\n"
        if kind in ("list", "block_quote"):
            env = "quote" if kind == "block_quote" else ("enumerate" if item.get("ordered") else "itemize")
            return "\\begin{" + env + "}\n" + self.children(item) + "\\end{" + env + "}\n"
        if kind == "list_item":
            return r"\item " + self.children(item).rstrip() + "\n"
        if kind in ("thematic_break", "blank_line"):
            return "\n"
        if kind == "table":
            return self.table(item)
        raise ValueError(f"Unsupported packet Markdown node: {kind}")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def manifest(markdown, pdf):
    return f"{digest(markdown)}  PACKET.md\n{digest(pdf)}  packet.pdf\n"


def build(folder):
    markdown = (folder / "PACKET.md").read_bytes()
    week = folder.name
    document = Renderer(week).document(markdown.decode(), week, digest(markdown))
    env = dict(os.environ, SOURCE_DATE_EPOCH="1795651200", FORCE_SOURCE_DATE="1")
    with tempfile.TemporaryDirectory() as directory:
        temp = Path(directory)
        (temp / "packet.tex").write_text(document, encoding="utf-8")
        job = subprocess.run(["xelatex", "-halt-on-error", "-no-shell-escape",
                              "-interaction=nonstopmode", "packet.tex"],
                             cwd=temp, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        log = job.stdout.decode(errors="replace")
        if job.returncode:
            raise ValueError(log[-2500:])
        layout_errors = [line for line in log.splitlines()
                         if "Missing character:" in line or "Overfull " in line]
        if layout_errors:
            raise ValueError("\n".join(layout_errors))
        pages = re.search(r"Output written on packet.pdf \((\d+) pages?\)", log)
        if not pages or int(pages[1]) > 12:
            raise ValueError("Expected a PDF of 1–12 pages")
        pdf = (temp / "packet.pdf").read_bytes()
    # The English hash is also included in PDF metadata for detached copies.
    (folder / "packet.pdf").write_bytes(pdf)
    (folder / "packet.sha256").write_text(manifest(markdown, pdf), encoding="ascii")
    print(f"{week}: rendered {pages[1]} A4 pages")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("week", nargs="?", help="ISO week, e.g. 2026-W49")
    parser.add_argument("--check", action="store_true", help="verify hashes without TeX or Mistune")
    args = parser.parse_args()
    weekly = ATLAS / "weekly"
    if args.week:
        if not WEEK.fullmatch(args.week):
            parser.error("expected YYYY-Www")
        folders = [weekly / args.week]
    elif args.check:
        folders = sorted(p for p in weekly.iterdir() if p.is_dir() and WEEK.fullmatch(p.name))
    else:
        parser.error("supply a week to build, or --check to verify all weeks")
    try:
        for folder in folders:
            if args.check:
                pair = manifest((folder / "PACKET.md").read_bytes(), (folder / "packet.pdf").read_bytes())
                if pair != (folder / "packet.sha256").read_text(encoding="ascii"):
                    raise ValueError(f"{folder.name}: packet Markdown or PDF changed; rebuild the PDF")
                print(f"{folder.name}: English packet and PDF match recorded hashes")
            else:
                build(folder)
    except (OSError, ValueError, ImportError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
