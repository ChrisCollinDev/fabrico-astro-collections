---
name: astro-site-qa
description: 'Audit and repair an Astro marketing website before delivery: generated routes, metadata, internal links and anchors, draft leakage, factual consistency, responsive visual quality, keyboard access, forms, search, video, pricing and comparisons. Use after building or changing a landing page, blog, knowledge base or product site, or when asked to review site quality. Produce a truthful QA report and distinguish static checks from browser and field evidence.'
---

# Astro Site QA

Verify the actual artifact, fix material defects and report what was tested. A successful build is necessary but does not establish visual quality, working conversions, complete accessibility or search ranking.

## 1. Establish the scope

Read repository commands, `site-plan/brief.json`, `sitemap.json`, `claims.json` and the chosen design. Use the existing test/build setup. Determine whether the output is an honest prototype, staging site or production candidate. Preserve intended noindex behavior in previews; verify production indexing deliberately.

For an existing site, concentrate on changed templates and affected routes plus one global navigation check. Broaden checks only for a concrete remaining risk.

## 2. Run structural checks

Run installed type checks and production build. Then invoke the bundled Python 3 checker against the generated HTML directory:

```bash
python3 <this-skill>/scripts/audit_site.py <html-output-dir> --site https://actual-site.example --plan site-plan/sitemap.json
```

For known routes handled by a separate backend, pass a narrowly scoped `--allow-route /app` or `--allow-route "/app/*"` after verifying that integration; those links are reported as not tested, not as passing. Do not exclude ordinary missing static pages. Use `--preview` only for a deliberately non-production preview. Use `--json` for machine-readable output. Resolve the actual output directory from Astro's configuration/adapter; SSR builds may not contain the rendered public HTML. For SSR routes, test their rendered responses through the available authorized browser/HTTP tooling and explicitly mark the static scan's coverage.

The script checks internal destinations/anchors/assets, duplicate IDs, title/description/canonical basics, image alt presence, invalid JSON-LD and draft/planned route leakage against the plan. It never crawls external sites, verifies factual truth, measures contrast or certifies accessibility. Read [references/verification.md](references/verification.md) for the rest of the gate.

Treat missing local destinations, missing canonical on indexable pages, accidental draft publication, false form success and unsupported proof as release blockers. Investigate warnings rather than suppressing them to obtain a clean report.

## 3. Inspect actual behavior and appearance

Use available browser tooling to inspect homepage and one representative page from every implemented layout. Test narrow (360/390px), intermediate (768px) and wide (1280/1440px) views when the tooling supports viewport changes. If a width cannot be tested, report that limitation.

Check navigation open/close/Escape/focus, real CTA targets, search with hit/no-hit inputs, TOC anchors under sticky headers, FAQ, comparison overflow/status labels, video activation/fallback, forms and billing controls. Do not transmit real submissions, messages or payments just to test a page without authorization. Use local/test endpoints or read-only verification instead.

Inspect screenshots for overflow, unreadable typography, weak contrast, awkward empty areas, stretched images, broken layout, inconsistent spacing and overlapping layers. Inspect the whole page, not only its hero. Test keyboard navigation, focus visibility and reduced-motion behavior. Automated checks supplement this work; they do not replace it.

## 4. Audit content and discoverability

Compare every meaningful public claim to source evidence. Keep unsupported claims draft or remove them. Confirm that pricing, FAQ, limits and comparison rows agree. Verify actual author/date/video/source data; do not allow invented reviews, numbers or credentials.

Check unique titles/descriptions, canonical URLs, intended robots behavior, crawlable links, sitemap and optional RSS/search index. Ensure draft content is absent from every public output. Do not blindly add schema types. Match structured data to visible content and currently supported requirements.

As checked 2026-11-11, Google stopped showing FAQ rich results starting 2026-05-07. Use FAQ for users; do not promise FAQ rich-result eligibility. Re-check current official documentation when this skill is used later. Treat llms.txt as optional machine-readable documentation, not a Google ranking lever.

## 5. Record evidence and finish

Write `site-plan/qa.md` using [assets/qa-report.md](assets/qa-report.md). Include commands, versions, page coverage, viewport coverage, findings/fixes, remaining blockers and checks not run. Report performance values only when measured; distinguish lab observations from real-user metrics.

Use hard gates plus the qualitative rubric in the reference. Do not produce an invented percentage or award "production ready" when known blockers remain. Finish once the requested scope is sufficiently verified and material defects are resolved.
