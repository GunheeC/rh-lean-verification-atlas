#!/usr/bin/env python3
"""Generate or replay KH4 from the type and definition edges of each pinned environment."""
import argparse
import csv
from collections import defaultdict
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = Path("skeleton/evidence/definition_exposure.json")
EDITIONS = ("G", "O", "G-compact")
COMPACT_REASON = ("The compact source checkout has no independent compiled environment. "
                  "The G build uses different declarations and proves no compact type edges.")
METHOD = ("Start with constants in the anchor's elaborated type. At a Mathlib module stop. "
          "Else follow every constant's type and also the value of a definition (including "
          "instances and projections). Leave theorem proofs, opaque values and recursor "
          "reduction rules closed. Record inductive type formers, constructors and other "
          "nondefinitions in the traversal graph; only kernel definitions enter each exposure set.")
KINDS = {"definition", "theorem", "axiom", "opaque", "inductive", "constructor", "recursor", "quotient"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def file_hash(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def target_scope(module):
    return module.split(".")[0]


def anchors(root):
    node_refs = {}
    for p in sorted((root / "skeleton/nodes").glob("*.json")):
        node = json.loads(p.read_bytes())
        node_refs[node["id"]] = {
            edition: [(r["path"], r["line_start"], r["declaration"], r["statement_sha256"])
                      for r in (node["anchors"][edition] or [])] for edition in EDITIONS}
    return node_refs


def read_records(paths):
    records = {}
    for path in paths:
        with path.open(encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                kind = r["kind"]
                require(kind in KINDS, f"Unexpected kernel declaration kind {kind}")
                name = r["name"]
                info = (r["module"], kind, tuple(sorted(set(r["type"]))),
                        tuple(sorted(set(r["value"]))) if kind == "definition" else (),
                        r.get("line_start"))
                require(name not in records or info == records[name], f"Conflicting rows for {name}")
                records[name] = info
    return records


def index_lib(root):
    by_decl = defaultdict(list)
    mentions = defaultdict(list)
    with (root / "progress/lib_matching.csv").open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            by_decl[r["lean_declaration"]].append(r["row_id"])
            for name in r["non_mathlib_definitions"].split(","):
                mentions[name.strip()].append(r["row_id"])
    return by_decl, mentions


def expected_module(path):
    return path.split("src/", 1)[1].removesuffix(".lean").replace("/", ".")


def resolve(ref, rows, privates):
    path, line, name, _ = ref
    module = expected_module(path)
    if name in rows and rows[name][0] == module:
        return name
    candidates = [n for n in privates[module] if n.endswith("." + name)]
    if len(candidates) > 1:
        candidates = [n for n in candidates if rows[n][4] == line]
    require(len(candidates) == 1, f"{path}:{line} cannot uniquely resolve {name}: {candidates}")
    return candidates[0]


def closure(start, successors):
    seen = set()
    stack = list(start)
    while stack:
        name = stack.pop()
        if name not in seen:
            seen.add(name)
            stack.extend(successors(name))
    return seen


def make_edition(refs, rows, lib):
    by_decl, mentions = lib
    privates = defaultdict(list)
    for n, r in rows.items():
        if n.startswith("_private."):
            privates[r[0]].append(n)
    resolved = {ref: resolve(ref, rows, privates) for ref in sorted(refs)}
    def successors(n):
        if n not in rows:
            raise ValueError(f"Unresolved dependency in the measured environment: {n}")
        mod, kind, typ, val, _ = rows[n]
        return () if target_scope(mod) == "Mathlib" else typ + val

    starts = {dep for name in resolved.values() for dep in rows[name][2]}
    reached_from_type = closure(starts, successors)
    names = sorted(set(resolved.values()) | reached_from_type)
    ids = {name: idx for idx, name in enumerate(names)}
    graph = []
    for name in names:
        mod, kind, typ, val, _ = rows[name]
        item = {"name": name, "module": mod, "kind": kind}
        if target_scope(mod) != "Mathlib":
            item["type"] = [ids[n] for n in typ]
            if kind == "definition" and name in reached_from_type:
                item["unfold"] = [ids[n] for n in val]
        if name in reached_from_type and kind == "definition" and target_scope(mod) != "Mathlib":
            matches = {}
            if name in by_decl:
                matches["declaration"] = by_decl[name]
            if name in mentions:
                matches["named_in_definitions_column"] = mentions[name]
            if matches:
                item["lib_matching_rows"] = matches
        graph.append(item)

    def graph_edges(i):
        row = graph[i]
        return row.get("type", []) + row.get("unfold", [])
    readings = []
    for ref, root_name in resolved.items():
        idx = ids[root_name]
        visited = closure(graph[idx]["type"], graph_edges)
        defs = sorted(i for i in visited if "unfold" in graph[i])
        opaque = sorted(i for i in visited if graph[i]["kind"] == "opaque" and "type" in graph[i])
        readings.append({"path": ref[0], "line": ref[1], "source_declaration": ref[2],
                         "statement_sha256": ref[3], "constant_id": idx,
                         "definition_ids": defs, "opaque_boundary_ids": opaque})
    return {"status": "measured", "constants": graph, "anchors": readings}


def key(row):
    return (row["path"], row["line"], row["source_declaration"], row["statement_sha256"])


def make_compact(refs):
    return {"status": "unmeasured", "reason": COMPACT_REASON, "anchors": [
        {"path": path, "line": line, "source_declaration": name, "statement_sha256": stamp}
        for path, line, name, stamp in sorted(refs)]}


def group(refs, editions):
    ids = {ed: {key(r): i for i, r in enumerate(v["anchors"])} for ed, v in editions.items()}
    return {nid: {ed: [ids[ed][r] for r in entry[ed]] for ed in EDITIONS} for nid, entry in refs.items()}


def o_provenance(root, manifest, objdir, src):
    pins = json.loads((root / "targets/targets.json").read_bytes())["targets"]["O"]
    digest = file_hash(manifest)
    require(digest == "fb3609ad73a17102e6e3e2346c5358a9c0957bcf5945442a7e5ffaa00c441ff5",
            "Historical O archive manifest checksum differs")
    expected = {f".lake/build/lib/lean/{stem}.olean": None for stem in ("Main", "Statements")}
    with manifest.open() as f:
        for line in f:
            sha, path = line.split(None, 1)
            path = path.strip()
            if path in expected:
                expected[path] = sha
    build = {}
    for path, sha in expected.items():
        name = Path(path).name
        require(file_hash(objdir / name) == sha, f"O object outside archived manifest: {name}")
        build[name] = sha
    for path, blob in pins["archive_blobs"].items():
        p = src / path
        header = f"blob {p.stat().st_size}\0".encode()
        require(hashlib.sha1(header + p.read_bytes()).hexdigest() == blob, f"O source mismatch: {path}")
    return {"archive_manifest_sha256": digest, "objects_sha256": build,
            "source_git_blob_ids": pins["archive_blobs"], "probe_sha256":
                file_hash(root / "targets/O/checks/DefinitionExposure.lean")}


def build(root, gfiles, ofile, orig):
    refs = anchors(root)
    pins = json.loads((root / "targets/targets.json").read_bytes())["targets"]
    eds = {}
    sources = {}
    for ed, paths in [("G", gfiles), ("O", [ofile]), ("G-compact", [])]:
        keys = {r for entry in refs.values() for r in entry[ed]}
        if ed == "G-compact":
            eds[ed] = make_compact(keys)
            continue
        rows = read_records(paths)
        eds[ed] = make_edition(keys, rows, index_lib(root) if ed == "G" else ({}, {}))
        pin = pins[ed]
        sources[ed] = {"commit": pin["commit"], "lean_version": pin["lean"], "mathlib_commit":
                       pin["mathlib_commit"], "input_files_sha256": {p.name: file_hash(p) for p in paths}}
        if ed == "O":
            sources[ed].update(orig)
        else:
            sources[ed]["probe_sha256"] = file_hash(root / "targets/G/checks/ProofDAG.lean")
        del rows
    sources["G-compact"] = {"commit": pins["G"]["commit"], "edition": "grh-compact/"}
    return {"format": 1, "provenance": "ai", "method": METHOD,
            "lib_matching": {"path": "progress/lib_matching.csv", "sha256": file_hash(root / "progress/lib_matching.csv")},
            "sources": sources, "editions": eds, "nodes": group(refs, eds)}


def validate(root, data):
    refs = anchors(root)
    pins = json.loads((root / "targets/targets.json").read_bytes())["targets"]
    require(data["format"] == 1 and data["method"] == METHOD and data["provenance"] == "ai", "Wrong KH4 method")
    require(data["lib_matching"]["sha256"] == file_hash(root / "progress/lib_matching.csv"), "Stale CSV binding")
    require(data["sources"]["O"]["probe_sha256"] == file_hash(root / "targets/O/checks/DefinitionExposure.lean"),
            "Stale historical probe binding")
    require(data["sources"]["G"]["probe_sha256"] == file_hash(root / "targets/G/checks/ProofDAG.lean"),
            "Stale G probe binding")
    require(data["sources"]["G-compact"]["commit"] == pins["G"]["commit"], "Stale compact source pin")
    lib_tables = index_lib(root)
    for ed, entry in data["editions"].items():
        want = {r for v in refs.values() for r in v[ed]}
        require(len(entry["anchors"]) == len(want) and {key(r) for r in entry["anchors"]} == want,
                f"{ed}: stale anchors")
        if ed == "G-compact":
            require(entry == make_compact(want), "Compact status differs from the compact evidence")
            continue
        source = data["sources"][ed]
        require(source["commit"] == pins[ed]["commit"] and source["mathlib_commit"] == pins[ed]["mathlib_commit"]
                and source["lean_version"] == pins[ed]["lean"], f"{ed}: pin drift")
        graph = entry["constants"]
        require(entry["status"] == "measured" and [r["name"] for r in graph] == sorted({r["name"] for r in graph}),
                f"{ed}: invalid constant index")
        def succ(i):
            row = graph[i]
            return row.get("type", []) + row.get("unfold", [])
        used = set()
        roots = set()
        for a in entry["anchors"]:
            idx = a["constant_id"]
            roots.add(idx)
            r = graph[idx]
            require(r["module"] == expected_module(a["path"]) and (r["name"] == a["source_declaration"] or
                    (r["name"].startswith("_private.") and r["name"].endswith("." + a["source_declaration"]))),
                    f"{ed}: anchor resolved to a different declaration")
            visited = closure(r["type"], succ)
            used.update(visited)
            defs = sorted(i for i in visited if target_scope(graph[i]["module"]) != "Mathlib" and
                          graph[i]["kind"] == "definition")
            opaque = sorted(i for i in visited if target_scope(graph[i]["module"]) != "Mathlib" and
                            graph[i]["kind"] == "opaque")
            require(defs == a["definition_ids"] and opaque == a["opaque_boundary_ids"], f"{ed}: closure drift")
        require(used | roots == set(range(len(graph))), f"{ed}: unreachable graph rows")
        by_decl, mentions = lib_tables if ed == "G" else ({}, {})
        for i, row in enumerate(graph):
            eligible = target_scope(row["module"]) != "Mathlib" and row["kind"] == "definition" and i in used
            require(("type" in row) == (target_scope(row["module"]) != "Mathlib") and row["kind"] in KINDS and
                    ("unfold" in row) == eligible, f"{ed}: improper boundary at {row['name']}")
            for list_name in ("type", "unfold"):
                lst = row.get(list_name, [])
                require(lst == sorted(set(lst)) and all(0 <= k < len(graph) for k in lst), f"{ed}: bad ID list")
            matches = {}
            if eligible:
                for tag, table in [("declaration", by_decl), ("named_in_definitions_column", mentions)]:
                    if row["name"] in table:
                        matches[tag] = table[row["name"]]
            require(row.get("lib_matching_rows", {}) == matches, f"{ed}: stale register link {row['name']}")
    require(data["nodes"] == group(refs, data["editions"]), "KH4 node coverage mismatch")


def compact_ids(values):
    """Inclusive ranges of consecutive local integer IDs."""
    if not values:
        return "∅"
    parts = []
    first = last = values[0]
    for idx in values[1:]:
        if idx == last + 1:
            last = idx
        else:
            parts.append(str(first) if first == last else f"{first}–{last}")
            first = last = idx
    parts.append(str(first) if first == last else f"{first}–{last}")
    return ", ".join(parts)


def exposure_tables(edition, data):
    vals = data["anchors"]
    graph = data["constants"]
    sets = sorted({tuple(a["definition_ids"]) for a in vals})
    set_ids = {v: i for i, v in enumerate(sets)}
    lines = [f"## {edition} anchor statements", "",
             f"**provenance: ai** · Anchor IDs in the node table index the rows below. A set ID "
             f"opens the corresponding row in the {edition} exposure sets. Constant IDs agree with the JSON.", "",
             "| Anchor ID | Source declaration | Source file and line | Exposure set ID |",
             "|---:|---|---|---:|"]
    for i, a in enumerate(vals):
        lines.append(f"| {i} | `{a['source_declaration']}` | `{a['path']}:{a['line']}` | "
                     f"{set_ids[tuple(a['definition_ids'])]} |")
    lines += ["", f"### {edition} exposure sets", "",
              "**provenance: ai** · A range lists every consecutive constant ID between its endpoints. "
              "The empty set means the root type reaches no definition above the Mathlib boundary.", "",
              "| Set ID | Definitions | Constant IDs |", "|---:|---:|---|"]
    for i, v in enumerate(sets):
        lines.append(f"| {i} | {len(v)} | {compact_ids(v)} |")
    lines += ["", f"### {edition} definition names", "",
              "**provenance: ai** · Each entry gives the originating kernel module. Lib row IDs use "
              "the matching table's own labels and distinguish declaration matches from mentions in "
              "its definitions column.", "", "| Constant ID | Definition | Module | Lib row IDs |",
              "|---:|---|---|---|"]
    for i, r in enumerate(graph):
        if "unfold" not in r:
            continue
        matches = r.get("lib_matching_rows", {})
        links = []
        for tag, label in [("declaration", "declaration"), ("named_in_definitions_column", "definition column")]:
            if tag in matches:
                links.append(label + " " + ", ".join(matches[tag]))
        lines.append(f"| {i} | `{r['name']}` | `{r['module']}` | {' / '.join(links) or '—'} |")
    return lines


def render_md(data):
    eds = data["editions"]
    lines = ["# Definitions exposed by anchored statements", "",
             "**provenance: ai** · The first edge comes from the kernel type of the anchored declaration. "
             "The declaration's own body contributes only if another dependency actually refers to it. "
             "The traversal stops on entry into a Mathlib module. Outside Mathlib it follows each "
             "declaration’s type and unfolds kernel definitions, including instances and projections. "
             "Theorem proofs and opaque values stay closed. Inductive families, constructors and recursors "
             "remain identifiable in the graph. This is syntactic dependency evidence, and includes "
             "arguments that computation could erase.", "",
             "**provenance: ai** · The [JSON graph](definition_exposure.json) has separate zero-based "
             "indexes for each edition. Look up the node ID, follow the anchor IDs in its edition, "
             "then look up each `definition_ids` entry in that edition's `constants`. The lists include "
             "definitions from Lean's standard library when they occur above the Mathlib boundary. "
             "The `opaque_boundary_ids` list records encountered opaque declarations. The "
             "[Lib matching register](../../progress/lib_matching.csv) supplies row IDs for exact declaration "
             "or definition-name mentions. A register pointer records a name match. The register's own "
             "source-check status still applies.", "",
             "**provenance: ai** · G reads the kernel dependency extraction for " + data["sources"]["G"]["commit"]
             + ". Historical O reads the types in its manifest-verified Main object and resolves their names "
             "in that edition’s Statements environment. Compact has a source pin and no independently built "
             "local compact environment. Its entries retain the source locations with unmeasured status.", "",
             "| Edition | Skeleton nodes with anchors | Anchor uses | Distinct anchored statements | Distinct exposed definitions |",
             "|---|---:|---:|---:|---:|"]
    for ed in EDITIONS:
        vals = [v[ed] for v in data["nodes"].values()]
        e = eds[ed]
        count = sum("unfold" in r for r in e["constants"]) if "constants" in e else "unmeasured"
        lines.append(f"| {ed} | {sum(bool(v) for v in vals)} | {sum(map(len,vals))} | {len(e['anchors'])} | {count} |")
    lines += ["", "**provenance: ai** · For each node, the count is the union over its anchored statements. "
              "A dash marks an edition without an anchor at this node. An unmeasured entry has an anchor "
              "and needs that edition's own environment.", "",
              "| Skeleton node | G definitions | O definitions | G-compact | G anchor IDs | O anchor IDs |",
              "|---|---:|---:|---|---|---|"]
    for nid, slots in data["nodes"].items():
        vals = []
        for ed in EDITIONS:
            if not slots[ed]:
                vals.append("—")
            elif eds[ed]["status"] != "measured":
                vals.append("unmeasured")
            else:
                vals.append(str(len({idx for a in slots[ed] for idx in eds[ed]["anchors"][a]["definition_ids"]})))
        anchor_ids = [compact_ids(sorted(slots[edition])) if slots[edition] else "—" for edition in ("G", "O")]
        lines.append("| " + " | ".join([nid] + vals + anchor_ids) + " |")
    for edition in ("G", "O"):
        lines += [""] + exposure_tables(edition, eds[edition])
    return "\n".join(lines) + "\n"


def render_json(data):
    # Sheet-sized arrays stay on one line. Each declaration, anchor and node gets its own line.
    def compact(x):
        return json.dumps(x, ensure_ascii=False, separators=(",", ":"))
    fields = [f'  "{k}":{compact(v)}' for k, v in data.items() if k not in ("editions", "nodes")]
    editions = []
    for name, edition in data["editions"].items():
        body = []
        for k, v in edition.items():
            value = ("[\n" + ",\n".join("        " + compact(row) for row in v) + "\n      ]"
                     if isinstance(v, list) else compact(v))
            body.append(f'      "{k}":{value}')
        editions.append(f'    "{name}":{{\n' + ",\n".join(body) + "\n    }")
    fields.append('  "editions":{\n' + ",\n".join(editions) + "\n  }")
    nodes = [f'    "{n}":{compact(slots)}' for n, slots in data["nodes"].items()]
    fields.append('  "nodes":{\n' + ",\n".join(nodes) + "\n  }")
    return "{\n" + ",\n".join(fields) + "\n}\n"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=ROOT)
    p.add_argument("--check", action="store_true")
    p.add_argument("--g-project", type=Path)
    p.add_argument("--g-extra", type=Path)
    p.add_argument("--o-rows", type=Path)
    p.add_argument("--o-object-dir", type=Path)
    p.add_argument("--o-manifest", type=Path)
    p.add_argument("--o-source", type=Path)
    a = p.parse_args()
    options = (a.g_project, a.g_extra, a.o_rows, a.o_object_dir, a.o_manifest, a.o_source)
    full = all(options)
    if not full and (not a.check or any(options)):
        p.error("give all six extraction paths to generate or compare with raw inputs, or --check alone")
    out = a.root / OUTPUT
    if full:
        hist = o_provenance(a.root, a.o_manifest, a.o_object_dir, a.o_source)
        data = build(a.root, [a.g_project, a.g_extra], a.o_rows, hist)
    else:
        data = json.loads(out.read_bytes())
    validate(a.root, data)
    rendered = render_json(data)
    md = render_md(data)
    if a.check:
        require(out.read_text() == rendered and out.with_suffix(".md").read_text() == md,
                "KH4 files do not reproduce")
    else:
        out.write_text(rendered)
        out.with_suffix(".md").write_text(md)
    print(f"KH4: {len(data['nodes'])} skeleton nodes; G/O measured, compact explicitly unmeasured.")


if __name__ == "__main__":
    main()
