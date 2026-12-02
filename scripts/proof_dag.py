#!/usr/bin/env python3
"""Package or replay the pinned G kernel dependency census. provenance: ai"""
import argparse
from array import array
from collections import Counter, defaultdict
import csv
from functools import lru_cache
import gzip
from hashlib import file_digest
import io
import json
from pathlib import Path
import re
import subprocess
import tempfile

from lib_matching import mask_source

ROOT = Path(__file__).resolve().parents[1]
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
MATHLIB = "56a005855ea17e0b0958f73ec801ae140b0a1679"
ROOTS = ["riemannHypothesis", "riemannZeta_eq_zero_re", "LFunction_ne_zero_of_half_lt_re",
         "LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive"]
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
NODE_FIELDS = ["id", "name", "user_name", "kind", "module", "folder", "source_file",
               "line_start", "line_end", "range_origin", "internal", "named_source_theorem",
               "component"]
READABLE = {"New", "Lib", "ProjectRoot"}
ROLES = ["type", "value", "structural"]
WORDS = re.compile(r"(?<![\w'])(?:lemma|theorem)\s+([^\s({\[:]+)")


def digest(path):
    with path.open("rb") as f:
        return file_digest(f, "sha256").hexdigest()


def rows(path):
    with path.open(encoding="utf-8") as f:
        for line in f:
            yield json.loads(line)


def output_table(path, heads, records):
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        staged = Path(tmp)/path.name
        with staged.open("wb") as raw, gzip.GzipFile(filename="", mode="wb", compresslevel=6,
                                                      fileobj=raw, mtime=0) as packed:
            with io.TextIOWrapper(packed, encoding="utf-8", newline="") as text:
                writer = csv.writer(text, delimiter="\t", lineterminator="\n")
                writer.writerow(heads)
                writer.writerows(records)
        staged.replace(path)



def folder(module):
    return "ProjectRoot" if module in {"Main", "Statements"} else module.split(".")[0]


class Sources:
    def __init__(self, project, lean):
        self.project = project
        self.std = lean / "src/lean"
        pkgs = project / ".lake/packages"
        self.locations = [(project / "src", "grh/src")]
        self.locations.extend((p, "packages/" + p.name) for p in sorted(pkgs.iterdir()) if p.is_dir())
        self.locations.append((self.std, "lean4/src/lean"))

    @lru_cache(maxsize=None)
    def locate(self, module):
        tail = Path(*module.split(".")).with_suffix(".lean")
        for root, label in self.locations:
            if (root / tail).is_file():
                return (root/tail, str(Path(label) / tail))
        return None, ""

    @lru_cache(maxsize=None)
    def lines(self, path):
        return path.read_text(encoding="utf-8").splitlines()

    def metadata(self, d):
        n, module = d["name"], d["module"]
        f = folder(module)
        source, label = self.locate(module)
        named = False
        line = d["line_start"]
        if d["kind"] == "theorem" and f in READABLE and d["range_origin"] == "declaration" and line:
            lines = self.lines(source)
            # The selection range is on the identifier. Include the preceding line
            # for the uncommon line break between the declaration keyword and name.
            window = "\n".join(lines[max(0, line-2):line])
            for match in WORDS.finditer(window):
                token = match.group(1).removeprefix("_root_.")
                if (not "\n" in window[match.start(1):]
                        and (d["user_name"] == token or d["user_name"].endswith("." + token))):
                    named = True
                    break
        if f in READABLE and source is None:
            raise ValueError(f"No pinned project source for {module}")
        return (n, d["user_name"], d["kind"], module, f, label, line or "",
                d["line_end"] or "", d["range_origin"], int(d["internal"]), int(named))


