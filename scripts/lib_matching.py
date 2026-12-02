"""Render the Round 14 source-inspection register, optionally reproducing it from pinned Git objects."""
import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parents[1]
PIN = '72fead102f663d5c7a407964a13dc0cf9d977207'
REFS = 'grh/REFERENCES.md'
COLS = ['row_id', 'kind', 'nodes', 'reference_line', 'listed_modules', 'lean_declaration',
        'file:line', 'statement_sha256', 'section_context_sha256', 'module_note', 'non_mathlib_definitions', 'cited_source_as_given',
        'claimed_location', 'upstream_state', 'association', 'weakened', 'source_checked',
        'judge', 'time_minutes', 'provenance']
STATES = {'compared, place confirmed': 66, 'not compared, no place given': 8,
          'place confirmed at second hand': 35, 'work found, no place given': 119}
SEP = ' ; '
CITATION_DIGEST = '4721d381b419301c6d5fdd39ebae1afa21b16cd8de9cdee412326c8d131eb2d5'
INSPECTION = Path('progress/lib_matching_notes.json')
IDENT = r"[\w\u2080-\u209f\u1d62-\u1d6a\u1d9c-\u1dbf'’]+"
TOKEN = re.compile(IDENT + r"(?:\." + IDENT + r")*")
DECL = re.compile(r"^(?:@\[[^\n]*?\]\s*)?(?:(?:private|protected|noncomputable|public|unsafe|opaque)\s+)*"
                  r"(theorem|lemma|def|abbrev|class|structure|inductive)\s+(" + TOKEN.pattern + ")")
SCOPE = re.compile(r'^(?:noncomputable )?(namespace|section)(?:\s+([\w.\']+))?\s*$')
END = re.compile(r'^end(?:\s+[\w.\']+)?\s*$')
ANALYTIC = ['New/Reduction/Zeros/Criterion', 'New/Reduction/Zeros/PrimeError',
            'New/Reduction/Zeros/PrimeNumberTheorem', 'New/Reduction/OneSidedBound', 'New/Main']


def sha(data):
    return hashlib.sha256(data).hexdigest()


def demand(ok, message):
    if not ok:
        raise ValueError(message)


def pinned_source(repository):
    """git archive reads the immutable object and never touches the owner's growing build."""
    raw = subprocess.check_output(['git', '--no-replace-objects', '-C', str(repository),
                                   'archive', PIN, REFS, 'grh/src'])
    with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
        return {e.name: tar.extractfile(e).read().decode() for e in tar.getmembers()
                if e.isfile() and (e.name == REFS or e.name.endswith('.lean'))}


def parse_references(source):
    refs = []
    for number, line in enumerate(source.splitlines(), 1):
        cells = [c.strip() for c in line.split('|')]
        if len(cells) == 5 and cells[2] in STATES:
            modules = re.findall(r'`([^`]+)`', cells[3])
            demand(modules and all(m.startswith(('Lib/', 'New/')) for m in modules), 'Invalid reference modules')
            refs.append((str(number), cells[1], cells[2], SEP.join(modules)))
    return refs


def reference_digest(refs):
    return sha(json.dumps(refs, separators=(',', ':'), ensure_ascii=False).encode())


def mask_source(s):
    """Blank comments (nested) and string literal contents, preserving headings' offsets."""
    out = list(s)
    pattern = re.compile(r'/-|-\/|--|"|\\.')
    level = 0
    quoted = False
    start = 0
    line_end = 0
    for m in pattern.finditer(s):
        pos, token = m.start(), m[0]
        if pos < line_end:
            continue
        if level:
            if token == '/-':
                level += 1
            elif token == '-/':
                level -= 1
                if not level:
                    out[start:m.end()] = re.sub(r'[^\n]', ' ', s[start:m.end()])
        elif quoted:
            if token == '"':
                quoted = False
                out[start:m.end()] = re.sub(r'[^\n]', ' ', s[start:m.end()])
        elif token == '/-':
            start = pos
            level = 1
        elif token == '--':
            line_end = s.find('\n', pos)
            if line_end < 0:
                line_end = len(s)
            out[pos:line_end] = ' ' * (line_end - pos)
        elif token == '"':
            start = pos
            quoted = True
    return ''.join(out)


@dataclass(frozen=True)
class Declaration:
    name: str
    module: str
    kind: str
    line: int
    start: int
    variables: tuple


