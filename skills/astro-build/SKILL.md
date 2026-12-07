---
name: astro-build
description: Build or extend real Astro marketing sites for software products from a short product brief. Use for Astro landing pages, feature pages, blog and knowledge-base layouts, reusable components, content collections, accessible interactions, SEO plumbing and production builds. Works alone or as the implementation stage of astro-marketing-site; does not replace an existing framework or build the SaaS backend.
---

# Astro build

Build a working, original site in Astro. Adapt the supplied starter to the product, audience, supplied assets and design direction. The starter demonstrates implementation patterns; shipping it with a changed brand name is not a finished design.

## Workflow

1. Read repository instructions, package manager, lockfile, routes, existing components and deployment target. Preserve working architecture. The requested Astro stack takes priority over a generic Laravel default. Use Laravel only behind an explicitly requested integration.
2. Read `site-plan/brief.json`, `sitemap.json`, `claims.json`, `design.json` and `content-plan.json` when present. Their authoritative shared contract lives in `astro-site-strategy/references/artifact-contract.md`. Standalone: write the minimum missing plan before implementation, identifying assumptions. Ask only when a missing audience, offer or integration materially changes the result; continue with reversible work otherwise.
3. Read [implementation.md](references/implementation.md). Read [starter.md](references/starter.md) before scaffolding. Never install dependencies into the skill itself.
4. Existing project: extend its components and lockfile. New project: run `python3 <this-skill>/scripts/scaffold.py --target <new-directory> --brief <brief.json> --site <canonical-origin>`. Omit `--site` only for a non-indexable prototype. The script refuses an existing target and does not install, publish or send anything.
5. Implement planned routes and original design. Keep content in collections/data and composition in layouts/components. Remove unused starter material. A request for one landing page does not authorize publishing a library of invented articles, customer stories or competitor claims.
6. Make all visible interactions real. CTA links need valid destinations; menus, search and FAQ work by keyboard; video loads on activation. Integrate a real endpoint for a requested form, or omit the form until one is available. Never simulate submission success.
7. Run repository checks; for this starter use `npm ci`, `npm run check`, `npm run build`. Inspect rendered mobile and desktop pages and exercise important flows. Follow `astro-site-qa` when available. Record observed outcomes and limitations in `site-plan/qa.md`; never claim an unmeasured Lighthouse score.
8. Deliver a local, reviewable result with build commands, changes and unresolved product facts. Deploy only when authorized. Indexability is a release decision, not a side effect of compilation.

## Data and publication rules

- Centralize product names, feature status, prices, trial terms, CTAs and source IDs. Only confirmed capabilities are current product facts. Planned features need labels. No fabricated reviews, customer logos/counts, awards, savings, deadlines or certifications.
- Separate `blog` and `help` collections. The common contract has `kind`, optional `slug`, `locale`, `title`, `description`, `draft`, dates, author/category IDs, tags, sources, claims, related IDs, feature IDs, optional video and guide version evidence. Collection IDs come from the loader.
- `draft` defaults to true. Use one public-content predicate for routes, listings, search, related cards, sitemap and any later RSS. Future-dated content stays out. Public product guides require version evidence.
- Generate TOC from `render(entry).headings`; do not duplicate slug logic. Include breadcrumbs, optional verified author, real dates, approximate reading time and relevant related material. Unknown authors are omitted.
- Preserve brief facts as claims with provenance. Use `astro-comparisons` for competitive pages and `astro-editorial` for longer content.

## Engineering defaults

- Static HTML first, TypeScript, tokenized CSS. Hydrate only interactions that need it; no application framework shell for a marketing page.
- Semantic landmarks, native links/buttons/details, visible focus, skip link, reduced motion, practical target sizes, contrast and no horizontal overflow.
- Responsive images with dimensions; use `astro:assets` for product media. No eager loading of large offscreen media. Use YouTube facade only with a verified ID/title, no invented video or preloaded tracking iframe.
- Canonical, description, OG, language, sitemap and robots derive from one canonical origin/publication state. JSON-LD reflects visible facts. No fake ratings or promise of rich results.
- Dependencies are pinned and tested. The bundled lockfile is a baseline, not a claim of newest versions forever. For new work inspect official release/migration notes, deliberately upgrade and rebuild. Preserve existing projects' versions unless upgrading is needed.

## Companion discovery

Related skills: `astro-marketing-site`, `astro-site-strategy`, `astro-visual-design`, `astro-editorial`, `astro-comparisons`, `astro-site-qa`. Locate by frontmatter `name`, because directories may be renamed to `skill-<id>`. In Codex/Claude Code read the installed skill directly if invocation tooling is unavailable. Do not assume fixed sibling paths. If a companion is missing, perform the equivalent local workflow step and state the narrower scope.

## References and assets

- [implementation.md](references/implementation.md): implementation decisions, extension points and current-documentation policy.
- [starter.md](references/starter.md): scaffold inputs, files and prototype/public state.
- `assets/starter/`: compact project with working navigation, FAQ, search, collections, article layout, video facade and SEO endpoints; sample articles are drafts.
- `scripts/scaffold.py`: validated non-overwriting scaffolding; no shell interpolation or automatic network operations.