def audit_ranges(positions, sources, lean):
    """Look for direct, recoverable source sites for every unlocated kernel name."""
    missing = defaultdict(list)
    for row in positions.values():
        if not row[6]:
            missing[row[3]].append(row)
    pattern = re.compile(r"(?m)^[ \t]*(?:@\[[^\]\n]*\]\s*|(?:(?:private|protected|"
                         r"noncomputable|unsafe|partial|public)\s+))*(?:theorem|lemma|abbrev|"
                         r"def|opaque)\s+([^\s({\[:]+)")
    total = sum(map(len, missing.values()))
    for module, records in missing.items():
        source, label = sources.locate(module)
        if label.startswith("lean4/"):
            artifacts = lean/"lib/lean"
        elif label.startswith("packages/"):
            artifacts = sources.project/".lake/packages"/label.split("/")[1]/".lake/build/lib/lean"
        else:
            artifacts = sources.project/".lake/build/lib/lean"
        path = (artifacts/Path(*module.split("."))).with_suffix(".ilean")
        # Direct .ilean decl ranges and the source's command headers provide two
        # independent opportunities to recover an explicit declaration location.
        entries = json.loads(path.read_bytes())["decls"]
        for name, user_name, *_ in records:
            if name in entries or user_name in entries:
                raise ValueError(f"Recoverable .ilean declaration range for {name}")
        text = source.read_text(encoding="utf-8")
        short_names = {r[1].rsplit(".", 1)[-1] for r in records}
        if short_names.isdisjoint(m[1].rsplit(".", 1)[-1] for m in pattern.finditer(text)):
            continue
        tokens = {m[1].removeprefix("_root_.") for m in pattern.finditer(mask_source(text))}
        for name, user_name, *_ in records:
            if any(user_name == t or user_name.endswith("."+t) for t in tokens):
                raise ValueError(f"Investigate explicit declaration spelling of {name}")
    return {"unlocated":total, "modules_with_ilean_and_source_checked":len(missing),
            "direct_ilean_matches":0, "explicit_source_candidates":0,
            "per_folder":dict(sorted(Counter(r[4] for group in missing.values() for r in group).items()))}


def components(adj):
    """Tarjan with explicit DFS frames. Component IDs are sinks-first."""
    size = len(adj)
    index = array("i", [-1]) * size
    low = array("i", [-1]) * size
    comp = array("i", [-1]) * size
    active = bytearray(size)
    stack = []
    sizes = []
    tick = 0
    for root in range(1, size):
        if index[root] != -1:
            continue
        dfs = [(root, 0)]
        while dfs:
            v, i = dfs[-1]
            if i == 0 and index[v] == -1:
                index[v] = low[v] = tick
                tick += 1
                stack.append(v)
                active[v] = 1
            if i < len(adj[v]):
                w = adj[v][i] >> 3
                dfs[-1] = (v, i+1)
                if index[w] == -1:
                    dfs.append((w, 0))
                elif active[w]:
                    low[v] = min(low[v], index[w])
                continue
            dfs.pop()
            if low[v] == index[v]:
                n = 0
                while True:
                    w = stack.pop()
                    comp[w] = len(sizes) + 1
                    active[w] = 0
                    n += 1
                    if w == v:
                        break
                sizes.append(n)
            if dfs:
                parent = dfs[-1][0]
                low[parent] = min(low[parent], low[v])
    return comp, sizes


def reach(adj, roots, role_mask=7):
    visited = bytearray(len(adj))
    stack = list(roots)
    while stack:
        v = stack.pop()
        if visited[v]:
            continue
        visited[v] = 1
        stack.extend(item >> 3 for item in adj[v] if item & role_mask and not visited[item >> 3])
    return visited