class Corpus:
    def __init__(self, files):
        self.source = {}
        self.code = {}
        self.decls = defaultdict(list)
        self.modules = defaultdict(list)
        self.defs = defaultdict(set)
        self.lib_theorems = defaultdict(set)
        for path, raw in files.items():
            if not path.endswith('.lean'):
                continue
            module = path.removeprefix('grh/src/').removesuffix('.lean')
            self.source[module] = raw
            code = self.code[module] = mask_source(raw)
            scopes, variables = [], []
            offset = 0
            lines = code.splitlines(keepends=True)
            for line_num, line in enumerate(lines, 1):
                matched = SCOPE.match(line)
                if matched:
                    scopes.append((matched[1], matched[2], len(variables)))
                elif END.match(line) and scopes:
                    _, _, kept = scopes.pop()
                    del variables[kept:]
                elif line.startswith('variable '):
                    block = line.strip()
                    for continuation in lines[line_num:line_num+20]:
                        if not continuation.startswith((' ', '\t')):
                            break
                        block += ' ' + continuation.strip()
                    variables.append(block)
                else:
                    decl = DECL.match(line)
                    if decl:
                        prefix = '.'.join(n for typ, n, _ in scopes if typ == 'namespace' and n)
                        label = decl[2]
                        name = label.removeprefix('_root_.') if label.startswith('_root_.') else '.'.join(filter(None, (prefix, label)))
                        d = Declaration(name, module, decl[1], line_num, offset, tuple(variables))
                        self.modules[module].append(d)
                        self.decls[name].append(d)
                        short = name.split('.')[-1]
                        if decl[1] in ('lemma', 'theorem') and module.startswith('Lib/'):
                            self.lib_theorems[short].add(name)
                        elif decl[1] not in ('lemma', 'theorem'):
                            self.defs[short].add(name)
                offset += len(line)

    @lru_cache(maxsize=768)
    def header(self, d):
        """Literal declaration prefix before a top-level := or where, retaining nested assignments."""
        raw, code = self.source[d.module], self.code[d.module]
        depth = 0
        for m in re.finditer(r':=|\bwhere\b|[(){}\[\]⟨⟩⦃⦄]|\n(?:theorem|lemma|def|end)\b', code[d.start:]):
            token = m[0]
            if token in ('(', '{', '[', '⟨', '⦃'):
                depth += 1
            elif token in (')', '}', ']', '⟩', '⦄'):
                depth -= 1
            elif not depth and token in (':=', 'where'):
                return raw[d.start:d.start+m.start()].rstrip()
            elif token.startswith('\n'):
                break
        raise ValueError(f'Cannot delimit declaration {d.module}:{d.line} {d.name}')

    def context_hash(self, d):
        return sha(json.dumps([d.name, d.variables], ensure_ascii=False, separators=(',', ':')).encode())

    def note_location(self, module):
        text = self.source[module]
        start = text.find('## Relation to the literature')
        if start < 0:
            start = text.find('/-!')
        demand(start >= 0, 'Missing file note '+module)
        return f'grh/src/{module}.lean:{text.count(chr(10),0,start)+1}'

    def candidates(self, d):
        """Names *explicitly spelled* in the statement and its in-scope variable declarations."""
        header = self.header(d)
        # Include a section-variable type only when its binder occurs in the header.
        tokens = set(TOKEN.findall(mask_source(header)))
        for block in reversed(d.variables):
            binders = re.findall(r"[({\[]\s*([^:{}()\[\]]+?)\s*:", block)
            if any(t in tokens for names in binders for t in names.split()):
                tokens.update(TOKEN.findall(block))
        found = set()
        for token in tokens:
            short = token.split('.')[-1]
            if token in self.decls and self.decls[token][0].kind not in ('theorem','lemma'):
                found.add(token)
                continue
            matches = self.defs.get(short, set())
            if '.' in token:
                qualified = {n for n in matches if n.endswith('.'+token)}
                if len(qualified) == 1:
                    found.update(qualified)
                    continue
            # Common overloaded operations and parameter names are left unresolved.
            if (len(short) >= 4 and ('_' in short or any(c.isupper() for c in short))
                    and len(matches) == 1):
                found.update(matches)
        found.discard(d.name)
        return ', '.join(sorted(found)) if found else 'none identified lexically (implicit/notation TODO)'

    def theorem(self, module, name):
        names = [d for d in self.modules[module] if d.kind in ('theorem','lemma') and
                 (d.name == name or d.name.endswith('.'+name))]
        if len(names) != 1:
            raise ValueError(f'Expected one theorem for {module} / {name}, found {len(names)}')
        return names[0]

    def representative(self, module):
        """A theorem named in the module's own overview is a reading candidate only."""
        raw = self.source[module]
        header = re.search(r'/-!.*?-/', raw, re.S)
        if not header:
            return None
        overview = re.split(r'Notions from other files|## Relation to the literature', header[0])[0]
        for name in re.findall(r'`([^`]+)`', overview):
            try:
                return self.theorem(module, name)
            except ValueError:
                pass
        return None


