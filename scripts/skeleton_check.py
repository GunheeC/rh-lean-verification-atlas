"""Validate skeleton nodes, their pinned source evidence, and legacy reading routes."""
import argparse
from collections import Counter
from datetime import date
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess

from atlas_files import unit_files
from signoff_records import require
from signoff_yaml import pairs
from weekly_provenance import authorized
from weekly_sources import LINES, read_blob

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = Path("skeleton/evidence/statements.json")
EDITION_PREFIX = {"G": "grh/src/", "G-compact": "grh-compact/src/", "O": "src/"}
HEADER = re.compile(
    r"^\s*(?:@\[[^\]\n]*\]\s*)*(?:(?:private|protected|noncomputable|nonrec|public|unsafe)\s+)*"
    r"(?:theorem|lemma|structure|class|def|abbrev)\s+([^\s:({\[]+)"
)
MATH_FIELDS = ("statement_md", "statement_md_ko", "proof_md", "proof_md_ko")
PARAGRAPH_FIELDS = (*MATH_FIELDS, "edition_notes_md", "edition_notes_md_ko")


def read_json(path):
    return json.loads(path.read_bytes(), object_pairs_hook=pairs)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def validate_schema(value, spec, definitions, where):
    """Interpret all assertion keywords used by schema.json, offline. Fail on new keywords."""
    known = {"$schema", "$defs", "$ref", "type", "properties", "required", "additionalProperties",
             "items", "uniqueItems", "minItems", "anyOf", "enum", "minLength", "pattern",
             "minimum", "description", "format", "title"}
    def expect(ok, message):
        require(ok, f"{where}: {message}")

    expect(not (set(spec) - known), f"unsupported schema keywords {set(spec) - known}")
    if "$ref" in spec:
        prefix = "#/$defs/"
        expect(spec["$ref"].startswith(prefix), "expected a local schema definition")
        validate_schema(value, definitions[spec["$ref"][len(prefix):]], definitions, where)
    if "anyOf" in spec:
        errors = []
        for choice in spec["anyOf"]:
            try:
                validate_schema(value, choice, definitions, where)
                break
            except ValueError as exc:
                errors.append(str(exc))
        else:
            raise ValueError(" | ".join(errors))
    types = {str: "string", dict: "object", list: "array", int: "integer",
             type(None): "null", bool: "boolean"}
    if "type" in spec:
        allowed = spec["type"] if isinstance(spec["type"], list) else [spec["type"]]
        expect(types.get(type(value)) in allowed, f"expected {allowed}")
    if "enum" in spec:
        expect(value in spec["enum"], f"expected one of {spec['enum']}")
    if isinstance(value, dict):
        props = spec.get("properties", {})
        expect(set(spec.get("required", [])) <= value.keys(), "missing required fields")
        if spec.get("additionalProperties") is False:
            expect(value.keys() <= props.keys(), f"unknown fields {value.keys() - props.keys()}")
        for key in value.keys() & props.keys():
            validate_schema(value[key], props[key], definitions, f"{where}.{key}")
    if isinstance(value, list):
        expect(len(value) >= spec.get("minItems", 0), "too few items")
        if spec.get("uniqueItems"):
            expect(len(set(map(canonical, value))) == len(value), "duplicate array items")
        if "items" in spec:
            for index, item in enumerate(value):
                validate_schema(item, spec["items"], definitions, f"{where}[{index}]")
    if isinstance(value, str):
        expect(len(value) >= spec.get("minLength", 0), "string is too short")
        if "pattern" in spec:
            expect(re.search(spec["pattern"], value) is not None, "invalid string pattern")
        if "format" in spec:
            expect(spec["format"] == "date" and date.fromisoformat(value).isoformat() == value,
                   "expected an ISO date")
    if type(value) is int and "minimum" in spec:
        expect(value >= spec["minimum"], "integer below minimum")


def load_nodes(root=ROOT):
    schema = read_json(root / "skeleton/schema.json")
    nodes = {}
    for path in sorted((root / "skeleton/nodes").glob("*.json")):
        node = read_json(path)
        validate_schema(node, schema, schema["$defs"], str(path.name))
        require(node["id"] == path.stem, f"{path.name}: node ID differs from filename")
        nodes[path.stem] = node
    require("RH.0" in nodes, "Missing RH.0")
    return nodes


