"""Shared, dependency-free repository and release checks (Python 3.10+)."""
from __future__ import annotations

import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
ROOT_FILES = {
    "README.md", "README.en.md", "SITE.template.md", "LICENSE", "NOTICE.md",
    "AGENTS.md", "CLAUDE.md", "CHANGELOG.md", "CONTRIBUTING.md", "SECURITY.md",
    "collection.json", "install.sh", ".gitignore", ".gitattributes", ".editorconfig",
}
ROOT_DIRS = {"skills", "scripts", "docs", "examples", "assets", "tests", ".github"}
EXCLUDED_PARTS = {".git", "__pycache__", "node_modules", ".astro", "dist", ".venv", ".pytest_cache"}
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def distribution_files(root: Path = ROOT) -> list[Path]:
    """Use an explicit release allowlist; never include local build or secret files."""
    root = root.resolve()
    result = []
    for top in sorted(ROOT_FILES | ROOT_DIRS):
        entry = root / top
        if entry.is_symlink():
            raise ValueError(f"Release source contains a symlink: {top}")
        if not entry.exists():
            continue
        candidates = [entry] if entry.is_file() else sorted(entry.rglob("*"))
        for path in candidates:
            relative = path.relative_to(root)
            if any(part in EXCLUDED_PARTS for part in relative.parts):
                continue
            if path.name in {".DS_Store", "Thumbs.db"} or path.name.startswith(".env") or path.suffix in {".pyc", ".pyo", ".log", ".zip"}:
                continue
            if path.is_symlink():
                raise ValueError(f"Release source contains a symlink: {relative}")
            if path.is_file():
                result.append(path)
            elif not path.is_dir():
                raise ValueError(f"Release source contains a special file: {relative}")
    return sorted(result, key=lambda path: path.relative_to(root).as_posix())


def load_collection(root: Path = ROOT) -> dict:
    payload = json.loads((root / "collection.json").read_text(encoding="utf-8"))
    if payload.get("schemaVersion") != 1 or not SLUG.fullmatch(payload.get("name", "")):
        raise ValueError("collection.json requires schemaVersion=1 and a lowercase collection name")
    if not re.fullmatch(r"\d+\.\d+\.\d+(?:-[a-zA-Z0-9.-]+)?", payload.get("version", "")):
        raise ValueError("collection.json version must use semantic versioning")
    skills = payload.get("skills")
    if not isinstance(skills, list) or not skills:
        raise ValueError("collection.json requires a nonempty skills array")
    names = set()
    for skill in skills:
        if not isinstance(skill, dict):
            raise ValueError("Skill entries must be objects")
        name = skill.get("name", "")
        if not SLUG.fullmatch(name) or not name.startswith("astro-") or name in names:
            raise ValueError(f"Invalid or duplicate skill name: {name!r}")
        names.add(name)
        if skill.get("path") != f"skills/{name}":
            raise ValueError(f"Skill {name} must be at skills/{name}")
        if not isinstance(skill.get("description"), str) or not skill["description"].strip():
            raise ValueError(f"Skill {name} requires a description")
    actual = {p.name for p in (root / "skills").iterdir() if p.is_dir()}
    if actual != names:
        raise ValueError(f"Manifest/source mismatch: declared={sorted(names)}, actual={sorted(actual)}")
    return payload


def frontmatter_name(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.S)
    if not match:
        raise ValueError(f"Missing YAML frontmatter: {path}")
    body = match.group(1)
    names = re.findall(r"^name:\s*([a-z0-9-]+)\s*$", body, re.M)
    if len(names) != 1 or not re.search(r"^description:\s*\S", body, re.M):
        raise ValueError(f"Missing/invalid skill name or description: {path}")
    if len(text.splitlines()) > 500:
        raise ValueError(f"SKILL.md is too long; move details to references: {path}")
    return names[0]


def markdown_link_errors(path: Path, root: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    # Examples inside code fences are not navigation links.
    text = re.sub(r"(?ms)^\s*(`{3,}|~{3,})[^\n]*\n.*?^\s*\1\s*$", "", text)
    errors = []
    for raw in re.findall(r"\[[^\]\n]*\]\(([^\)\n]+)\)", text):
        href = raw.strip().split(' "', 1)[0].strip("<>")
        parsed = urlsplit(href)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        target = (path.parent / unquote(parsed.path)).resolve()
        if not target.is_relative_to(root.resolve()) or not target.exists():
            errors.append(f"{path.relative_to(root)}: missing/out-of-repository link {href}")
    return errors


def validate(root: Path = ROOT) -> tuple[dict, list[Path]]:
    root = root.resolve()
    manifest = load_collection(root)
    errors = []
    required = {"README.md", "README.en.md", "LICENSE", "NOTICE.md", "SITE.template.md", "install.sh",
                "scripts/install.py", "scripts/validate_repo.py", "scripts/package_release.py",
                ".github/workflows/ci.yml", ".github/workflows/release.yml"}
    for relative in sorted(required):
        if not (root / relative).is_file():
            errors.append(f"Missing required repository file: {relative}")
    files = distribution_files(root)
    for skill in manifest["skills"]:
        path = root / skill["path"] / "SKILL.md"
        try:
            if frontmatter_name(path) != skill["name"]:
                errors.append(f"Skill name mismatch: {path.relative_to(root)}")
        except (ValueError, OSError) as error:
            errors.append(str(error))
    for path in files:
        try:
            if path.suffix == ".json":
                json.loads(path.read_text(encoding="utf-8"))
            elif path.suffix == ".md":
                errors.extend(markdown_link_errors(path, root))
            elif path.suffix == ".py":
                compile(path.read_text(encoding="utf-8"), str(path), "exec")
        except (ValueError, SyntaxError, OSError) as error:
            errors.append(f"{path.relative_to(root)}: {error}")
    package = root / "skills/astro-build/assets/starter/package.json"
    lock = package.with_name("package-lock.json")
    if not lock.is_file():
        errors.append("Astro starter must contain package-lock.json")
    elif package.is_file():
        dependencies = json.loads(package.read_text(encoding="utf-8"))
        locked = json.loads(lock.read_text(encoding="utf-8")).get("packages", {}).get("", {})
        for section in ("dependencies", "devDependencies"):
            if dependencies.get(section) != locked.get(section):
                errors.append(f"Starter package and lockfile disagree: {section}")
    if errors:
        raise ValueError("\n".join(errors))
    return manifest, files
