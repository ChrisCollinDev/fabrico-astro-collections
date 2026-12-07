#!/usr/bin/env python3
"""Install, update or remove Fabrico Astro skills without overwriting local work."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import sys
import tempfile

COLLECTION = "fabrico-astro-collections"
MANIFEST = f".{COLLECTION}.json"
LOCK = f".{COLLECTION}.lock"
NAME_RE = re.compile(r"astro-[a-z0-9]+(?:-[a-z0-9]+)*\Z")
HASH_RE = re.compile(r"sha256:[0-9a-f]{64}\Z")


class InstallError(ValueError):
    pass


def exists(path: Path) -> bool:
    return os.path.lexists(path)


def directory(path: Path, *, required: bool = True) -> None:
    if path.is_symlink():
        raise InstallError(f"Refusing symlink: {path}")
    if exists(path) and not path.is_dir():
        raise InstallError(f"Expected a directory: {path}")
    if required and not path.is_dir():
        raise InstallError(f"Directory does not exist: {path}")


def relative_name(value: str) -> bool:
    return (isinstance(value, str) and bool(value) and "\\" not in value
            and not value.startswith("/") and all(p not in ("", ".", "..")
                                                    for p in value.split("/")))


def snapshot(root: Path) -> dict[str, str]:
    """Include directories so even empty local additions are protected."""
    directory(root)
    result: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        mode = path.lstat().st_mode
        key = path.relative_to(root).as_posix()
        if stat.S_ISLNK(mode):
            raise InstallError(f"Refusing symlink: {path}")
        if stat.S_ISDIR(mode):
            result[key] = "directory"
        elif stat.S_ISREG(mode):
            result[key] = "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()
        else:
            raise InstallError(f"Refusing non-regular file: {path}")
    return result


def read_json(path: Path) -> dict:
    if path.is_symlink() or not path.is_file():
        raise InstallError(f"Expected a regular JSON file: {path}")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (ValueError, UnicodeError) as exc:
        raise InstallError(f"Invalid JSON: {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise InstallError(f"Expected a JSON object: {path}")
    return value


@dataclass
class Package:
    root: Path
    version: str
    repository: str
    skills: dict[str, dict[str, str]]


def load_package(source: Path) -> Package:
    source = source.expanduser().resolve()
    directory(source)
    data = read_json(source / "collection.json")
    if data.get("schemaVersion") != 1 or data.get("name") != COLLECTION:
        raise InstallError("Unsupported collection.json schema or collection name")
    version = data.get("version")
    if not isinstance(version, str) or not version.strip():
        raise InstallError("collection.json needs a non-empty version")
    rows = data.get("skills")
    if not isinstance(rows, list) or not rows:
        raise InstallError("collection.json needs a non-empty skills list")
    directory(source / "skills")
    skills = {}
    for row in rows:
        if not isinstance(row, dict):
            raise InstallError("Invalid skill entry in collection.json")
        name = row.get("name")
        if not isinstance(name, str) or not NAME_RE.fullmatch(name):
            raise InstallError(f"Invalid skill name: {name!r}")
        if name in skills or row.get("path") != "skills/" + name:
            raise InstallError(f"Duplicate skill or unexpected skill path: {name}")
        folder = source / "skills" / name
        inventory = snapshot(folder)
        if "SKILL.md" not in inventory:
            raise InstallError(f"Missing SKILL.md: {name}")
        text = (folder / "SKILL.md").read_text(encoding="utf-8")
        frontmatter = re.match(r"\A---\s*\n(.*?)\n---(?:\s*\n|$)", text, re.S)
        if not frontmatter or not re.search(
                r"^name:\s*['\"]?" + re.escape(name) + r"['\"]?\s*$",
                frontmatter.group(1), re.M):
            raise InstallError(f"SKILL.md name does not match collection.json: {name}")
        skills[name] = inventory
    return Package(source, version, str(data.get("repository", "")), skills)


def load_ledger(path: Path, target: str) -> dict | None:
    if not exists(path):
        return None
    data = read_json(path)
    if (data.get("schemaVersion") != 1 or data.get("collection") != COLLECTION
            or data.get("target") != target or not isinstance(data.get("skills"), dict)
            or not isinstance(data.get("version"), str)):
        raise InstallError(f"Unrecognized ownership manifest: {path}")
    for name, files in data["skills"].items():
        if not isinstance(name, str) or not NAME_RE.fullmatch(name) or not isinstance(files, dict):
            raise InstallError(f"Invalid ownership entry: {path}")
        for key, value in files.items():
            if (not relative_name(key) or not isinstance(value, str)
                    or (value != "directory" and not HASH_RE.fullmatch(value))):
                raise InstallError(f"Invalid file record in ownership manifest: {path}")
    return data


def changed_names(expected: dict, actual: dict) -> str:
    changed = sorted(k for k in set(expected) | set(actual)
                     if expected.get(k) != actual.get(k))
    display = ", ".join(changed[:4])
    if len(changed) > 4:
        display += f", and {len(changed) - 4} more"
    return display


@dataclass
class Plan:
    target: str
    base: Path
    ledger: dict | None
    old_bytes: bytes | None
    action: str

    @property
    def skills_root(self) -> Path:
        return self.base / "skills"

    @property
    def manifest(self) -> Path:
        return self.base / MANIFEST


def verify_owned(plan: Plan) -> None:
    directory(plan.base, required=False)
    directory(plan.skills_root, required=False)
    actual_bytes = plan.manifest.read_bytes() if exists(plan.manifest) else None
    if plan.manifest.is_symlink() or actual_bytes != plan.old_bytes:
        raise InstallError(f"Ownership manifest changed during the operation: {plan.manifest}")
    if not plan.ledger:
        return
    for name, original in plan.ledger["skills"].items():
        folder = plan.skills_root / name
        if not folder.is_dir() or folder.is_symlink():
            raise InstallError(f"Managed skill is missing or replaced: {folder}; restore it before updating/removing")
        actual = snapshot(folder)
        if original != actual:
            raise InstallError(f"Local changes in {folder}: {changed_names(original, actual)}. "
                               "Save your changes elsewhere and restore the installed files first; nothing was overwritten.")


def make_plan(package: Package, location: Path, target: str, action: str) -> Plan:
    base = location / (".agents" if target == "codex" else ".claude")
    directory(base, required=False)
    directory(base / "skills", required=False)
    ledger = load_ledger(base / MANIFEST, target)
    old_bytes = (base / MANIFEST).read_bytes() if ledger is not None else None
    plan = Plan(target, base, ledger, old_bytes, action)
    verify_owned(plan)
    if action == "uninstall":
        plan.action = "uninstall" if ledger is not None else "absent"
        return plan
    for name in package.skills:
        folder = plan.skills_root / name
        if exists(folder) and (ledger is None or name not in ledger["skills"]):
            raise InstallError(f"Unmanaged destination already exists: {folder}; no files changed")
    if action == "update" and ledger is None:
        raise InstallError(f"No managed {target} installation exists at {base}; run install first")
    if ledger is not None:
        same = ledger["skills"] == package.skills and ledger["version"] == package.version
        if same:
            plan.action = "unchanged"
        elif action == "install":
            raise InstallError(f"{target} is already installed with different contents/version; use --update")
    return plan


def describe(plans: list[Plan], package: Package, dry_run: bool) -> None:
    for p in plans:
        n = len(p.ledger["skills"]) if p.action == "uninstall" and p.ledger else len(package.skills)
        print(f"{p.target}: {p.action}; {n} skills; {p.skills_root}")
    if dry_run:
        print("Dry run: no files or directories changed.")


def create_directory(path: Path, created: list[Path]) -> None:
    if not exists(path):
        path.mkdir()
        created.append(path)
    directory(path)


def transact(plans: list[Plan], package: Package) -> None:
    active = [p for p in plans if p.action not in ("unchanged", "absent")]
    if not active:
        return
    created: list[Path] = []
    locks: list[Path] = []
    stages: list[Path] = []
    moves: list[tuple[Path, Path]] = []
    preserve = False
    try:
        # Acquire every target lock before staging or moving any skill.
        for p in active:
            create_directory(p.base, created)
            lock = p.base / LOCK
            try:
                lock.mkdir()
            except FileExistsError as exc:
                raise InstallError(f"Installer lock exists: {lock}. Another installer may be running; "
                                   "remove a stale lock only after confirming it has stopped.") from exc
            locks.append(lock)
            (lock / "owner.json").write_text(json.dumps({"pid": os.getpid()}), encoding="utf-8")
        prepared = []
        for p in active:
            verify_owned(p)
            create_directory(p.skills_root, created)
            stage = Path(tempfile.mkdtemp(prefix=f".{COLLECTION}.stage-", dir=p.base))
            stages.append(stage)
            (stage / "backup").mkdir()
            (stage / "incoming").mkdir()
            if p.action != "uninstall":
                for name, expected in package.skills.items():
                    dst = stage / "incoming" / name
                    shutil.copytree(package.root / "skills" / name, dst, symlinks=True)
                    if snapshot(dst) != expected:
                        raise InstallError(f"Source changed while copying: {name}")
                ledger = {"schemaVersion": 1, "collection": COLLECTION, "version": package.version,
                          "repository": package.repository, "target": p.target,
                          "installedAt": datetime.now(timezone.utc).isoformat(), "skills": package.skills}
                (stage / "manifest.json").write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n",
                                                      encoding="utf-8")
            prepared.append((p, stage))
        # Recheck all targets after staging, before the first mutation.
        for p, _ in prepared:
            verify_owned(p)
            if p.action != "uninstall":
                for name in package.skills:
                    if exists(p.skills_root / name) and (p.ledger is None or name not in p.ledger["skills"]):
                        raise InstallError(f"Destination appeared during install: {p.skills_root / name}")

        def move(src: Path, dst: Path) -> None:
            if exists(dst):
                raise InstallError(f"Refusing to replace unexpected path: {dst}")
            os.replace(src, dst)
            moves.append((src, dst))

        for p, stage in prepared:
            for name in p.ledger["skills"] if p.ledger else ():
                move(p.skills_root / name, stage / "backup" / name)
            if p.action != "uninstall":
                for name in package.skills:
                    move(stage / "incoming" / name, p.skills_root / name)
            if p.ledger is not None:
                move(p.manifest, stage / "old-manifest.json")
            if p.action != "uninstall":
                move(stage / "manifest.json", p.manifest)
    except BaseException:
        for old, new in reversed(moves):
            try:
                if exists(old):
                    raise InstallError(f"Rollback destination unexpectedly exists: {old}")
                os.replace(new, old)
            except (OSError, InstallError) as exc:
                preserve = True
                print(f"ROLLBACK NEEDS MANUAL RECOVERY: {exc}", file=sys.stderr)
        if preserve:
            print("Backup directories preserved: " + ", ".join(map(str, stages)), file=sys.stderr)
        raise
    finally:
        if not preserve:
            for stage in stages:
                shutil.rmtree(stage)
            for lock in reversed(locks):
                shutil.rmtree(lock)
            for folder in reversed(created):
                try:
                    folder.rmdir()  # Only empty directories created by this run.
                except OSError:
                    pass


def status(package: Package, location: Path, targets: tuple[str, ...]) -> int:
    failures = 0
    for target in targets:
        base = location / (".agents" if target == "codex" else ".claude")
        try:
            directory(base, required=False)
            directory(base / "skills", required=False)
            ledger = load_ledger(base / MANIFEST, target)
            if ledger is None:
                collisions = [n for n in package.skills if exists(base / "skills" / n)]
                state = "unmanaged collisions: " + ", ".join(collisions) if collisions else "not installed"
                failures += bool(collisions)
                print(f"{target}: {state}; {base / 'skills'}")
                continue
            plan = Plan(target, base, ledger, (base / MANIFEST).read_bytes(), "status")
            verify_owned(plan)
            same = ledger["skills"] == package.skills and ledger["version"] == package.version
            state = "up to date" if same else "update available from this source"
            print(f"{target}: {state}; installed {ledger['version']}; source {package.version}; {base / 'skills'}")
        except (InstallError, OSError) as exc:
            failures += 1
            print(f"{target}: {exc}", file=sys.stderr)
    return 2 if failures else 0


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, default=Path(__file__).resolve().parents[1],
                   help="Local collection root (default: parent of scripts/)")
    p.add_argument("--target", choices=("codex", "claude", "both"), default="both")
    scope = p.add_mutually_exclusive_group()
    scope.add_argument("--project", type=Path, help="Existing project directory (default: current directory)")
    scope.add_argument("--global", dest="global_install", action="store_true", help="Install for the current user")
    action = p.add_mutually_exclusive_group()
    action.add_argument("--update", action="store_true", help="Update an existing, unmodified managed installation")
    action.add_argument("--uninstall", action="store_true", help="Remove only unmodified managed skills")
    action.add_argument("--status", action="store_true", help="Inspect installation state without writing")
    p.add_argument("--dry-run", action="store_true", help="Validate and print the plan without writing")
    return p


def main(argv: list[str] | None = None) -> int:
    if sys.version_info < (3, 10):
        print("Python 3.10 or newer is required.", file=sys.stderr)
        return 2
    args = parser().parse_args(argv)
    try:
        package = load_package(args.source)
        location = (Path.home() if args.global_install else (args.project or Path.cwd())).expanduser().resolve()
        directory(location)
        if location == package.root / "skills" or (package.root / "skills") in location.parents:
            raise InstallError("Choose a target outside the source skills directory")
        targets = ("codex", "claude") if args.target == "both" else (args.target,)
        if args.status:
            return status(package, location, targets)
        action = "uninstall" if args.uninstall else "update" if args.update else "install"
        plans = [make_plan(package, location, t, action) for t in targets]
        describe(plans, package, args.dry_run)
        if not args.dry_run:
            transact(plans, package)
            print("Done. Existing project instructions and unrelated skills were not modified.")
        return 0
    except (InstallError, OSError, UnicodeError) as exc:
        print(f"Installation stopped: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
