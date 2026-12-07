#!/usr/bin/env python3
"""Build a deterministic GitHub-ready ZIP and SHA-256 checksum. Does not publish."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import stat
import sys
import zipfile
from repo_lib import ROOT, validate


def build(root: Path, output: Path) -> tuple[Path, str, int]:
    root = root.resolve()
    manifest, files = validate(root)
    output = output.resolve()
    if output == root or output.is_relative_to(root / "skills"):
        raise ValueError("Use a release directory, not the repository root or a skill directory")
    output.mkdir(parents=True, exist_ok=True)
    filename = f"{manifest['name']}-v{manifest['version']}.zip"
    destination = output / filename
    if destination.is_symlink():
        raise ValueError("Refusing a symlink release destination")
    temporary = destination.with_suffix(".zip.tmp")
    if temporary.exists() or temporary.is_symlink():
        raise ValueError(f"Temporary release file already exists: {temporary}")
    try:
        with zipfile.ZipFile(temporary, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            for source in files:
                relative = source.relative_to(root).as_posix()
                info = zipfile.ZipInfo(f"{manifest['name']}/{relative}", date_time=(2026, 1, 1, 0, 0, 0))
                info.create_system = 3
                mode = 0o755 if source.suffix in {".py", ".sh"} else 0o644
                info.external_attr = (stat.S_IFREG | mode) << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                archive.writestr(info, source.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
        with zipfile.ZipFile(temporary) as archive:
            if archive.testzip() is not None:
                raise ValueError("Release ZIP failed its integrity check")
        temporary.replace(destination)
    finally:
        temporary.unlink(missing_ok=True)
    digest = hashlib.sha256(destination.read_bytes()).hexdigest()
    checksum = destination.with_suffix(".zip.sha256")
    if checksum.is_symlink():
        raise ValueError("Refusing a symlink checksum destination")
    checksum.write_text(f"{digest}  {filename}\n", encoding="utf-8")
    return destination, digest, len(files)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path, default=ROOT / "release")
    args = parser.parse_args()
    try:
        path, digest, count = build(args.root, args.output)
    except (ValueError, OSError, zipfile.BadZipFile) as error:
        print(f"Packaging failed: {error}", file=sys.stderr)
        return 1
    print(json.dumps({"zip": str(path), "sha256": digest, "files": count, "bytes": path.stat().st_size}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
