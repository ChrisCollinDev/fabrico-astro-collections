# Fabrico Astro Collections

![Fabrico Astro Collections](assets/banner.svg)

**Seven portable skills for building Astro product websites with Codex or Claude Code.**

Turn a short brief into an appropriate site structure, an original visual direction, evidence-backed content, working Astro code and a documented quality review. Includes a compact starter, content templates, a shared data contract, an HTML auditor and a managed installer.

[Polski](README.md) · [Documentation](docs/README.md) · [MIT license](LICENSE)

## Install

From your target project:

```bash
curl -fsSL https://raw.githubusercontent.com/ChrisCollinDev/fabrico-astro-collections/main/install.sh | bash -s -- --target both --project .
```

To use an extracted ZIP instead, run this inside the collection directory:

```bash
bash install.sh --target both --project /path/to/your-project
```

Python 3.10+ is required. The Bash wrapper supports macOS and Linux; remote downloads require `curl`. On Windows, use `python scripts/install.py --target both --project C:\projects\your-project`.

Targets are `codex`, `claude` and `both` (default). Project installs use `.agents/skills/` and `.claude/skills/`. Explicit `--global` installs into the corresponding directories under your user home. Default scope is the current project directory.

The installer supports `--dry-run`, `--status`, `--update` and `--uninstall`. It records ownership, rejects collisions with unmanaged skills and refuses to update or remove locally changed files. It does not copy project instructions or change agent permissions. [Installation details](docs/installation.md).

## Use

Codex:

```text
$astro-marketing-site
Build an Astro landing page for my sports club management app.
Read the actual features from this project's documentation.
Choose the structure and visual direction, implement the page,
then check the build, links, mobile layout and key interactions.
```

Claude Code: use `/astro-marketing-site` followed by the same task.

For a detailed brief, start with [SITE.template.md](SITE.template.md). Output follows your requested language; examples and most collection documentation are in Polish.

## Skills

| Skill | Responsibility |
| --- | --- |
| [astro-marketing-site](skills/astro-marketing-site/SKILL.md) | End-to-end workflow and scope selection. |
| [astro-site-strategy](skills/astro-site-strategy/SKILL.md) | Audience, positioning, conversion, evidence and information architecture. |
| [astro-visual-design](skills/astro-visual-design/SKILL.md) | Original visual system and distinct page compositions. |
| [astro-editorial](skills/astro-editorial/SKILL.md) | Articles, help, tutorials, TOC, FAQ, video and resources. |
| [astro-comparisons](skills/astro-comparisons/SKILL.md) | Source-backed comparisons, alternatives and pricing context. |
| [astro-build](skills/astro-build/SKILL.md) | Astro implementation, content collections and starter. |
| [astro-site-qa](skills/astro-site-qa/SKILL.md) | Static auditing plus browser and content review workflow. |

The collection supports landing pages, complete product sites and additions to existing sites. The orchestrator loads relevant companions. It respects plan-only requests and does not build an authenticated application backend.

## What is implemented

The starter includes layouts, navigation, FAQ, resource search, a click-to-load YouTube component, blog/help routes, publication filtering and SEO endpoints. The broader pattern library describes optional integrations, comparison pages, tools, templates and other modules to implement for each project. They are not all prebuilt components.

Patterns were studied on PostPlanify, Photo AI and wFirma. Their presence does not establish conversion or ranking improvements. Missing product facts remain unknown or draft; the skills prohibit fabricated testimonials, prices and competitor claims. [Research notes](docs/reference-analysis.md).

## Develop and release

```bash
python3 scripts/validate_repo.py
python3 -m unittest discover -s tests -v
python3 scripts/smoke_starter.py
python3 scripts/package_release.py --output dist
```

The starter smoke test needs Node 22.23.4+ and npm; the skill installer does not. See [testing](docs/testing.md), [extension](docs/extending.md) and [GitHub publishing](docs/publishing-to-github.md).

The distribution approach is inspired by [fabrico-collections](https://github.com/aiFabricoCom/fabrico-collections). Original collection content is under the [MIT license](LICENSE); starter dependencies retain their own licenses.
