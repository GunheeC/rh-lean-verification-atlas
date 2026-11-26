"""Regenerate the W49 source crosswalk from the two source trees and a Mathlib Git object store."""
import argparse
import difflib
import hashlib
import re
import subprocess
from pathlib import Path

O = "40e56bab026552e089d7afcfeff08d2defb9c005"
G = "72fead102f663d5c7a407964a13dc0cf9d977207"
MO = "0df444a360eaa60ab8c11dca51a86af692955474"
MG = "56a005855ea17e0b0958f73ec801ae140b0a1679"
ORIGINAL = "leanprover-community/riemann-hypothesis"
READABLE = "lsernau/grh-lean"
MATHLIB = "leanprover-community/mathlib4"
FILES = {
    "Mathlib/NumberTheory/LSeries/RiemannZeta.lean": ("", """
        RiemannHypothesis riemannZeta completedRiemannZeta differentiableAt_riemannZeta
        analyticOn_riemannZeta zeta_eq_tsum_one_div_nat_add_one_cpow riemannZeta_residue_one
        riemannZeta_zero riemannZeta_neg_two_mul_nat_add_one riemannZeta_def_of_ne_zero
        completedRiemannZeta_one_sub
    """),
    "Mathlib/NumberTheory/Harmonic/ZetaAsymp.lean": ("", """
        riemannZeta_one riemannZeta_one_ne_zero
    """),
    "Mathlib/NumberTheory/LSeries/ZMod.lean": ("ZMod.", "LFunction"),
    "Mathlib/NumberTheory/LSeries/DirichletContinuation.lean": ("DirichletCharacter.", """
        LFunction LFunction_modOne_eq LFunction_eq_LSeries differentiableAt_LFunction
        LFunctionTrivChar_eq_mul_riemannZeta LFunctionTrivChar_residue_one LFunction_changeLevel
        gammaFactor completedLFunction LFunction_eq_completed_div_gammaFactor
        IsPrimitive.completedLFunction_one_sub
    """),
    "Mathlib/NumberTheory/DirichletCharacter/Basic.lean": ("DirichletCharacter.", """
        conductorSet conductor IsPrimitive
    """),
    "Mathlib/Analysis/SpecialFunctions/Gamma/Deligne.lean": ("Complex.", """
        Gammaℝ Gammaℝ_eq_zero_iff Gammaℝ_ne_zero_of_re_pos
    """),
}
PUBLIC = [
    "riemannHypothesis", "riemannZeta_eq_zero_re", "LFunction_ne_zero_of_half_lt_re",
    "LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive",
]
BLOBS = {
    O: {"Main.lean": "dbd5db70bc11b35f18fa5751216ab335321e7bfc",
        "Statements.lean": "1cd1bce93344065936b2b392b23306254e0785ef"},
    G: {"Main.lean": "1adf4187a938510363cdb0dde0a6d628ff39c600",
        "Statements.lean": "1cd1bce93344065936b2b392b23306254e0785ef"},
}


def source(tree, pin, file):
    raw = (tree / file).read_bytes()
    header = f"blob {len(raw)}\0".encode("ascii")
    if hashlib.sha1(header + raw).hexdigest() != BLOBS[pin][file]:
        raise ValueError(f"Incorrect {pin[:8]} blob for {file}")
    return raw.decode("utf-8")


def decl(contents, name):
    """Read one unindented Lean declaration in these pinned files, including its indented body."""
    short = name.split(".")[-1]
    matcher = re.compile(r"^(?:@\[[^\]]+\] )?(?:noncomputable )?(def|abbrev|theorem|lemma) "
                         + re.escape(short) + r"(?=[ :(]|$)")
    lines = contents.splitlines(keepends=True)
    (i, kind), = [(i, m[1]) for i, line in enumerate(lines) if (m := matcher.match(line))]
    end = i + 1
    while end < len(lines) and (lines[end].startswith((" ", "\t")) or not lines[end].strip()):
        end += 1
    while end > i and not lines[end - 1].strip():
        end -= 1
    full = "".join(lines[i:end])
    header = full.split(":=", 1)[0]
    return i + 1, end, kind, header, full


def link(repo, commit, path, start, end):
    return f"[{Path(path).name}:{start}–{end}](https://github.com/{repo}/blob/{commit}/{path}#L{start}-L{end})"


