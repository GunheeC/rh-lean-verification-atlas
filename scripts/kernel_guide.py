"""Verify source citations and the bilingual structure of the kernel reading guide."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re

from skeleton_check import ROOT
from weekly_sources import read_blob

PIN = "23fd0341e823a332ce5df21a1897c8afcbf34471"
REPO = "https://github.com/digama0/lean4lean"
PREFIX = REPO + "/blob/" + PIN + "/"
LINKS = re.compile(r"\]\((https://github\.com/digama0/lean4lean[^\s)]*)\)")
DOCS = ("KERNEL_FOR_HUMANS.md", "KERNEL_FOR_HUMANS.ko.md")
REGISTER = Path("docs/kernel/source_ranges.json")


def cite(url):
    if not url.startswith(PREFIX):
        raise ValueError(f"Expected a line citation at pinned lean4lean: {url}")
    match = re.fullmatch(r"([A-Za-z0-9_./-]+)#L([1-9]\d*)(?:-L([1-9]\d*))?", url[len(PREFIX):])
    if not match:
        raise ValueError(f"Invalid lean4lean file or lines: {url}")
    path = match[1]
    first, last = int(match[2]), int(match[3] or match[2])
    if PurePosixPath(path).is_absolute() or '..' in PurePosixPath(path).parts or first > last:
        raise ValueError(f"Invalid lean4lean source range: {url}")
    return path, first, last


def guide_links(text):
    sections = [int(x) for x in re.findall(r"^##\s+(\d+)[.)]\s", text, re.M)]
    if sections != list(range(1,19)):
        raise ValueError(f"Expected 18 sequential chapters, saw {sections}")
    for para in re.split(r'\n\s*\n', text.strip()):
        if not para.startswith(('#', '**provenance: ai**')):
            raise ValueError(f"Unmarked guide paragraph: {para[:85]}")
        if para.startswith("**provenance: ai**") and not re.search(r"\[[^\]]+\]\([^()]+\)", para):
            raise ValueError(f"Unreferenced guide paragraph: {para[:85]}")
    return set(LINKS.findall(text))


def toolchain_ranges(root, urls, toolchain, saved):
    # This reader source is G's already registered toolchain release.
    version = json.loads((root / 'targets/targets.json').read_bytes())['targets']['G']['lean']
    base = 'https://github.com/leanprover/lean4/blob/' + version + '/src/'
    if toolchain:
        version_header = (toolchain / 'include/lean/version.h').read_text()
        numbers = [re.search(r'#define LEAN_VERSION_'+part+r' (\d+)', version_header)[1]
                   for part in ['MAJOR','MINOR','PATCH']]
        if 'v'+'.'.join(numbers) != version:
            raise ValueError('Local Lean distribution is a different release')
    results = {}
    for url in sorted(urls):
        if not url.startswith(base):
            raise ValueError(f'Expected G toolchain release: {url}')
        path, first, last = cite(PREFIX + url[len(base):])
        if toolchain:
            # The release binary distribution installs repository src/ under src/lean/.
            raw = (toolchain / 'src/lean' / path).read_bytes()
            lines = raw.splitlines(keepends=True)
            if last > len(lines):
                raise ValueError(f'{url}: beyond end of toolchain source')
            results[url] = dict(file_sha256=hashlib.sha256(raw).hexdigest(),
                                range_sha256=hashlib.sha256(b''.join(lines[first-1:last])).hexdigest())
        else:
            results[url] = saved[url]
    return results


def source_ranges(urls, checkout, saved, files_key, ranges_key):
    cached_files = saved.get(files_key, {})
    cached_ranges = saved.get(ranges_key, {})
    files, ranges, blobs = {}, {}, {}
    for url in sorted(urls):
        path, first, last = cite(url)
        if checkout and path not in blobs:
            raw = read_blob(checkout, PIN, path, {})
            blobs[path] = raw.splitlines(keepends=True)
            files[path] = dict(lines=len(blobs[path]), sha256=hashlib.sha256(raw).hexdigest(),
                               git_blob=hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest())
        if not checkout:
            files[path] = cached_files[path]
        if last > files[path]['lines']:
            raise ValueError(f'{url}: runs beyond the file')
        ranges[url] = (hashlib.sha256(b''.join(blobs[path][first-1:last])).hexdigest()
                       if checkout else cached_ranges[url])
        if not re.fullmatch('[0-9a-f]{64}', ranges[url]):
            raise ValueError(f'{url}: invalid source digest')
    return files, ranges


def verify(root, checkout=None, refresh=False, toolchain=None):
    dest = root / REGISTER
    urls, tool_urls = set(), set()
    for filename in DOCS:
        text = (dest.parent / filename).read_text()
        urls.update(guide_links(text))
        tool_urls.update(re.findall(r"\]\((https://github\.com/leanprover/lean4/blob/[^\s)]*)\)", text))
    if not urls:
        raise ValueError('The guide needs pinned kernel source ranges')
    if refresh and not checkout:
        raise ValueError('Refreshing the register requires local pinned source')
    saved = {} if refresh else json.loads(dest.read_bytes())
    files,ranges = source_ranges(urls, checkout, saved, 'files', 'ranges')
    design = (root / 'tools/kh2/DESIGN.md').read_text()
    kh2_files,kh2_ranges = source_ranges(set(LINKS.findall(design)), checkout, saved, 'kh2_files', 'kh2_ranges')
    register = dict(kh2_files=kh2_files, kh2_ranges=kh2_ranges, provenance='ai', commit=PIN, files=files, ranges=ranges,
                    toolchain_ranges=toolchain_ranges(root, tool_urls, toolchain, saved.get('toolchain_ranges', {})))
    if refresh:
        dest.write_text(json.dumps(register,ensure_ascii=False,indent=2)+'\n')
    elif register != saved:
        raise ValueError('Kernel guide citations differ from the pinned source register')
    return len(files),len(ranges)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lean4lean', type=Path, help='local source tree containing the pinned Git objects')
    parser.add_argument('--refresh', action='store_true')
    parser.add_argument('--lean-toolchain', type=Path, help='optional installed G toolchain for direct source checks')
    args = parser.parse_args()
    files, ranges = verify(ROOT,args.lean4lean,args.refresh,args.lean_toolchain)
    print(f'Kernel guide: {ranges} pinned ranges in {files} source files.')
