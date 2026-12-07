#!/usr/bin/env python3
"""Copy the seven Astro skills into a local Codex/Claude project. Never overwrite."""
from __future__ import annotations
import argparse
from pathlib import Path
import re
import shutil
import sys

NAMES = (
    'astro-marketing-site', 'astro-site-strategy', 'astro-visual-design',
    'astro-editorial', 'astro-comparisons', 'astro-build', 'astro-site-qa',
)
ALLOWED = ('SKILL.md', 'agents', 'references', 'assets', 'scripts')


def frontmatter_name(path: Path) -> str | None:
    try:
        text = path.read_text(encoding='utf-8')
    except (OSError, UnicodeError): return None
    match = re.match(r'\A---\s*\n(.*?)\n---(?:\s*\n|$)',text,re.S)
    if not match: return None
    found = re.search(r'^name:\s*[\'\"]?([a-z0-9-]+)[\'\"]?\s*$', match.group(1), re.M)
    return found.group(1) if found else None


def discover(source: Path) -> dict[str, Path]:
    found = {}
    if not source.is_dir(): raise ValueError('Source directory is missing')
    for directory in sorted(source.iterdir()):
        if not directory.is_dir() or directory.is_symlink(): continue
        name = frontmatter_name(directory/'SKILL.md')
        if name not in NAMES: continue
        if name in found: raise ValueError('Duplicate source skill name: '+name)
        for item in directory.rglob('*'):
            if item.is_symlink(): raise ValueError('Refusing source symlink: '+str(item))
        found[name] = directory
    missing = [n for n in NAMES if n not in found]
    if missing: raise ValueError('Missing source skills: '+', '.join(missing))
    return found


def install(source: Path, project: Path, target: str, dry_run: bool):
    source, project = source.resolve(), project.resolve()
    if project == source or project.is_relative_to(source):
        raise ValueError('Choose a project outside the source skills directory')
    if not project.is_dir(): raise ValueError('Project must be an existing directory')
    found = discover(source)
    kinds = ('codex','claude') if target == 'both' else (target,)
    roots = [project/('.agents' if k=='codex' else '.claude')/'skills' for k in kinds]
    destinations = [(found[n], root/n) for root in roots for n in NAMES]
    for root in roots:
        for parent in (root.parent,root):
            if parent.is_symlink(): raise ValueError('Refusing destination symlink: '+str(parent))
            if parent.exists() and not parent.is_dir(): raise ValueError('Destination parent is not a directory: '+str(parent))
    for _,dst in destinations:
        if dst.exists() or dst.is_symlink(): raise ValueError('Destination already exists; no changes made: '+str(dst))
    if dry_run:
        for src,dst in destinations: print(f'{frontmatter_name(src/"SKILL.md")} -> {dst}')
        print(f'Dry run: {len(destinations)} skill directories; no files changed')
        return
    created=[]
    try:
        for src,dst in destinations:
            dst.parent.mkdir(parents=True,exist_ok=True)
            dst.mkdir()  # Fail if another process created it after the preflight.
            created.append(dst)
            for name in ALLOWED:
                item=src/name
                if not item.exists(): continue
                if item.is_dir():
                    shutil.copytree(item,dst/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc','.DS_Store','node_modules','.git','dist'))
                else: shutil.copy2(item,dst/name)
            if frontmatter_name(dst/'SKILL.md') != frontmatter_name(src/'SKILL.md'):
                raise ValueError('Copied frontmatter mismatch: '+str(dst))
    except Exception:
        for dst in reversed(created): shutil.rmtree(dst)
        raise
    print(f'Installed {len(NAMES)} skills for {", ".join(kinds)} in {project}')
    print('Existing project instructions and configuration were not modified.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path,default=Path(__file__).resolve().parents[2],help='Parent containing all seven skill directories; names may be reconciled')
    parser.add_argument('--project',type=Path,required=True)
    parser.add_argument('--target',choices=('codex','claude','both'),default='both')
    parser.add_argument('--dry-run',action='store_true')
    args=parser.parse_args()
    try: install(args.source,args.project,args.target,args.dry_run)
    except (OSError,ValueError) as exc:
        print('Installation stopped: '+str(exc),file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__': raise SystemExit(main())
