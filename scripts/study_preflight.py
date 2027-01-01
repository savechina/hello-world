"""Compare T311 or T314 materials with a privately retained pretest snapshot."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DOC = 'docs/specs/001-general-knowledge'
DOMAIN = 'src/zh/philosophy/03-evidence-and-science.md'
WORLD = 'src/zh/world_logic.md'


def snapshot(study, root=ROOT):
    files = ['scripts/kernel_study.py']
    if study == 'T311':
        files += [f'{DOC}/t311/{name}.md' for name in
                  ('README', 'review', 'A', 'A2', 'B', 'B2', 'C', 'C2')]
        guide = (root / files[1]).read_text(encoding='utf-8')
        for path, headings in (
            (DOMAIN, ('## 核心概念',)),
            (WORLD, ('### 最小内核：五个不变量与一个成长循环', '### 一页纸内核检查表')),
        ):
            if f'](../../../../{path})' not in guide:
                raise ValueError(f'wrong study link: {path}')
            text = (root / path).read_text(encoding='utf-8')
            for heading in headings:
                depth = len(heading.split()[0])
                matches = re.findall(r'^' + re.escape(heading) + r'\n(.*?)(?=^#{1,'
                                     + str(depth) + r'} |\Z)', text, re.M | re.S)
                if len(matches) != 1 or not matches[0].strip():
                    raise ValueError(f'missing, empty or ambiguous section: {heading}')
            files.append(path)
    elif study == 'T314':
        files += ['scripts/calculus_study.py']
        files += [f'{DOC}/pilot/reconstruction/{name}.md' for name in ('README', 'X', 'Y')]
        files += [f'src/zh/math/{name}.md' for name in
                  ('11-functions-modeling', '12-calculus-rates', '13-calculus-accumulation')]
    else:
        raise ValueError('unknown study')
    hashes = {}
    for name in files:
        data = (root / name).read_bytes()
        if not data.strip():
            raise ValueError(f'empty material: {name}')
        hashes[name] = sha256(data).hexdigest()
    return {'study': study, 'files': hashes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('study', choices=['T311', 'T314'])
    parser.add_argument('--check', type=Path)
    args = parser.parse_args()
    try:
        current = snapshot(args.study)
        if args.check is None:
            print(json.dumps(current, indent=2))
        elif json.loads(args.check.read_text(encoding='utf-8')) != current:
            parser.error('study or materials differ from saved snapshot')
        else:
            print(f'{args.study}: materials match only. No reader outcome verified.')
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
