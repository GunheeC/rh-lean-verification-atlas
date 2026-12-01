"""Check KH2 against an isolated exact export of the pinned lean4lean source."""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile

from kernel_guide import PIN, ROOT
from weekly_sources import read_blob


def verify(checkout, root=ROOT):
    patch = root / 'tools/kh2/lean4lean-kh2.patch'
    env = {**os.environ, 'GIT_ALLOW_PROTOCOL': 'file', 'GIT_NO_LAZY_FETCH': '1', 'GIT_TERMINAL_PROMPT': '0'}
    with tempfile.TemporaryDirectory() as tmp:
        tree = Path(tmp)
        # Populate original files from immutable Git blobs, never from the vendor worktree.
        paths = subprocess.check_output(['git', '-C', str(checkout), 'ls-tree', '-r', '--name-only',
                                         '-z', PIN], env=env).decode().split('\0')
        originals = [p for p in paths if p]
        # Only modified original files are needed to check contexts and perform a reverse replay.
        changed = subprocess.check_output(['git', 'apply', '--numstat', '-z', str(patch)], cwd=tree, env=env)
        touched = []
        for record in changed.decode().rstrip('\0').split('\0'):
            name = record.split('\t',2)[2]
            if not name or Path(name).is_absolute() or '..' in Path(name).parts:
                raise ValueError(f'Invalid KH2 patch path {name}')
            touched.append(name)
        baseline = {}
        for name in touched:
            dest = tree / name
            if name in originals:
                baseline[name] = read_blob(checkout, PIN, name, {})
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(baseline[name])
        def apply(*flags):
            subprocess.run(['git', 'apply', '--whitespace=error', *flags, str(patch)], cwd=tree, env=env, check=True)
        apply('--check')
        apply()
        for name in touched:
            header = (tree/name).read_text()[:1400]
            if 'Apache-2.0' not in header or 'KH2' not in header:
                raise ValueError(f'{name}: missing license or change notice')
        apply('--reverse', '--check')
        apply('--reverse')
        for name in touched:
            path = tree/name
            if (path.read_bytes() if path.exists() else None) != baseline.get(name):
                raise ValueError(f'{name}: reverse replay changed the pristine bytes')
    return touched


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lean4lean', type=Path, required=True)
    args = parser.parse_args()
    print('KH2 patch applied and reversed at', PIN, 'in an isolated copy:', ', '.join(verify(args.lean4lean)))
