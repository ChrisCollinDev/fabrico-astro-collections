---
name: astro-editorial
description: "Build and improve Astro blogs, knowledge bases, help centers, articles, FAQs, tutorials, video libraries, glossaries and downloadable resource pages. Use for a SaaS content section, article layout, working table of contents or search, or feature pages linked to guides; follows observed PostPlanify and wFirma patterns. Polish output by default unless the project brief specifies another language."
---

# Astro Editorial

Build a useful publishing system with distinct editorial, documentation and marketing layouts. Produce working routes and believable content grounded in the actual product. Treat a request for a landing page as permission to add only the supporting content required by its brief, not an arbitrary library of generated articles.

## Load the task and evidence

1. Read the repository instructions and existing content conventions. Read available `site-plan/brief.json`, `sitemap.json`, `claims.json`, `design.json` and `content-plan.json`. Preserve unrelated work and existing route identity.
2. Use the brief's `locale`, `audience`, `problem`, `primaryCta`, `features`, `knownFacts`, `unknowns` and `stage`. Use Polish when no locale is set. For new work, keep assumptions in the plan; do not silently turn them into public claims.
3. For product instructions, inspect the actual UI, source, screenshots or versioned product documentation. Record evidence in `claims.json` by `sourceIds` and `claimIds`. Do not invent screen names, button labels, plan limits, prices, integrations, legal promises, customers, authors or videos.
4. Resolve cooperating skills by their frontmatter names, not directory names: `astro-site-strategy` for scope; `astro-visual-design` for tokens; `astro-build` for Astro implementation; `astro-site-qa` for final checks. If unavailable, perform the bounded workflow here using the project's existing stack. Do not stop merely because a sibling skill is missing.

## Select a content recipe

Read [layouts-and-content.md](references/layouts-and-content.md) before building a new layout. Choose explicitly:

| Reader's task | Recipe | Primary result |
|---|---|---|
| Understand a topic or make a decision | Editorial article | Answer, explanation, examples, sources |
| Complete a task in the product | Task guide | Preconditions, steps, expected result, troubleshooting |
| Evaluate a product capability | Feature landing with guides | Benefit, demonstrated workflow, evidence, relevant next action |
| Watch one real demonstration | Tutorial | Verified video plus useful textual counterpart |
| Find an answer | Knowledge hub / FAQ | Working search, categories, short answers with deeper links |
| Understand a term | Glossary | Clear definition, contextual example, related concepts |
| Obtain a reusable resource | Template/download page | Preview, actual file or functional copy action, usage instructions |

Read [patterns-and-sources.md](references/patterns-and-sources.md) only when selecting or explaining the reference patterns. Treat its observed facts separately from recommended improvements. Do not copy reference branding, articles or UI assets.

## Plan before populating

Update only relevant entries in `site-plan/content-plan.json`, with `{schemaVersion: 1, items: [...]}`. Each item uses `id`, `pageId`, `type`, `status`, `intent`, `outline`, `featureIds`, `claimIds`, `relatedPageIds`. Keep its `pageId` aligned with `site-plan/sitemap.json`.

Read [authoring-and-model.md](references/authoring-and-model.md). Use [content-entry.schema.json](assets/content-entry.schema.json) as the reusable frontmatter contract; adapt it to the installed Astro version with schema validation. Extend an existing compatible schema instead of replacing it. Starter templates are drafts and must never publish unchanged:

- [article.template.md](assets/article.template.md)
- [guide.template.md](assets/guide.template.md)
- [feature.template.md](assets/feature.template.md)
- [tutorial.template.md](assets/tutorial.template.md)
- [glossary.template.md](assets/glossary.template.md)
- [resource.template.md](assets/resource.template.md)

Create the number of entries needed for the requested deliverable. Prefer one complete, source-backed example for each required layout over many thin pages. Keep unsourced product-specific instructions as drafts while completing the schema, layout, search and genuinely supported content.

## Implement the publishing behavior

Read [publication-and-search.md](references/publication-and-search.md) for routing, draft filtering, TOC and search. Apply these requirements:

1. Use Astro Content Collections and Markdown by default. Use MDX only for trusted authored content requiring reviewed interactive components; never compile untrusted submissions as executable MDX.
2. Generate the TOC from the rendered H2/H3 headings and their real IDs. Use a single source for headings, anchor links and active states. Support accented text and duplicate headings; never compute a second, incompatible slug list.
3. Render one H1, meaningful breadcrumbs, category links, correct heading hierarchy, readable article width, captions and relevant related links. Use the verified author and dates when provided; omit unavailable metadata. Compute reading time from article text and label it approximate.
4. Separate evergreen educational articles from help tied to a product version. Preserve original publication dates; update revision/review dates only for actual changes or checks.
5. Apply one public-content filter to generated routes, indexes, category/tag pages, search, related links, sitemap, RSS and structured data. Default `draft` to `true`; do not rely on `noindex` to conceal a draft.
6. Provide functional search with labelled input, results, empty/error states and a useful non-JavaScript fallback. Static category navigation and a browsable all-articles list must remain usable if enhanced search cannot load. Never leave an inert search box.
7. Use contextual CTAs. A task guide prioritizes completing the task and getting help. Keep sales banners out of its steps. Newsletters, feedback forms, downloads and copy buttons must work or be omitted.
8. Read [video-and-media.md](references/video-and-media.md) when a real video is available. Use a verified/user-provided ID, click-to-load `youtube-nocookie.com`, an accessible title, textual description and permanent external link. Avoid third-party poster requests before activation; use a local poster or no poster. Do not invent a transcript or start audible media automatically.

## Validate and report

Run the project's content validation, type check and build. Exercise one article and one guide, plus every newly added interactive module. Record results in the relevant section of `site-plan/qa.md`, including skipped checks and access limits.

Verify:

- Draft/scheduled fixture absent from routes, public lists, sitemap, RSS and search.
- Every TOC anchor and breadcrumb resolves; sticky elements do not obscure target headings.
- Related links resolve to public content of the correct locale; no dead category or empty generated tag pages.
- Search handles a known title, a body phrase, no result and unavailable JS/index.
- FAQ toggles and copy/download controls work with keyboard; feedback never reports fake success.
- Video link works without JS; embedding failure leaves a usable link; no invented video metadata.
- Article and guide layouts remain readable at narrow and wide widths; long tables/code scroll locally.
- Public copy contains no template markers, invented claims, false author metadata or fabricated product walkthrough.

Describe what was implemented, which content is intentionally draft and what evidence is missing. Distinguish a working content system from a fully researched content library. Do not claim search, video playback, publishing or accessibility checks passed unless exercised.