def lean_rows(corpus, modules, override):
    """Keep one element per referenced module, including explicit unresolved positions."""
    for module in modules:
        name = override.get(module)
        yield corpus.theorem(module, name) if name else corpus.representative(module)


def nodes_using_lib(root):
    by_name = defaultdict(set)
    for path in sorted((root/'skeleton/nodes').glob('RH.1*.json')):
        n = json.loads(path.read_bytes())
        if n['id'] != 'RH.1' and not n['id'].startswith('RH.1.'):
            continue
        for name in n.get('lib_inputs', []):
            if name not in n.get('mathlib_input_sources', {}):
                by_name[name].add(n['id'])
        for a in n['anchors']['G'] or []:
            if '/src/Lib/' in a['path']:
                by_name[a['declaration']].add(n['id'])
    return by_name


def source_calls(corpus):
    """Identify distinctive theorem tokens in the five files, conditional on their imports."""
    imports = {module: [m.replace('.', '/') for m in re.findall(r'^import ([\w.]+)', code, re.M)]
               for module, code in corpus.code.items()}
    uses = defaultdict(set)
    for module in ANALYTIC:
        visible, pending = set(), list(imports[module])
        while pending:
            m = pending.pop()
            if m in visible:
                continue
            visible.add(m)
            pending.extend(imports.get(m, ()))
        for token in set(TOKEN.findall(corpus.code[module])):
            short = token.split('.')[-1]
            if len(short) < 6 or ('_' not in short and '.' not in token):
                continue
            candidates = [n for n in corpus.lib_theorems.get(short, ())
                          if len(corpus.decls[n]) == 1 and corpus.decls[n][0].module in visible
                          and ('.' not in token or n == token or n.endswith('.'+token))]
            if len(candidates) == 1:
                uses[candidates[0]].add(module)
    return uses


def blank(row_id, kind):
    return dict.fromkeys(COLS, '') | {'row_id':row_id, 'kind':kind, 'weakened':'unknown',
                                     'source_checked':'no', 'provenance':'ai'}


