"""Count Lean source lines in the readable edition. Pass its grh/ directory."""
import argparse
from pathlib import Path


def code_flags(source):
    """A physical line counts once if it contains text outside comments."""
    depth = 0
    quoted = False
    for line in source.splitlines():
        i = 0
        has_code = quoted
        while i < len(line):
            if depth:
                if line.startswith("/-", i):
                    depth += 1
                    i += 2
                elif line.startswith("-/", i):
                    depth -= 1
                    i += 2
                else:
                    i += 1
            elif quoted:
                if line[i] == "\\":
                    i += 2
                else:
                    quoted = line[i] != '"'
                    i += 1
            elif line.startswith("--", i):
                break
            elif line.startswith("/-", i):
                depth += 1
                i += 2
            else:
                has_code |= not line[i].isspace()
                quoted = line[i] == '"'
                i += 1
        yield has_code
    if depth or quoted:
        raise ValueError("Unclosed block comment or string")


def measure(files):
    physical = code = 0
    for path in files:
        flags = list(code_flags(path.read_text(encoding="utf-8")))
        physical += len(flags)
        code += sum(flags)
    return len(files), physical, code


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("grh", type=Path)
    src = parser.parse_args().grh / "src"
    groups = {
        "Lib": sorted((src / "Lib").rglob("*.lean")),
        "New + Main + Statements": sorted((src / "New").rglob("*.lean"))
        + [src / "Main.lean", src / "Statements.lean"],
    }
    print("group\tfiles\tphysical\tcode")
    for name, files in groups.items():
        print(name, *measure(files), sep="\t")