def pack(atlas, raw, g, lean):
    dest = atlas / "progress/proof_dag"
    dest.mkdir(parents=True, exist_ok=True)
    project = g / "grh"
    ml = project / ".lake/packages/mathlib"
    def revision(p):
        return subprocess.check_output(["git", "-C", p, "rev-parse", "HEAD"], text=True).strip()
    if revision(g) != PIN or revision(ml) != MATHLIB:
        raise ValueError("Wrong G or Mathlib source revision")
    if subprocess.run(["git", "-C", g, "diff", "--quiet", "HEAD", "--", "grh/src"]).returncode != 0:
        raise ValueError("Working tree of G does not match the pinned source")
    modules = set(json.loads((raw/"project_modules.json").read_bytes()))
    source_modules = {".".join(p.relative_to(project/"src").with_suffix("").parts)
                      for p in (project/"src").rglob("*.lean")}
    if modules != source_modules:
        raise ValueError(f"Imported G module inventory differs: {sorted(modules ^ source_modules)}")
    sources = Sources(project, lean)
    positions = {}
    closure = raw/"closure.jsonl"
    for row in rows(closure):
        n = row["name"]
        if n in positions:
            raise ValueError(f"Repeated environment declaration {n}")
        positions[n] = sources.metadata(row)
    names = sorted(positions)
    ids = {n: i for i, n in enumerate(names, 1)}
    out = [array("I") for _ in range(len(names)+1)]
    for d in rows(closure):
        role_masks = {}
        for bit, role in enumerate(ROLES):
            for dep in d[role]:
                j = ids[dep]
                role_masks[j] = role_masks.get(j, 0) | (1 << bit)
        out[ids[d["name"]]].extend((j << 3) + role_masks[j] for j in sorted(role_masks))
    root_ids = [ids[r] for r in ROOTS]
    if sum(reach(out, root_ids)) != len(ids):
        raise ValueError("Extraneous nodes in five-root union")
    expression_only = reach(out,root_ids,role_mask=3)
    expression_folders = Counter(positions[n][4] for n in names if expression_only[ids[n]])
    expression_named = Counter(positions[n][4] for n in names
                               if expression_only[ids[n]] and positions[n][-1])
    root_stats = {}
    ax_ids = {ids[n]:n for n in names if positions[n][2] == "axiom"}
    for n, i in zip(ROOTS, root_ids):
        v = reach(out, [i])
        axs = {a for j,a in ax_ids.items() if v[j]}
        if axs != AXIOMS:
            raise ValueError(f"{n}: unexpected re-derived axiom set {axs}")
        root_stats[n] = {"reachable":sum(v), "axioms":sorted(axs)}
    counts = json.loads((raw/"probe_counts.json").read_bytes())
    if counts["used"] != len(ids) or counts["roots"] != ROOTS:
        raise ValueError("Probe receipt and five roots differ")
    comps, sizes = components(out)
    role_strings = {i:"|".join(r for bit,r in enumerate(ROLES) if i & (1<<bit)) for i in range(1,8)}
    output_table(dest/"nodes.tsv.gz", NODE_FIELDS,
                 ((ids[n], *positions[n], comps[ids[n]]) for n in names))
    def edges():
        for src in range(1, len(out)):
            for packed in out[src]:
                dst, mask = packed >> 3, packed & 7
                if comps[src] < comps[dst]:
                    raise ValueError("Component ordering violates DAG")
                yield (src, dst, role_strings[mask])
    output_table(dest/"edges.tsv.gz", ["src","dst","roles"], edges())
    unused = []
    totals = Counter()
    for d in rows(raw/"project_dependencies.jsonl"):
        f = folder(d["module"])
        totals[f] += 1
        if f in {"New","Lib"} and d["name"] not in ids:
            unused.append(sources.metadata(d))
    if sum(totals.values()) != counts["project"]:
        raise ValueError("Project inventory count mismatch")
    output_table(dest/"unused_project.tsv.gz", NODE_FIELDS[1:-1], sorted(unused))
    by_folder = Counter(v[4] for v in positions.values())
    for f in ("New","Lib"):
        if by_folder[f] + sum(v[4] == f for v in unused) != totals[f]:
            raise ValueError("Used and unused rows do not partition the project")
    files = ["nodes.tsv.gz","edges.tsv.gz","unused_project.tsv.gz"]
    manifest = {"schema":1, "provenance":"ai", "pin":PIN, "mathlib":MATHLIB,
                "lean_toolchain":(project/"lean-toolchain").read_text().strip(),
                "lake_manifest_sha256":digest(project/"lake-manifest.json"),
                "main_olean_sha256":digest(project/".lake/build/lib/lean/Main.olean"),
                "probe_sha256":digest(atlas/"targets/G/checks/ProofDAG.lean"),
                "nodes":len(ids), "edges":sum(map(len,out)), "per_folder":dict(sorted(by_folder.items())),
                "roots":root_stats, "imported_project_modules":len(modules),
                "project_environment":dict(sorted(totals.items())),
                "unused":dict(sorted(Counter(v[4] for v in unused).items())),
                "used_named_source_theorems":dict(sorted(Counter(v[4] for v in positions.values() if v[-1]).items())),
                "expression_only":{"nodes":sum(expression_only),"per_folder":dict(sorted(expression_folders.items())),
                                   "named_source_theorems":dict(sorted(expression_named.items()))},
                "edge_roles":dict(sorted(Counter(role_strings[x&7] for ns in out for x in ns).items())),
                "range_origin":dict(sorted(Counter(v[8] for v in positions.values()).items())),
                "missing_source_paths":sorted(set(v[3] for v in positions.values() if not v[5])),
                "source_position_audit":audit_ranges(positions, sources, lean),
                "components":len(sizes),"nontrivial_components":sum(s>1 for s in sizes),
                "largest_component":max(sizes),
                "self_edges":sum(1 for i,a in enumerate(out) for p in a if p>>3 == i),
                "artifacts":{f:{"sha256":digest(dest/f),"bytes":(dest/f).stat().st_size} for f in files}}
    with tempfile.TemporaryDirectory(dir=dest) as tmp:
        staged = Path(tmp)/"summary.json"
        staged.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        staged.replace(dest/"summary.json")
    return manifest