def render(original, readable, mathlib):
    old_s, new_s = (source(tree, rev, "Statements.lean") for tree, rev in [(original, O), (readable, G)])
    old_m, new_m = (source(tree, rev, "Main.lean") for tree, rev in [(original, O), (readable, G)])
    statement_diff = "".join(difflib.unified_diff(old_s.splitlines(True), new_s.splitlines(True)))
    if statement_diff:
        raise ValueError("The pinned Statements.lean files differ")
    statement_hash = hashlib.sha256(old_s.encode()).hexdigest()
    report = ["# W49 source comparison", "",
              f"Target O uses `{O}`. Target G uses `{G}`, readable edition `grh/`. "
              f"Their Mathlib pins are `{MO}` and `{MG}` respectively.", "",
              "## Public statements", "",
              f"The complete 16-line `Statements.lean` is identical, including its Mathlib import, "
              f"all four definitions, whitespace and final newline ({len(old_s.encode())} bytes, SHA-256 "
              f"`{statement_hash}`). "
              + link(ORIGINAL, O, "src/Statements.lean", 1, 16) + " · "
              + link(READABLE, G, "grh/src/Statements.lean", 1, 16), "",
              "The comparison takes the declaration from `theorem` through the type, ending immediately "
              "before the proof assignment. Each of the five headers agrees byte for byte. "
              "The right-hand proof terms differ for all five.", "",
              "| Declaration | O | G |", "|---|---|---|"]
    diffs = []
    headers = [[], []]
    for name in PUBLIC:
        old, new = decl(old_m, name), decl(new_m, name)
        if old[3] != new[3] or old[4] == new[4]:
            raise ValueError(f"Unexpected public source comparison for {name}")
        headers[0].append(old[3] + "\n")
        headers[1].append(new[3] + "\n")
        report.append(f"| `{name}` | {link(ORIGINAL, O, 'src/Main.lean', *old[:2])} "
                      f"| {link(READABLE, G, 'grh/src/Main.lean', *new[:2])} |")
    type_diff = "".join(difflib.unified_diff(*headers))
    canonical = "".join(headers[0]).encode()
    report.extend(["", f"Unified diff output for the complete statement file: {len(statement_diff.encode())} bytes. "
                   f"Unified diff output for the ordered public headers: {len(type_diff.encode())} bytes. "
                   f"SHA-256 of the five headers, each followed by LF, is `{hashlib.sha256(canonical).hexdigest()}`."])
    mathrows = []
    full_differences = 0
    for path, (prefix, names) in FILES.items():
        texts = [subprocess.check_output(["git", "-C", str(mathlib), "show", f"{pin}:{path}"])
                 .decode("utf-8") for pin in [MO, MG]]
        for name in names.split():
            a, b = (decl(text, name) for text in texts)
            if a[2] != b[2] or a[3] != b[3]:
                raise ValueError(f"Declaration header changed for {prefix}{name}")
            changed = a[4] != b[4]
            if changed:
                full_differences += 1
                d = difflib.unified_diff(a[4].splitlines(True), b[4].splitlines(True),
                                         f"O/{path} {prefix}{name}", f"G/{path} {prefix}{name}")
                diffs.extend(d)
            if changed and a[2] not in ("theorem", "lemma"):
                raise ValueError(f"Definition changed for {prefix}{name}")
            mathrows.append(f"| `{prefix}{name}` | {link(MATHLIB, MO, path, *a[:2])} "
                            f"| {link(MATHLIB, MG, path, *b[:2])} "
                            f"| {'Proof edit' if changed else 'Identical'} |")
    report.extend(["", "## Mathlib definitions and inputs", "",
        f"Across the {len(mathrows)} named declarations below, every selected definition body "
        "and theorem type agrees byte for byte. "
        f"{full_differences} selected proofs have a source edit. The links include full bodies. "
        "[Machine-generated unified diff](comparison.diff)", "",
        "An identical row compares the named declaration from its declaration line to its final body line. "
        "The extraction excludes preceding attributes on separate lines, docstrings, surrounding section "
        "commands, imports and transitive dependencies. Inline attributes are included. The changed proof "
        "rows have identical headers. This is a source comparison. Elaboration and the mathematical "
        "interpretation require separate checks.", "",
        "| Declaration | Mathlib O | Mathlib G | Body comparison |", "|---|---|---|---|", *mathrows,
        "", "## Reproduce", "",
        "Use Python 3, the two `src/` directories, and a Mathlib Git repository with both commits. "
        "Run from this packet directory. The script authenticates both project files by Git blob ID, "
        "reads the two Mathlib revisions with `git show`, and compares its outputs with the saved copies.",
        "", "```sh", "python3 comparison.py path/to/original/src path/to/grh-lean/grh/src path/to/mathlib4 --check",
        "```", "", "The unified diff uses coordinates relative to each extracted declaration. "
        "For the original line numbers use the two source links in its table row.", ""])
    return {"comparison.md": "\n".join(report), "comparison.diff": "".join(diffs)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("original_src", "readable_src", "mathlib_git"):
        parser.add_argument(arg, type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    files = render(args.original_src, args.readable_src, args.mathlib_git)
    for name, result in files.items():
        output = Path(__file__).resolve().parent / name
        if args.check:
            if output.read_bytes() != result.encode():
                raise SystemExit(f"Stale {name}")
        else:
            output.write_bytes(result.encode())


if __name__ == "__main__":
    main()
