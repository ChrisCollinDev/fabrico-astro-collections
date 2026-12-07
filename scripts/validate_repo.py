#!/usr/bin/env python3
"""Check collection structure, skill metadata, local Markdown links, JSON and Python."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys
from repo_lib import ROOT, validate


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        manifest, files = validate(args.root)
    except (ValueError, OSError) as error:
        print(f"Repository validation failed:\n{error}", file=sys.stderr)
        return 1
    result = {"status": "passed", "collection": manifest["name"], "version": manifest["version"],
              "skills": len(manifest["skills"]), "files": len(files)}
    print(json.dumps(result, indent=2) if args.json else
          f"PASS: {result['skills']} skills, {result['files']} distribution files; local links, JSON, Python and lockfile checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