def audit_tables(dest, doc):
    """Recount the committed tables and independently walk all five roots."""
    folders, named, origins, unlocated = Counter(), Counter(), Counter(), Counter()
    names, node_folders, components_by_id = [""], [""], array("I", [0])
    component_sizes = Counter()
    component_example = {}
    roots, axioms, source_named = {}, {}, bytearray([0])
    previous = ""
    with gzip.open(dest/"nodes.tsv.gz", "rt", encoding="utf-8", newline="") as stream:
        reader=csv.DictReader(stream,delimiter="\t")
        if reader.fieldnames != NODE_FIELDS:
            raise ValueError("Unexpected node-table columns")
        for index, row in enumerate(reader,1):
            n, f, c = row["name"], row["folder"], int(row["component"])
            if int(row["id"]) != index or n <= previous or c <= 0 or folder(row["module"]) != f:
                raise ValueError(f"Invalid node {index}")
            previous=n
            names.append(n)
            node_folders.append(f)
            source_named.append(int(row["named_source_theorem"]))
            components_by_id.append(c)
            folders[f] += 1
            component_sizes[c] += 1
            component_example[c] = index
            origins[row["range_origin"]]+=1
            if not row["source_file"] or bool(row["line_start"]) != bool(row["line_end"]):
                raise ValueError(f"Incomplete file or line pair on {n}")
            if not row["line_start"]:
                unlocated[f]+=1
            elif not 0 < int(row["line_start"]) <= int(row["line_end"]):
                raise ValueError(f"Invalid bounds on {n}")
            if source_named[-1]:
                named[f]+=1
            if n in ROOTS:
                roots[n]=index
            if row["kind"]=="axiom":
                axioms[n]=index
    n = len(names)-1
    if (folders != doc["per_folder"] or named != doc["used_named_source_theorems"]
            or origins != doc["range_origin"] or dict(unlocated) != doc["source_position_audit"]["per_folder"]
            or n != doc["nodes"] or len(roots)!=5 or set(axioms)!=AXIOMS):
        raise ValueError("Node or source census does not reproduce the summary")
    components_n=len(component_sizes)
    large={c for c,size in component_sizes.items() if size>1}
    if (max(component_sizes)!=components_n or components_n!=doc["components"]
            or len(large)!=doc["nontrivial_components"] or max(component_sizes.values())!=doc["largest_component"]):
        raise ValueError("Component-size census differs from receipt")
    unused_counts=Counter()
    last=""
    with gzip.open(dest/"unused_project.tsv.gz","rt",encoding="utf-8",newline="") as stream:
        used_names=set(names)
        for r in csv.DictReader(stream,delimiter="\t"):
            f=r["folder"]
            if (f not in {"New","Lib"} or folder(r["module"])!=f or r["name"]<=last or r["name"] in used_names):
                raise ValueError("Unused rows overlap the union or are repeated")
            unused_counts[f]+=1
            last=r["name"]
    if unused_counts != doc["unused"] or any(folders[f]+unused_counts[f]!=v
                                            for f,v in doc["project_environment"].items()):
        raise ValueError("Unused rows disagree with complete project inventory")
    del used_names
    quotient=[array("I") for _ in range(components_n+1)]
    expression=[array("I") for _ in range(n+1)]
    internal, transpose = defaultdict(list), defaultdict(list)
    pair_count = self_count = 0
    role_counts=Counter()
    last_src=last_dst=0
    roles_accepted={b"|".join(role.encode() for bit,role in enumerate(ROLES) if mask&(1<<bit))
                    for mask in range(1,8)}
    with gzip.open(dest/"edges.tsv.gz","rb") as stream:
        if stream.readline()!=b"src\tdst\troles\n":
            raise ValueError("Unexpected edge-table columns")
        for line in stream:
            a,b,rs=line.rstrip(b"\n").split(b"\t")
            src,dst=int(a),int(b)
            if (rs not in roles_accepted or not 1<=src<=n or not 1<=dst<=n
                    or src<last_src or (src==last_src and dst<=last_dst)):
                raise ValueError("Repeated, unordered or invalid edge")
            last_src,last_dst=src,dst
            pair_count+=1
            role_counts[rs]+=1
            self_count+=int(src==dst)
            if rs!=b"structural":
                expression[src].append(dst)
            c,d=components_by_id[src],components_by_id[dst]
            if c<d:
                raise ValueError("Condensation is not sinks-first")
            if c!=d:
                quotient[c].append(d)
            elif c in large:
                internal[src].append(dst)
                transpose[dst].append(src)
    if (pair_count!=doc["edges"] or self_count!=doc["self_edges"]
            or {k.decode():v for k,v in role_counts.items()}!=doc["edge_roles"]):
        raise ValueError("Edge, role or self-loop census differs")
    def walk(graph, seeds):
        seen=set(seeds)
        stack=list(seeds)
        while stack:
            for w in graph[stack.pop()]:
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
        return seen
    for c in large:
        for orientation in [internal,transpose]:
            if len(walk(orientation, [component_example[c]])) != component_sizes[c]:
                raise ValueError("Component lacks directed internal connectivity")
    es=walk(expression, roots.values())
    if (len(es)!=doc["expression_only"]["nodes"]
            or Counter(node_folders[i] for i in es)!=doc["expression_only"]["per_folder"]
            or Counter(node_folders[i] for i in es if source_named[i])!=doc["expression_only"]["named_source_theorems"]):
        raise ValueError("Five-root expression-only closure differs")
    masks=bytearray(components_n+1)
    for bit,name in enumerate(ROOTS):
        masks[components_by_id[roots[name]]] |= 1<<bit
    for c in range(components_n,0,-1):
        m=masks[c]
        if not m:
            raise ValueError("Component unreachable from all five roots")
        for d in quotient[c]:
            masks[d] |= m
    for bit,name in enumerate(ROOTS):
        claimed=doc["roots"][name]
        count=sum(size for c,size in component_sizes.items() if masks[c] & (1<<bit))
        ax={a for a,i in axioms.items() if masks[components_by_id[i]] & (1<<bit)}
        if count!=claimed["reachable"] or ax!=set(claimed["axioms"]):
            raise ValueError(f"Reachability or axioms differ at {name}")


