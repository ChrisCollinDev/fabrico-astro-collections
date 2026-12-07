---
name: astro-marketing-site
description: Build or improve polished Astro marketing websites for apps and SaaS products from a short brief. Use for landing pages, product sites, feature pages, pricing, comparison hubs, blogs, knowledge bases, tutorials, and connected acquisition content. Orchestrate strategy, original visual design, evidence-backed content, implementation, and browser QA using the companion Astro skills; support Polish requests such as "stwórz landing page aplikacji klubu sportowego". Do not use for building the authenticated application backend itself.
---

# Astro Marketing Site

Turn a short product request into a working, coherent website. Finish implementation and verification, rather than stopping at a plan. Use Astro for the public site; integrate an existing app/API when supplied. Keep an existing project's stack and conventions unless a migration is requested.

## Start from the actual task

1. Read repository instructions, package manifest, lockfile, existing pages, brand assets and product documentation. Inspect the current site before redesigning it. Never overwrite unrelated work.
2. Extract audience, problem, available features, product stage, language, primary conversion action and intended scope. Default the content language to the user's language (Polish for Polish prompts).
3. Ask up to three short questions only when the answer changes positioning, actual functionality or the destination of a live conversion. An ambiguous "app for a sports club" can mean B2B management software or a club's member portal; resolve that difference. Continue reversible scaffolding and clearly record provisional assumptions while waiting.
4. For a concept without facts, build an honestly labelled prototype. Omit invented customers, results, prices, endorsements, certifications, video IDs and unavailable product actions. Missing evidence must change what is published.
5. State the scope in one sentence. Treat "landing page" as `landing`, "complete product site" as `product-site`, and an addition to an existing site as `expansion`. Do not expand a simple landing into dozens of published pages. Make the architecture extensible.

## Run the pipeline

Find companion skills by their `name` frontmatter, not by assuming a directory name. Installed folders can be renamed. Read only the relevant skill and its relevant references. Invoke available skills explicitly or read their SKILL.md and follow it. Do not require a specific agent vendor or MCP service.

| Phase | Skill | Concrete output |
| --- | --- | --- |
| Position and structure | `astro-site-strategy` | `site-plan/brief.json`, `sitemap.json`, `claims.json`, `content-plan.json` |
| Visual direction | `astro-visual-design` | `site-plan/design.json`, tokens, section compositions, asset plan |
| Editorial system | `astro-editorial` | Blog/help/tutorial layouts, content models, real draft or verified content |
| Purchase research | `astro-comparisons` | Comparison evidence, criteria, hub/detail templates, truthful pricing context |
| Working code | `astro-build` | Astro source, functional interactions, build, lockfile |
| Verification | `astro-site-qa` | Automated findings, browser checks, fixes and `site-plan/qa.md` |

For a requested implementation, run strategy, design, build and QA. Respect an explicit plan-only or review-only request and stop at that requested output; do not run a scaffold or build solely because this pipeline lists it. Run editorial when the requested scope includes knowledge content; run comparisons when they are requested or supported by real competitor evidence. Use the capability map in [references/pattern-library.md](references/pattern-library.md) to select additional modules, not to force every module onto every site.

If a companion is unavailable, use [references/fallback-workflow.md](references/fallback-workflow.md), complete what you can, and identify the missing capability. Never silently claim that unavailable tools or checks ran.

## Preserve one source of truth

Use the version-1 contract in `astro-site-strategy`. Keep public facts in `claims.json` with sources and dates; reuse them for the hero, feature pages, FAQ, pricing and comparison tables. Distinguish verified facts, assumptions, unknowns and contradictions. Resolve contradictions before publication.

Use `site-plan/` as concise implementation records, not a substitute for source code. Never put these internal records in public navigation. Keep draft content out of production routes, listing pages, sitemap, RSS, search indexes and related links. Add publication gates before creating a visible navigation item.

Make every planned route answer an actual question and connect it to an appropriate next step. Prefer contextual links: feature → guide → relevant tutorial; article → feature → demo; comparison → limitation/migration → pricing.

## Define the experience before coding every page

Choose one coherent visual direction suitable for the product. Prepare the homepage hero, one content page and one dense page (pricing or comparison) as representative compositions. Then reuse their system across the site. Give each page type its own layout; do not reuse the same card grid for everything.

Prioritize a comprehensible promise, useful product illustration, strong type hierarchy, readable content and clear CTA. Build product UI visuals from real screenshots or an explicitly labelled illustrative mockup. Generate illustrations only when they add meaning; do not generate fake screenshots, reviews or credentials.

Preserve the user's requested brand. Derive ideas from the references without copying their logos, text, screenshots, photographs or exact branded composition.

## Implement behavior, then inspect it

Use the `astro-build` starter only for an empty project. Adapt it to the brief and design; its default style is a seed, not a finished solution. For an existing site, add the selected patterns incrementally.

Make mobile navigation, search, TOC anchors, comparison scrolling, billing choices, FAQ and video controls functional. Connect forms only to an authorized real endpoint. If none exists, supply an honest demo state or a real contact action; do not simulate a successful submission.

Run the project's type/build checks, audit generated HTML and inspect representative pages at mobile and desktop widths. Verify conversion actions without sending messages, placing orders or publishing unless the user authorized that action. Fix material defects before delivery.

## Deliver

Report the implemented scope, primary design decision, actual checks run, remaining content/evidence gaps and how to run the site. Separate passing checks from untested ones. Do not claim conversion uplift, accessibility certification, SEO rankings or production readiness from a build alone. Deploy only within the user's requested scope.

For this pack's portability, use [references/portability.md](references/portability.md). `scripts/install_pack.py` copies the installed pack to project-local Codex or Claude Code skill directories, refuses collisions and supports a dry run. Run it only when export/installation is requested. Do not change permissions, shell profiles or global configuration.

## Read as needed

- [references/pattern-library.md](references/pattern-library.md): observed patterns, page types and inclusion gates.
- [references/fallback-workflow.md](references/fallback-workflow.md): compact end-to-end workflow without companion skills.
- [references/portability.md](references/portability.md): installation/export and example invocations.
- [assets/sports-club-prompt.txt](assets/sports-club-prompt.txt): explicit example brief for a sports SaaS prototype.