def compute(root, files):
    corpus = Corpus(files)
    refs = parse_references(files[REFS])
    notes = json.loads((root/INSPECTION).read_bytes())
    demand(notes['provenance']=='ai', 'Missing AI provenance for local inspection notes')
    rows = []
    by_module = defaultdict(list)
    for line, citation, state, module_cell in refs:
        row = blank('R'+line, 'reference')
        modules = module_cell.split(SEP)
        curated = notes['references'].get(line, {})
        anchors = list(lean_rows(corpus, modules, curated.get('declarations', {})))
        demand(set(curated.get('declarations', {})) <= set(modules), f'Wrong cited module on line {line}')
        row.update(reference_line=line, cited_source_as_given=citation, upstream_state=state, listed_modules=module_cell,
                   claimed_location=curated.get('location') or ('no place in upstream register' if 'no place given' in state else 'TODO exact location; upstream status only'),
                   weakened=curated.get('weakened', 'unknown'))
        row['lean_declaration'] = SEP.join(d.name if d else 'TODO declaration' for d in anchors)
        row['file:line'] = SEP.join(f'grh/src/{m}.lean:{d.line}' if d else f'{REFS}:{line}' for m,d in zip(modules,anchors))
        row['statement_sha256'] = SEP.join(sha(corpus.header(d).encode()) if d else 'TODO' for d in anchors)
        row['section_context_sha256'] = SEP.join(corpus.context_hash(d) if d else 'TODO' for d in anchors)
        row['module_note'] = SEP.join(map(corpus.note_location, modules))
        row['non_mathlib_definitions'] = SEP.join(corpus.candidates(d) if d else 'TODO' for d in anchors)
        row['association'] = SEP.join(curated.get('relations',{}).get(m,'module overview candidate; theorem correspondence unverified') if d else 'module only; theorem correspondence TODO' for m,d in zip(modules,anchors))
        rows.append(row)
        for module in modules:
            by_module[module].append(line)
    named = nodes_using_lib(root)
    spelled = source_calls(corpus)
    for name in sorted(named.keys() | spelled.keys()):
        decls = [d for d in corpus.decls[name] if d.kind in ('lemma', 'theorem') and d.module.startswith('Lib/')]
        demand(len(decls)==1, 'Unresolved Lib boundary declaration '+name)
        d, = decls
        row = blank('L-'+name, 'reduction-input')
        row['nodes'] = ', '.join(sorted(named[name]))
        row['listed_modules'] = d.module
        row['lean_declaration'] = name
        row['file:line'] = f'grh/src/{d.module}.lean:{d.line}'
        row['statement_sha256'] = sha(corpus.header(d).encode())
        row['section_context_sha256'] = corpus.context_hash(d)
        row['module_note'] = corpus.note_location(d.module)
        row['non_mathlib_definitions'] = corpus.candidates(d)
        lines = by_module[d.module]
        curated = notes['inputs'].get(name,{})
        if 'reference_lines' in curated:
            lines = curated['reference_lines']
            demand(set(lines) <= set(by_module[d.module]), 'Wrong input citation '+name)
        row['reference_line'] = ', '.join(lines)
        row['cited_source_as_given'] = SEP.join(refs[int(l)-14][1] for l in lines) if lines else 'unverified/TODO work for this declaration'
        module_note = notes.get('input_modules',{}).get(d.module,{})
        if not lines:
            row['cited_source_as_given'] = curated.get('citation', module_note.get('citation',row['cited_source_as_given']))
        row['claimed_location'] = curated.get('location',module_note.get('location','TODO theorem-level location'))
        row['association'] = ('named by skeleton' if named[name] else 'source-inspection candidate')
        if spelled[name]:
            row['association'] += ' / token in '+', '.join(sorted(spelled[name]))
        if lines:
            row['association'] += ' / citations catalogued at module level'
        elif d.module in notes.get('input_modules',{}):
            row['association'] += ' / module note; individual printed theorem unverified'
        row['weakened'] = curated.get('weakened','unknown')
        rows.append(row)
    return rows


def verify(rows, root):
    refs = [(r['reference_line'],r['cited_source_as_given'],r['upstream_state'],r['listed_modules'])
            for r in rows if r['kind']=='reference']
    demand(reference_digest(refs) == CITATION_DIGEST and Counter(r[2] for r in refs) == STATES,
           'Upstream coverage changed (228 citation rows, 253 module mentions)')
    demand(sum(len(modules.split(SEP)) for _,_,_,modules in refs)==253, 'Wrong module-mention count')
    demand(len(set(r['row_id'] for r in rows))==len(rows), 'Duplicate row identity')
    demands = nodes_using_lib(root)
    inputs = {r['lean_declaration']:r for r in rows if r['kind']=='reduction-input'}
    demand(demands.keys() <= inputs.keys(), 'Missing RH.1 Lib theorem(s): '+str(demands.keys()-inputs.keys()))
    for name,r in inputs.items():
        demand(set(r['nodes'].split(', '))-{''} == demands.get(name,set()), 'Stale node coverage for '+name)
    for r in rows:
        demand(list(r)==COLS and all(isinstance(v,str) for v in r.values()), 'Unexpected CSV schema')
        demand(r['weakened'] in ('yes','no','unknown') and r['source_checked']=='no'
               and not r['judge'] and not r['time_minutes'] and r['provenance']=='ai', 'Invalid draft evidence state')
        demand(r['kind'] in ('reference','reduction-input') and r['association'], 'Missing row scope')
        hashes=r['statement_sha256'].split(SEP)
        demand(len(hashes)==len(r['file:line'].split(SEP))==len(r['lean_declaration'].split(SEP)), 'Inconsistent statement anchors')
        demand(all(h == 'TODO' or re.fullmatch(r'[0-9a-f]{64}',h) for h in hashes), 'Invalid statement digest')
        slots = len(hashes)
        demand(len(r['section_context_sha256'].split(SEP)) == slots
               and all(re.fullmatch(r'[0-9a-f]{64}|TODO', h) for h in r['section_context_sha256'].split(SEP)),
               'Invalid section context')
        demand(len(r['module_note'].split(SEP)) == slots, 'Missing source-note location')
        if r['kind']=='reference':
            demand(r['row_id']=='R'+r['reference_line'], 'Wrong citation row ID')
        else:
            demand(r['row_id']=='L-'+r['lean_declaration'], 'Wrong input row ID')
            demand(hashes!=['TODO'] and r['file:line'].startswith('grh/src/Lib/'), 'Incomplete reduction boundary')