def check(atlas):
    dest = atlas/"progress/proof_dag"
    doc = json.loads((dest/"summary.json").read_bytes())
    if (doc["pin"] != PIN or doc["mathlib"] != MATHLIB or set(doc["roots"]) != set(ROOTS)
            or doc["probe_sha256"] != digest(atlas/"targets/G/checks/ProofDAG.lean")):
        raise ValueError("Invalid pins or unpublished probe revision")
    for name,meta in doc["artifacts"].items():
        if digest(dest/name) != meta["sha256"] or (dest/name).stat().st_size != meta["bytes"]:
            raise ValueError(f"{name}: compressed evidence differs from receipt")
    if set(doc["artifacts"]) != {"nodes.tsv.gz","edges.tsv.gz","unused_project.tsv.gz"}:
        raise ValueError("Incomplete graph files")
    n = doc["nodes"]
    if sum(doc["per_folder"].values()) != n:
        raise ValueError("Folder counts differ from the kernel census")
    if sum(doc["edge_roles"].values()) != doc["edges"] or not 0 < doc["expression_only"]["nodes"] <= n:
        raise ValueError("Expression/structural dependency counts differ")
    for f in ("New", "Lib"):
        if doc["project_environment"][f] != doc["unused"][f] + doc["per_folder"][f]:
            raise ValueError("Used/unused counts differ")
    if any(set(x["axioms"]) != AXIOMS for x in doc["roots"].values()):
        raise ValueError("Unexpected root axioms")
    audit_tables(dest, doc)
    print(f"KH1 graph: {n:,} declarations, {doc['edges']:,} direct dependency pairs, five roots.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=ROOT)
    p.add_argument("--raw",type=Path,help="directory populated by targets/G/checks/ProofDAG.lean")
    p.add_argument("--g",type=Path,help="pinned local grh-lean checkout")
    p.add_argument("--toolchain",type=Path,help="pinned local Lean installation root")
    args=p.parse_args()
    if args.raw:
        if not args.g or not args.toolchain:
            p.error("--raw also requires --g and --toolchain")
        pack(args.root, args.raw, args.g, args.toolchain)
    check(args.root)


if __name__ == "__main__":
    main()