def subject_hash(node, field, targets=None, edition=None):
    if field == "math_verdicts":
        subject = {k: node.get(k) for k in (*MATH_FIELDS, "children", "alt_proofs")}
        if node.get("leaf"):
            subject["leaf"] = {k: node["leaf"][k] for k in ("kind", "reference")}
    else:
        require(field == "anchor_verdicts" and node["anchors"].get(edition),
                "Anchor verdict needs a mapped edition")
        pin = targets["O" if edition == "O" else "G"]["commit"]
        subject = {"edition": edition, "commit": pin, "anchors": node["anchors"][edition],
                   "statement_md": node["statement_md"], "statement_md_ko": node["statement_md_ko"]}
    return sha(canonical(subject))


def verify_verdict(root, node, field, verdict):
    """Replay an owner's ordinary commit adding this exact receipt for the current subject."""
    commit = verdict["owner_commit"]
    require(re.fullmatch(r"[a-f0-9]{40}", commit), "Invalid owner commit")
    def git(*args, check=True):
        result = subprocess.run(["git", "--no-replace-objects", "-C", str(root), *args],
                                capture_output=True)
        require(not check or result.returncode == 0, f"Missing owner evidence at {commit} for {node['id']}")
        return result

    git("merge-base", "--is-ancestor", commit, "HEAD")
    author, email, parents = git("show", "-s", "--format=%an%x00%ae%x00%P", commit).stdout.decode().strip().split("\x00")
    require(authorized(author, email) and len(parents.split()) == 1, "Expected an ordinary owner-authored receipt commit")
    path = f"skeleton/owner-records/{node['id']}.json"
    current = json.loads(git("show", f"{commit}:{path}").stdout, object_pairs_hook=pairs)
    parent = parents.split()[0]
    old_paths = git("ls-tree", "--name-only", parent, "--", path).stdout
    previous = json.loads(git("show", f"{parent}:{path}").stdout, object_pairs_hook=pairs) if old_paths else []
    targets = read_json(root / "targets/targets.json")["targets"]
    entry = {k: v for k, v in verdict.items() if k != "owner_commit"}
    entry.update(node_id=node["id"], scope="math" if field == "math_verdicts" else "anchor",
                 content_sha256=subject_hash(node, field, targets, verdict.get("edition")))
    require(isinstance(current, list) and isinstance(previous, list)
            and list(map(canonical, current)).count(canonical(entry)) == 1
            and canonical(entry) not in map(canonical, previous), "Owner commit did not introduce the matching receipt")