def csv_text(rows):
    buffer = io.StringIO(newline='')
    writer=csv.DictWriter(buffer, COLS, lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def markdown(rows):
    sections=[('reference','Upstream citations'),('reduction-input','Lib inputs to the drafted reduction')]
    content=['# Literature matching register', '',
             'provenance: ai · Round 14 source-inspection draft at G `'+PIN+'`. [Machine-readable table](lib_matching.csv).','',
             'provenance: ai · The 228 bibliography rows preserve the source order of the named citation, upstream comparison state and all 253 module mentions. R14, for example, denotes line 14 of `grh/REFERENCES.md`. Source-note attributions identify the theorem or restriction discussed in pinned G. A topic or overview candidate gives a reading anchor wherever the exact correspondence remains open. Citation title variants and duplicate titles retain their upstream row IDs. A reading candidate carries no credit for matching a theorem in print. The upstream register also lists 122 further files outside its 228-row comparison.','',
             'provenance: ai · Each input row identifies a theorem named by a reduction node or a distinctive reference spelled in the five reduction sources within their import closure. The latter is a source-inspection candidate. Repeated references to a declaration share one input row. The kernel dependency extraction belongs to a later round.','',
             'provenance: ai · Read multiple locations and hashes in module order. SHA-256 covers the literal UTF-8 declaration header through the last non-whitespace byte before its top-level proof delimiter. The separate context digest hashes compact UTF-8 JSON [source-qualified name, list of preceding in-scope variable declarations], preserving their internal spacing and joining continuation lines with one space after stripping. This records potential section binders, prior to elaboration. The module_note column locates the source discussion or overview. The definition column lists identifiable project definitions in source spelling, including explicit section-variable types. Overloads, coercions, implicit instances, notation and transitive unfolding remain TODO.','',
             'provenance: ai · A numbered place is a claim in the pinned Lean project. A weakening marked yes records an explicit scope restriction in its file note. The text of every external work remains unverified in this round. Each row has source_checked=no and blank judge and time fields.','']
    def cell(s):
        return s.replace('|',r'\|').replace('\n',' ')
    # The CSV retains a single wide record. Split its fields by shared row ID for reading.
    tables = [
        ('Attribution and scope', ['row_id','cited_source_as_given','claimed_location','upstream_state',
                                   'association','weakened','provenance']),
        ('Lean source anchors', ['row_id','nodes','reference_line','listed_modules','module_note',
                                 'lean_declaration','file:line','provenance']),
        ('Statement identity and review', ['row_id','statement_sha256','section_context_sha256',
                                          'non_mathlib_definitions','source_checked','judge',
                                          'time_minutes','provenance'])]
    for kind,title in sections:
        content += ['## '+title,'']
        for heading,columns in tables:
            content += ['### '+heading,'','| '+' | '.join(columns)+' |','|'+'|'.join(['---']*len(columns))+'|']
            for row in rows:
                if row['kind']==kind:
                    content.append('| '+' | '.join(cell(row[k]) for k in columns)+' |')
            content.append('')
    return '\n'.join(content)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=ROOT)
    p.add_argument('--g',type=Path,help='read immutable G source files from this local Git checkout')
    p.add_argument('--check',action='store_true')
    args=p.parse_args()
    dest=args.root/'progress/lib_matching.csv'
    if args.g:
        rows=compute(args.root,pinned_source(args.g))
    else:
        with dest.open(encoding='utf-8',newline='') as f:
            rows=list(csv.DictReader(f))
    verify(rows,args.root)
    fingerprint = dest.with_suffix('.sha256')
    checksum = (sha(csv_text(rows).encode())+'  lib_matching.csv\n').encode()
    if args.check or not args.g:
        demand(fingerprint.read_bytes()==checksum, 'Mismatch against source-generated CSV digest')
    else:
        fingerprint.write_bytes(checksum)
    for path,content in [(dest,csv_text(rows)),(dest.with_suffix('.md'),markdown(rows))]:
        if args.check:
            demand(path.read_bytes()==content.encode(), 'Stale '+str(path.name))
        elif not path.exists() or path.read_bytes()!=content.encode():
            path.write_bytes(content.encode())
    print(f'228 citation rows and {len(rows)-228} distinct Lib declaration rows; all external works unverified')
if __name__=='__main__':
    main()
