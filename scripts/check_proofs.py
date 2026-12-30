"""Check the local proof index. Use --lean and --mathlib to actually replay proofs."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from check_reconstruction import ROOT, require

PROOFS = ROOT / 'review/proofs'
VERSION = '4.24.0'
MATHLIB = 'f897ebcf72cd16f89ab4577d0c826cd14afaafc7'
STANDARD = {'propext', 'Quot.sound', 'Classical.choice'}


def theorem_names(path, text):
    # Deliberately restrict these small review files to a single namespace.
    # Never treat this format check as validation of an untrusted Lean program.
    namespace = re.findall(r'(?m)^namespace (\w+)\s*$', text)
    require(namespace == [path.stem] and text.rstrip().endswith('end ' + path.stem),
            f'{path}: expected one matching namespace')
    names = re.findall(r'(?m)^theorem ([A-Za-z][A-Za-z0-9_]*)(?=\s|:)', text)
    require(names and len(set(names)) == len(names), f'{path}: missing or repeated theorem')
    require(len(re.findall(r'(?m)^[^/\n-]*\b(?:theorem|lemma|example)\b', text)) == len(names),
            f'{path}: use explicit named theorems at column 1')
    require(not re.search(r'\b(sorry|sorryAx|admit|native_decide|axiom|unsafe)\b|(?m:^\s*#)', text),
            f'{path}: review unproved or unchecked code')
    return [f'{path.stem}.{name}' for name in names]


def inspect_axioms(output, names):
    seen = set()
    for name, deps in re.findall(
            r"(?m)^'([\w.]+)' (?:does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])\s*$",
            output):
        require(name not in seen, 'repeated report '+name)
        seen.add(name)
        extra = {s.strip() for s in deps.split(',') if s.strip()} - STANDARD
        require(not extra, f'{name}: unexpected axioms {sorted(extra)}')
    require(seen == set(names), f'incomplete axiom report, check {sorted(seen ^ set(names))}')


def run(args, env, directory):
    result = subprocess.run(args, cwd=directory, env=env, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if result.returncode:
        raise ValueError(result.stdout)
    return result.stdout


def replay(path, names, lean, mathlib):
    env = os.environ.copy()
    env['PATH'] = str(lean.parent) + os.pathsep + env['PATH']
    text = path.read_text().rstrip() + '\n\n'
    text += ''.join(f'#print axioms {n}\n' for n in names)
    with tempfile.TemporaryDirectory() as d:
        work = Path(d)
        probe = work / path.name
        probe.write_text(text)
        cmd = [str(lean), '-DwarningAsError=true', str(probe)]
        if path.parent != PROOFS:
            work = mathlib
            expected = 'leanprover/lean4:v'+VERSION
            require((work/'lean-toolchain').read_text().strip() == expected,
                    'use the Mathlib release for '+expected)
            cmd = [str(lean.with_name('lake')), 'env', *cmd]
        report = run(cmd, env, work)
        inspect_axioms(report, names)
        print(report.strip())


def check_index(files, ledger, scopes):
    # The public book never imports this index. Only the named lemmas are claimed.
    available = {n for names in files.values() for n in names}
    require(len(available) == sum(map(len, files.values())), 'duplicate qualified theorem')
    indexed = set()
    for row in ledger.splitlines():
        if not row.startswith('| '):
            continue
        fields = [s.strip() for s in row.strip('|').split('|')]
        if fields[0] == '文件':
            continue
        require(len(fields) == 5 and all(fields), 'incomplete claim '+row)
        space, claims, keys, statement, limits = fields
        require(statement != limits, 'state the limitation for '+space)
        require(len(keys.split()) == len(set(keys.split())), 'repeated reading entry in '+row)
        for name in claims.split():
            key = space+'.'+name
            require(key in available and key not in indexed, 'missing or repeated theorem '+key)
            indexed.add(key)
        for key in keys.split():
            require(key in scopes, 'missing reading entry '+key)
    require(available == indexed, f'missing scope for {sorted(available-indexed)}')


def snapshot(files):
    # Detect edits since a local full run. This is not a proof certificate.
    return {'lean': VERSION, 'mathlib': MATHLIB, 'theorems': sum(map(len, files.values())),
            'sha256': {p.relative_to(PROOFS).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                       for p in sorted([*files, PROOFS/'claims.md'])}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lean', nargs='?', const='lean', help='Lean binary, or lean on PATH')
    parser.add_argument('--mathlib', type=Path, help='prepared local Mathlib root for real-valued proofs')
    parser.add_argument('--record', action='store_true', help='save fingerprints after a full replay')
    args = parser.parse_args()
    if args.mathlib and not args.lean:
        parser.error('--mathlib requires --lean')
    if args.record and not args.mathlib:
        parser.error('--record requires both --lean and --mathlib')
    files = {p: theorem_names(p, p.read_text()) for p in sorted(PROOFS.rglob('*.lean'))}
    scopes = {key for file in (ROOT/'review/reading').glob('*.md')
              for key in re.findall(r'(?m)^\| ([\w-]+\.[\w-]+) \|', file.read_text())}
    require(files and scopes, 'no reviewed proof files or scope records')
    check_index(files, (PROOFS/'claims.md').read_text(), scopes)
    total = sum(map(len, files.values()))
    record = PROOFS/'replay.json'
    current = snapshot(files)
    if not args.lean:
        require(record.exists() and json.loads(record.read_text()) == current,
                'proofs or index changed since the last full replay. See review/proofs/README.md')
        print(f'Proof index and fingerprints only. {total} named theorems. No Lean invocation.')
        return
    executable = shutil.which(args.lean)
    require(executable, 'Lean executable unavailable')
    lean = Path(executable).absolute()
    release = run([str(lean), '--version'], os.environ, ROOT)
    require('version '+VERSION+',' in release, 'use Lean '+VERSION+', got '+release)
    if args.record:
        require(run(['git', 'rev-parse', 'HEAD'], os.environ, args.mathlib).strip() == MATHLIB,
                'use the pinned Mathlib checkout to record a run')
        require(not run(['git', 'status', '--porcelain', '--untracked-files=no'], os.environ,
                        args.mathlib).strip(), 'use a clean Mathlib checkout')
    checked = 0
    for path, names in files.items():
        if path.parent != PROOFS and not args.mathlib:
            print('SKIP (needs Mathlib):', path.name)
            continue
        replay(path, names, lean, args.mathlib)
        checked += len(names)
    if args.record:
        require(checked == total and snapshot(files) == current, 'incomplete run or concurrent edit')
        record.write_text(json.dumps(current, indent=2) + '\n')
    print(f'Lean {VERSION} checked {checked}/{total} named theorems and their axiom reports.')


if __name__ == '__main__':
    main()
