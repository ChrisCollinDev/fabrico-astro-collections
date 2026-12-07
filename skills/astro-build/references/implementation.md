# Implementation reference

## Sources

Checked 2026-11-11 against official documentation; recheck when upgrading.

- [Content collections](https://docs.astro.build/en/guides/content-collections/): `src/content.config.ts`, glob loader, `z` from `astro/zod`, entry queries and rendering with headings. This starter uses Markdown, not the legacy collection API.
- [Markdown](https://docs.astro.build/en/guides/markdown-content/): render via collections. Add official MDX only for authored components inside content; do not turn untrusted Markdown into executable MDX.
- [Sitemap](https://docs.astro.build/en/guides/integrations-guide/sitemap/): configure a site origin and filter URLs. Draft routes are never generated and therefore cannot enter the sitemap through generated routes.
- [Images](https://docs.astro.build/en/guides/images/): process actual product media, with dimensions and responsive output.
- [Upgrade](https://docs.astro.build/en/upgrade-astro/): check installed major and migration guide before changing APIs.

These are implementation references, not copied visual designs. The architecture below is an original choice for this starter.

## Structure

`src/data/site.json` holds product/brand inputs. `src/lib/site.ts` provides typed data and translated UI. `src/styles/global.css` contains tokens. `BaseLayout` owns head/header/footer; `ArticleLayout` adds reading affordances. Pages query collections and assemble components. Do not duplicate pricing or testimonial facts in pages.

For an existing repository bring in only missing patterns, avoiding parallel components and routes. Match its language and design conventions.

## Deliberate extensions

| Need | Approach |
| --- | --- |
| Feature pages | Typed records and individual routes; reuse verified feature data. |
| Pricing | Shared plans, billing units and total payable amount; verified terms. |
| Comparisons | Evidence-backed rows, unknown state, sources and dates checked. |
| Larger help center | Category routes and a compact full-text index; consider Pagefind when shipping entry bodies in index attributes becomes too large. |
| Pagination | Public entries, stable ordering and honest empty states. |
| MDX | Explicit component allowlist; media provenance and accessibility. |
| Forms | Real service/backend, validation and errors; success only after confirmed acceptance. |
| Locales | Translate routes, UI and content; locale canonical/hreflang. |
| Analytics | Small adapter/event map, CTA placement/page type, selected service's consent requirements. |
| Article feedback | Real endpoint or useful contact path; no fake stored votes. |
| RSS | Same public predicate and canonical origin. |

## Publication

`src/lib/content.ts` supplies the public predicate. Missing publication date is allowed for evergreen content; a provided date cannot be in the future. Draft is the default. Strict ISO parsing checks real calendar days, including leap years; quote YAML dates. Public guides require product/verification versions, a review date and evidence IDs. Public tutorials require a verified video with title/description. The schema accepts article, guide, tutorial, glossary, template and feature; the starter uses two collection route families and a shared reading layout. Add dedicated layouts when the actual product needs them.

Frontmatter uses only `sourceIds`/`claimIds`, not copied source objects. `src/lib/evidence.ts` resolves those IDs against canonical `site-plan/claims.json`. Referenced claims must be verified; missing sources or verification dates fail the build. Only public web URLs are shown; private locators remain out of HTML. A source with `public: false` is never linked. The scaffold copies a sibling v1 registry when available; otherwise it initializes empty arrays without inventing evidence. Download and FAQ metadata render from the same editorial contract; local download files and linked destinations still need actual content and QA.

Related IDs resolve within their collection; absent/draft entries are omitted. Update dates reflect real changes, never build time. Reading time is approximate and computed from content. Use renderer-provided heading slugs, including repeated headings and accents.

The starter begins `indexable: false`. Before enabling it verify domain, claims, CTA destination, content, author/source data, required business/contact information and interactions. The 404 page is always excluded from indexing and sitemap.

## Upgrades and verification

For new projects inspect official docs and published package metadata, choose stable versions, change packages and lock together, and run check/build. Preserve existing lockfiles and package managers. Do not use `latest` or caret ranges as a substitute for testing. Record tested Node version and engines.

Verify type/build diagnostics, routes/anchors, draft and future exclusion, guide-version validation, canonical/robots/sitemap consistency, mobile menu, keyboard focus, FAQ, search states, video activation, CTA and overflow. Inspect one populated article and guide; empty indexes alone do not test the renderer. Screenshot review is required before calling the design finished.
