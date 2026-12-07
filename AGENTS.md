# Working on Fabrico Astro Collections

This repository distributes seven portable skills. The canonical source is `skills/`; never maintain duplicate copies in `.agents/skills` or `.claude/skills` here. This file governs maintenance of the collection, not all projects that install it. The installer must not copy this file into user projects.

## Before editing

- Read `collection.json`, the relevant `SKILL.md`, and the linked references.
- Preserve the names of existing skills and the version-1 `site-plan` contract unless deliberately shipping a documented breaking change.
- Keep skills portable between Codex and Claude Code. Do not require hidden services, fixed agent models, private paths or an MCP integration.
- Keep product claims and example data explicit. Do not add invented customers, prices, reviews or performance evidence.

## Ownership and validation

- Store human documentation in `docs/`; keep agent procedures in the relevant skill.
- Test installer changes in temporary project directories. Use an isolated subprocess home for global-install tests, never the developer's actual global skill directories.
- Preserve the manifest-based ownership model. No force overwrite, prefix-based uninstall, path traversal or writes outside the selected target.
- Run `python3 scripts/validate_repo.py`, `python3 -m unittest discover -s tests -v`, and `bash -n install.sh`.
- When starter/content contracts change, run `python3 scripts/smoke_starter.py`. Run browser checks for actual UI changes when the environment supports them, and state what was not tested.
- Run `python3 scripts/package_release.py --output release` for release packaging. Never include `.git`, credentials, dependencies, generated sites or personal installation manifests.

## Scope

Implement requested work through completion. Ask only about missing context that changes the result or permissions required for a concrete external action. Creating a ZIP does not authorize publishing a GitHub repository or release. Preserve unrelated user work.
