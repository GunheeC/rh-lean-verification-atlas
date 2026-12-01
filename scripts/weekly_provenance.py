"""Replay owner-authored GitHub form evidence against reachable local Git history."""
import json
import re
import subprocess

from signoff_yaml import pairs
from weekly_records import TIMED_HEADER, digest, iso_date, require, validate_meta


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
    # The owner may complete the form over several commits. Check the author of
    # every row and, for timed forms, the declarations supplied by the reader.
    form_lines = raw.decode().splitlines()
    reader_lines = {line for line in form_lines if re.match(r"\|\s*G-\d{3}-S\d+\s*\|", line)}
    if TIMED_HEADER in form_lines:
        require(committed["status"] in {"released", "verdicts-received", "recorded"},
                "The owner form-edit commit precedes packet release")
        machine = json.loads(git(root, "show", f"{commit}:{where}/machine.json"), object_pairs_hook=pairs)
        require(machine["target_commit"] == meta["target_commit"] and machine["edition_sha256"] == meta["edition_sha256"]
                and machine["machine"] == machine["m0"]["status"] == machine["m1"]["status"] == "passed"
                and iso_date(machine["m1"]["date"]) <= iso_date(day[:10]),
                "The owner form-edit commit requires an earlier passing M1 for the same edition")
        reader_lines.update(line for line in form_lines if line.startswith(
            ("total time spent:", "AI assistance used:", "attestation:")))
    blamed = git(root, "blame", "--line-porcelain", commit, "--", path).decode()
    chunk = []
    for line in blamed.splitlines():
        if line.startswith("\t"):
            content = line[1:]
            if content in reader_lines:
                sources = [s.partition(" ")[2] for s in chunk if s.startswith("author-mail ")]
                names = [s.partition(" ")[2] for s in chunk if s.startswith("author ")]
                require(sources and names and authorized(names[-1], sources[-1].strip("<>")),
                        "A filled verdict row or owner declaration originates from another author")
            chunk = []
        else:
            chunk.append(line)
    return {"kind": "owner-commit", "commit": commit, "date": iso_date(day[:10])}