def check_nodes(root, nodes):
    for node_id, node in nodes.items():
        for relation in ("children", "alt_proofs"):
            for child in node[relation]:
                require(child in nodes, f"{node_id}.{relation}: dangling reference to {child}")
    reached = set()
    active = set()
    def visit(node_id):
        require(node_id not in active, f"Skeleton cycle at {node_id}")
        if node_id in reached:
            return
        active.add(node_id)
        node = nodes[node_id]
        for child in node["children"] + node["alt_proofs"]:
            visit(child)
        active.remove(node_id)
        reached.add(node_id)
    visit("RH.0")
    require(reached == nodes.keys(), "Unreachable node in skeleton")
    for key, node in nodes.items():
        parent = node.get("parent")
        if parent is not None:
            require(parent in nodes and key in (nodes[parent]["children"] + nodes[parent]["alt_proofs"]), f"{key}: parent has no edge to this node")
        if key.startswith("RH.3."):
            require(node["anchors"]["G-compact"] and all(a.get("role") for a in node["anchors"]["G-compact"])
                    and all(node.get(field) for field in (*MATH_FIELDS, "edition_notes_md", "edition_notes_md_ko")),
                    f"{key}: compact route needs roles, both proof texts and a bilingual comparison")
        if node.get("compact_route_relation"):
            require(any(nodes[child]["anchors"]["G-compact"] for child in node["alt_proofs"]),
                    f"{key}: route comparison needs an anchored compact branch")
        if key.startswith("RH.1."):
            require(parent and "machine_computation" in node and "lib_inputs" in node,
                    f"{key}: missing reduction scope or computation flag")
            require(node.get("proof_md") and node["anchors"]["G"], f"{key}: missing reduction proof or readable source")
            if node["status"] != "open":
                require(bool(node["children"]) != bool(node.get("leaf")), f"{key}: identify the terminal input or its children")
        if re.fullmatch(r"RH\.2\.[ABCT]\.\d+(?:\.\d+)*", key):
            require(parent and node.get("fields") and node["anchors"]["G"], f"{key}: missing map parent, expertise or anchor")
        expected = []
        for field in PARAGRAPH_FIELDS:
            value = node.get(field)
            if value is not None:
                require(value.strip(), f"{key}: empty {field}")
                require(not re.search(r"[\x00-\x08\x0b-\x1f\x7f]", value), f"{key}: control character in {field}")
                expected.extend((field, i) for i, _ in enumerate(re.split(r"\n\s*\n", value.strip()), start=1))
        actual = [(p["field"], p["paragraph"]) for p in node["provenance"]]
        require(Counter(actual) == Counter(expected), f"{key}: incomplete or duplicate paragraph provenance")
        require(all(p["author"].strip() for p in node["provenance"]), f"{key}: empty paragraph author")
        missing = {ed for ed, entries in node["anchors"].items() if entries is None}
        require(missing == node["anchor_todos"].keys() and
                all(s.startswith("TODO") for s in node["anchor_todos"].values()), f"{key}: missing anchor TODO")
        for field in ("anchor_verdicts", "math_verdicts"):
            verdicts = node[field]
            require(len(set(map(canonical, verdicts))) == len(verdicts), f"{key}: duplicate verdict")
            for verdict in verdicts:
                verify_verdict(root, node, field, verdict)
        # Only the latest mathematical disposition can credit a completed node.
        latest = node["math_verdicts"][-1:]
        days = [v["date"] for v in node["math_verdicts"]]
        require(days == sorted(days), f"{key}: mathematical verdicts must be chronological")
        if latest and latest[0]["verdict"] == "verified":
            status = "judged"
        elif node["status"] == "open":
            require(not node.get("leaf") and any("TODO" in (node.get(f) or "") for f in MATH_FIELDS),
                    f"{key}: open boundary needs an explicit TODO and cannot claim a completed leaf")
            status = "open"
        else:
            status = "drafted" if node.get("proof_md") or node.get("proof_md_ko") else "statement-only"
        require(status == node["status"], f"{key}: incorrect node status")


def check_legacy(root, nodes):
    mapping = read_json(root / "skeleton/legacy_map.json")
    expected_units = {p.stem for p in unit_files(root)}
    graph = read_json(root / "data/unit_graph.json")
    edges = {(row["from"], row["to"]) for row in graph["edges"]}
    def identifiers(row):
        refs = row["nodes"]
        require(isinstance(refs, list) and len(set(refs)) == len(refs) and set(refs) <= nodes.keys(),
                "Unknown or repeated mapped node")
        require(isinstance(row["evidence"], str) and row["evidence"].strip(), "Missing legacy map evidence")
        require(row["relation"] in {"unmapped", "reading-route", "statement-anchor"}, "Invalid legacy relation")
        require((not refs and row["relation"] == "unmapped" and row["evidence"].startswith("TODO"))
                or (bool(refs) and row["relation"] != "unmapped"), "Inconsistent legacy route")
    heads = {row["unit"] for row in mapping["units"] if row["relation"] == "statement-anchor"}
    units = []
    for row in mapping["units"]:
        identifiers(row)
        units.append(row["unit"])
        if "unit_path" in row:
            path = row["unit_path"]
            require(path and path[0] in heads and path[-1] == row["unit"] and set(path) <= expected_units and
                    all(edge in edges for edge in zip(path, path[1:])), f"{row['unit']}: invalid archived graph path")
    require(Counter(units) == Counter(sorted(expected_units)), "Missing, extra, or duplicate legacy unit")
    expected_steps = []
    planned_nodes = {}
    for path in sorted((root / "weekly").glob("*/meta.json")):
        week = path.parent.name
        require(re.fullmatch(r"[0-9]{4}-W[0-9]{2}", week), "Invalid packet week")
        meta = read_json(path)
        require(meta["week"] == week, f"{week}: inconsistent packet metadata")
        packet_ids = [step["id"] for step in meta["steps"]]
        expected_steps.extend((week, step) for step in packet_ids)
        plan_path = path.with_name("reading_plan.json")
        if plan_path.is_file():
            plan = read_json(plan_path)
            require(plan["week"] == week and plan["unit"] in meta["units"] and
                    plan["target_commit"] == meta["target_commit"] and
                    [step["id"] for step in plan["steps"]] == packet_ids,
                    f"{week}: reading plan and packet identity differ")
            planned_nodes.update({(week, step["id"]): step["node"] for step in plan["steps"]})
    steps = []
    for row in mapping["weekly_steps"]:
        identifiers(row)
        key = (row["week"], row["step"])
        steps.append(key)
        if key in planned_nodes:
            require(row["nodes"] == [planned_nodes[key]], f"{key}: wrong primary reading-plan node")
    require(Counter(steps) == Counter(expected_steps), "Missing, extra, or duplicate legacy weekly step")


