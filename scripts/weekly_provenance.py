"""Replay owner-authored GitHub form evidence against reachable local Git history."""
import json
import re
import subprocess

from signoff_yaml import pairs
from weekly_records import digest, iso_date, require, validate_meta


def git(root, *args):
    result = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    require(result.returncode == 0, "Cannot verify Git owner provenance; a complete reachable local history is required")
    return result.stdout


def authorized(name, email):
    return (name.casefold() in {"gunhee cho", "gunheec"} and
            (email.casefold() in {"wvx17@txstate.edu", "geonhee@transcendq.com"} or
             re.fullmatch(r"(?:[0-9]+\+)?gunheec@users\.noreply\.github\.com", email.casefold())))


def owner_commit(root, folder, commit, raw, meta):
    require((root / ".git").exists(), "A Git-provenance record requires a complete local Git checkout")
    require(re.fullmatch(r"[0-9a-f]{40}", commit), "Use the full 40-character owner commit")
    git(root, "merge-base", "--is-ancestor", commit, "HEAD")
    path = (folder / "VERDICTS.md").relative_to(root).as_posix()
    require(git(root, "show", f"{commit}:{path}") == raw, "The committed owner form differs from this form")
    where = folder.relative_to(root).as_posix()
    committed = json.loads(git(root, "show", f"{commit}:{where}/meta.json"), object_pairs_hook=pairs)
    validate_meta(committed, folder.name)
    require(committed["edition_sha256"] == meta["edition_sha256"], "Commit attests a different packet edition")
    for filename, sha in committed["packet_sha256"].items():
        require(digest(git(root, "show", f"{commit}:{where}/{filename}")) == sha,
                "Committed packet content differs from the owner's edition")
    author, email, day, parents = git(root, "show", "-s", "--format=%an%x00%ae%x00%aI%x00%P", commit).decode().strip().split("\x00")
    require(authorized(author, email),
            "The commit's author identity does not match the owner's public identity")
    # A merge or later unrelated owner commit containing another person's form is insufficient.
    require(len(parents.split()) == 1, "Supply the owner's ordinary form-edit commit")
    parent = parents.split()[0]
    prev = git(root, "show", f"{parent}:{path}")
    require(prev != raw, "The owner commit did not edit the form")
    old_rows = [x.strip() for x in prev.decode().splitlines() if re.match(r"\|\s*G-\d{3}-S\d+\s*\|", x)]
    new_rows = [x.strip() for x in raw.decode().splitlines() if re.match(r"\|\s*G-\d{3}-S\d+\s*\|", x)]
    # An owner can submit across several commits. If the final change is only in a
    # declaration field, require the earlier nonblank rows to originate from the owner.
    blamed = git(root, "blame", "--line-porcelain", commit, "--", path).decode()
    chunk = []
    for line in blamed.splitlines():
        if line.startswith("\t"):
            content = line[1:]
            if content.strip() in new_rows and content.strip() in old_rows:
                sources = [s.partition(" ")[2] for s in chunk if s.startswith("author-mail ")]
                names = [s.partition(" ")[2] for s in chunk if s.startswith("author ")]
                require(sources and names and authorized(names[-1], sources[-1].strip("<>")),
                        "A filled verdict row originates from another author")
            chunk = []
        else:
            chunk.append(line)
    return {"kind": "owner-commit", "commit": commit, "date": iso_date(day[:10])}