def namespace_at(lines, stop):
    """Follow the top-level namespace and section commands in the pinned source files."""
    stack = []
    for line in lines[:stop]:
        text = line.decode().rstrip()
        match = re.fullmatch(r"(?:noncomputable )?(namespace|section)(?:\s+([\w.']+))?\s*", text)
        if match:
            stack.append((match[1], match[2]))
        elif re.fullmatch(r"end(?:\s+[\w.']+)?\s*", text) and stack:
            stack.pop()
    return ".".join(name for kind, name in stack if kind == "namespace" and name)


def extract(raw, anchor):
    lines = raw.splitlines(keepends=True)
    first, last, end = (anchor[k] for k in ("line_start", "line_end", "end_column"))
    require(1 <= first <= last <= len(lines), "Source range outside the pinned file")
    tail = lines[last - 1]
    require(0 < end <= len(tail.rstrip(b"\r\n")), "Source column outside the pinned line")
    statement = (b"".join(lines[first - 1:last - 1]) + tail[:end]).decode("utf-8")
    suffix = tail[end:] + b"".join(lines[last:last + 1])
    require(statement == statement.rstrip() and re.match(rb"^\s*(?::=|where\b)", suffix),
            "Expected a complete Lean declaration header ending before := or where")
    match = HEADER.match(statement)
    require(match is not None, "Source span must start at a declaration")
    # These literal source headers use neither tactics in their types nor local
    # declarations. A later declaration or an earlier proof body cannot be part
    # of their statement. Unfamiliar header syntax should be reviewed explicitly.
    require(not any(HEADER.match(line) for line in statement.splitlines()[1:]) and
            not re.search(r":=\s*(?:by|rfl)\b", statement),
            "Source span includes a proof body or a second declaration")
    ns = namespace_at(lines, first - 1)
    name = match[1].removeprefix("_root_.")
    if ns and not match[1].startswith("_root_."):
        name = ns + "." + name
    require(name == anchor["declaration"], f"Pinned declaration is {name}, expected {anchor['declaration']}")
    return {"line_start": first, "line_end": last, "end_column": end,
            "declaration": name, "statement": statement}


def source_evidence(root, nodes, g=None, o=None, refresh=False):
    pins = read_json(root / "targets/targets.json")["targets"]
    registered = read_json(root / "targets/G/cited_files.json")["files"]
    evidence_path = root / EVIDENCE
    # Existing excerpts for a source root that was not supplied may be replayed.
    # They cannot introduce new anchors or change their statement bytes.
    require(not refresh or g or o, "Refreshing statement evidence needs a pinned source root")
    cached = {} if refresh and g and o else read_json(evidence_path)
    sources = {}
    for ed, prefix in EDITION_PREFIX.items():
        key = "O" if ed == "O" else "G"
        target = pins[key]
        rev = target["commit"]
        directory = o if ed == "O" else g
        if not refresh or directory is None:
            require(cached["pins"][key] == rev, f"Evidence belongs to a different {ed} revision")
        used = {}
        spans = {}
        for node in nodes.values():
            for anchor in node["anchors"][ed] or []:
                path = anchor["path"]
                require(path.startswith(prefix) and ".." not in PurePosixPath(path).parts and path.endswith(".lean"),
                        f"Invalid {ed} source path {path}")
                entries = used.setdefault(path, {})
                previous = entries.setdefault(anchor["line_start"], anchor)
                require(all(previous[k] == v for k, v in anchor.items() if k not in {"role", "proof_span"}),
                        f"{path}: conflicting anchors")
                if "proof_span" in anchor:
                    span = anchor["proof_span"]
                    span_key = (anchor["declaration"], span["line_start"], span["line_end"])
                    prev = spans.setdefault(path, {}).setdefault(span_key, span["sha256"])
                    require(span["line_start"] > anchor["line_end"] and span["line_start"] <= span["line_end"]
                            and prev == span["sha256"], f"{path}: invalid or conflicting proof span")
        for path, anchors in sorted(used.items()):
            if directory:
                raw = read_blob(directory, rev, path, target.get("archive_blobs", {}))
                blob = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
                records = [extract(raw, a) for _, a in sorted(anchors.items())]
                entry = {"git_blob": blob, "sha256": sha(raw), "declarations": records}
                if path in spans:
                    lines = raw.splitlines(keepends=True)
                    header_ends = {a["declaration"]: a["line_end"] for a in anchors.values()}
                    entry["proof_spans"] = []
                    for name, start, end in sorted(spans[path]):
                        # Supported spans are in indented proof bodies; a new top-level
                        # command between the header and the last cited line ends that body.
                        body = lines[header_ends[name]:end]
                        require(end <= len(lines) and all(not line.strip() or line.startswith((b" ", b"\t"))
                                                         for line in body), f"{path}: span outside its declaration proof")
                        entry["proof_spans"].append({"declaration": name, "line_start": start, "line_end": end,
                                                     "text": b"".join(lines[start-1:end]).decode("utf-8")})
            else:
                entry = cached["files"][path]
            proof_hashes = {}
            for s in entry.get("proof_spans", []):
                span_key = (s["declaration"], s["line_start"], s["line_end"])
                require(span_key not in proof_hashes and
                        len(s["text"].splitlines()) == s["line_end"] - s["line_start"] + 1,
                        f"{path}: duplicate or incomplete proof span")
                proof_hashes[span_key] = sha(s["text"].encode())
            require(proof_hashes == spans.get(path, {}), f"{path}: proof span coverage or SHA-256 differs")
            require(re.fullmatch(r"[a-f0-9]{64}", entry["sha256"]) and
                    re.fullmatch(r"[a-f0-9]{40}", entry["git_blob"]), f"{path}: invalid whole-file digest")
            url = f"{target['repository']}/blob/{rev}/{path}"
            if url in registered:
                require(entry["sha256"] == registered[url]["sha256"], f"{path}: differs from the pinned file register")
            if path in target.get("archive_blobs", {}):
                require(entry["git_blob"] == target["archive_blobs"][path], f"{path}: differs from the archive register")
            records = entry["declarations"]
            require([r["line_start"] for r in records] == sorted(anchors), f"{path}: anchor evidence coverage")
            for rec in records:
                a = anchors[rec["line_start"]]
                require(all(a[k] == rec[k] for k in ("line_end", "end_column", "declaration")), f"{path}: declaration metadata differs")
                statement = rec["statement"]
                lines = statement.encode("utf-8").splitlines()
                require(sha(statement.encode("utf-8")) == a["statement_sha256"],
                        f"{path}:{a['line_start']}: statement SHA-256 differs")
                require(len(lines) == a["line_end"] - a["line_start"] + 1 and
                        len(lines[-1]) == a["end_column"], f"{path}: excerpt span differs")
                name = HEADER.match(statement)
                require(name and (a["declaration"] == name[1].removeprefix("_root_.") or
                        a["declaration"].endswith("." + name[1])), f"{path}: excerpt declaration differs")
            sources[path] = entry
    expected = {"pins": {k: pins[k]["commit"] for k in ("G", "O")}, "files": dict(sorted(sources.items()))}
    if refresh:
        evidence_path.write_text(json.dumps(expected, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    else:
        require(cached == expected, "Source evidence does not reproduce the committed catalog")


def leaf_evidence(root, nodes, g=None, mathlib=None, refresh=False):
    """Bind boundary links to line ranges of immutable G or Mathlib files."""
    register = root / "skeleton/evidence/leaf_files.json"
    pins = read_json(root / "targets/targets.json")
    target = pins["targets"]["G"]
    if g and mathlib is None:
        package = g / "grh/.lake/packages/mathlib"
        if (package / ".git").exists():
            mathlib = package
    saved = read_json(register) if register.exists() else {}
    files = {}
    sources = []
    for node in nodes.values():
        if node.get("leaf"):
            sources.append((node, node["leaf"]["kind"], node["leaf"]["url"]))
        for name, url in node.get("mathlib_input_sources", {}).items():
            require(name in node.get("lib_inputs", []), f"{node['id']}: undeclared Mathlib input {name}")
            sources.append((node, "mathlib", url))
    for node, kind, url in sources:
        if kind == "elementary" and url is None:
            continue
        repo, revision, directory = target["repository"], target["commit"], g
        if kind == "mathlib":
            repo, revision, directory = pins["mathlib_repository"], target["mathlib_commit"], mathlib
        prefix = f"{repo}/blob/{revision}/"
        require(isinstance(url, str) and url.startswith(prefix), f"{node['id']}: missing pinned leaf source")
        file_url, _, fragment = url.partition("#")
        path = file_url[len(prefix):]
        if kind == "literature-backed":
            require(path == "grh/REFERENCES.md", f"{node['id']}: expected the upstream reference entry")
        else:
            scope = ("Mathlib/" if kind == "mathlib" else
                     "grh-compact/src/" if kind == "project-proof" and path.startswith("grh-compact/") else "grh/src/")
            require(path.startswith(scope) and path.endswith(".lean") and ".." not in PurePosixPath(path).parts,
                    f"{node['id']}: invalid leaf source path")
        if kind == "project-proof":
            edition = "G-compact" if path.startswith("grh-compact/") else "G"
            require(any(path == anchor["path"] and fragment ==
                        (f'L{anchor["line_start"]}' + (f'-L{anchor["line_end"]}' if anchor["line_end"] != anchor["line_start"] else ''))
                        for anchor in node["anchors"][edition] or []),
                    f"{node['id']}: project proof needs its {edition} declaration permalink")
        if file_url not in files:
            if directory:
                data = read_blob(directory, revision, path, {})
                files[file_url] = {"lines": len(data.splitlines()), "sha256": sha(data)}
            else:
                require(file_url in saved, f"{node['id']}: leaf evidence requires local pinned bytes")
                files[file_url] = saved[file_url]
        entry = files[file_url]
        lines = LINES.fullmatch(fragment)
        require(re.fullmatch(r"[a-f0-9]{64}", entry["sha256"]) and lines and
                int(lines[1]) <= int(lines[2] or lines[1]) <= entry["lines"],
                f"{node['id']}: leaf source line range outside its pinned file")
    if refresh:
        register.write_text(json.dumps(files, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    else:
        require(saved == files, "Leaf source file register is stale")


def check(root=ROOT, g=None, o=None, refresh=False, mathlib=None):
    nodes = load_nodes(root)
    check_nodes(root, nodes)
    check_legacy(root, nodes)
    source_evidence(root, nodes, g, o, refresh)
    leaf_evidence(root, nodes, g, mathlib, refresh)
    return nodes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--g", type=Path, help="local Git checkout with the pinned readable and compact editions")
    parser.add_argument("--o", type=Path, help="local Git checkout or registered byte-exact O archive")
    parser.add_argument("--refresh-evidence", action="store_true", help="re-extract evidence from supplied pinned source roots")
    parser.add_argument("--mathlib", type=Path, help="optional local Git checkout of the pinned G Mathlib revision")
    parser.add_argument("--subject", metavar="NODE_ID", help="print the receipt subject digest for one node")
    parser.add_argument("--scope", choices=("math", "anchor"), help="owner receipt scope")
    parser.add_argument("--edition", choices=tuple(EDITION_PREFIX), help="edition for an anchor receipt")
    args = parser.parse_args()
    if args.subject or args.scope or args.edition:
        if not (args.subject and args.scope) or (args.scope == "anchor") != bool(args.edition):
            parser.error("supply --subject NODE --scope math, or --subject NODE --scope anchor --edition EDITION")
        if args.refresh_evidence:
            parser.error("--subject and --refresh-evidence are separate operations")
        nodes = load_nodes(args.root)
        targets = read_json(args.root / "targets/targets.json")["targets"]
        print(subject_hash(nodes[args.subject], args.scope + "_verdicts", targets, args.edition))
        return
    nodes = check(args.root, args.g, args.o, args.refresh_evidence, args.mathlib)
    n = sum(len(rows or []) for node in nodes.values() for rows in node["anchors"].values())
    mode = "pinned source bytes" if args.g and args.o else "cached evidence with any supplied source roots"
    print(f"{len(nodes)} nodes, {n} edition anchors verified against {mode}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, UnicodeError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f"skeleton_check: {exc}") from exc
