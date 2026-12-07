# Publication, TOC and search behavior

## Use one public-content decision

Implement a shared predicate used by every public consumer. Accept explicit `draft === false`; exclude missing/true draft values. If `publishedAt` is present, normalize the date and exclude future entries. Treat malformed dates as validation failures. Keep private preview behavior separate from this public predicate.

Apply it to:

1. Static route generation and direct SSR route lookup.
2. Blog/help indexes, featured content and navigation.
3. Category and tag archives, pagination and counts.
4. Related content, homepage feeds and feature-guide links.
5. Public search data/indexes and search result routes.
6. Sitemap, RSS/Atom, feeds and generated structured data.

Check final build output, not only a filtered homepage. `robots.txt`, an obscure URL and `noindex` are not access controls. For static sites, scheduled publication needs a rebuild; a future date does not automatically redeploy a page. Describe that requirement if scheduling is requested.

When the application uses a preview mode, keep it separate, explicitly noindexed and access controlled if content is private. Do not expose draft metadata through an anonymous API or search file.

## Astro content implementation

Inspect `package.json`, the lockfile and existing content config first. Use the official docs matching the installed version. Modern collection projects define schemas in `src/content.config.ts`, use loaders and query through `astro:content`; older repositories may need different APIs. Do not perform an unrelated framework upgrade.

Resolve relationships with collection references or a central registry and reject broken IDs at build time. Markdown remains the default. MDX is executable authored content: compile only trusted repo/CMS authors with a deliberate component allowlist. Escape/sanitize untrusted HTML and never insert arbitrary customer text via unsafe HTML.

## Build the TOC from the rendered body

For a Content Collections entry, obtain headings from its render result and select depths 2 and 3. For directly imported Markdown, use its documented heading API. Reuse each returned heading's slug/ID exactly. If a processor customizes IDs, consume the final IDs instead of independently slugifying headings.

Ensure:

- No TOC item links to an absent DOM ID.
- Repeated headings get distinct, matching IDs.
- Polish diacritics and punctuation work in actual anchor navigation.
- A heading hidden by a tab/disclosure is handled deliberately; do not jump to invisible content.
- Focus/scroll behavior does not depend on smooth animation; respect reduced motion.
- Sticky headers do not obscure targets.
- Optional active state is announced without turning every scroll update into a live-region interruption.

Do not print a useless TOC for a short definition with one section. Keep long task guides navigable without making the top of the article a screenful of nested links.

## Reading estimate

Compute approximate reading time from human-readable body text, excluding frontmatter, navigation, code syntax and component source. Use a documented project-level rate (for example 220 words/minute) as a heuristic, not a scientific measurement. Do not count video duration as reading time; show it separately only when verified. Localize the label and pluralization.

## Search that works

Choose the smallest working architecture:

- Small collection: a build-generated, public-only data index plus client-side matching can be enough.
- Larger static collection: a static search index built from the final public HTML is suitable.
- Server-rendered project: a real server endpoint can provide search and progressive enhancement.

Do not add an external hosted search provider by default. Preserve an existing working implementation. Include title, description, body excerpt, kind, category, locale and destination URL; exclude unrelated footer/nav duplication and draft material.

Render a labelled search field, submit/clear affordance, result list, result count, empty state, loading state when relevant, and failure fallback. Results must have meaningful excerpts and real URLs. Keep search input out of `innerHTML`; render text safely. Debounce expensive matching and avoid downloading a full-document corpus on every page if it is unnecessary.

With JavaScript disabled or an index unavailable, show a usable all-articles/category list and an honest fallback message. Hide a JS-only search control until initialized, or replace it with a genuine server form. Do not display a broken search box as a non-JS fallback. A category list is a browsing fallback, not a claim that full-text search still works.

If search supports query URLs, preserve/back-forward navigation deliberately. Avoid indexing internal search-result URLs by default. Keep query telemetry optional and aligned with the site's actual analytics choice.

## Feeds and page metadata

Use one canonical URL per published entry and a unique title/description. Build breadcrumb/article metadata from actual rendered content. Do not emit ratings, reviews, author credentials, dates, video durations or FAQ answers that are absent or unsupported.

Include only content types appropriate to a feed. A documentation patch should not appear as a new blog publication by accident. Paginate large archives with stable URLs and useful previous/next navigation; do not fabricate hundreds of empty category pages.

## Focused verification

Create temporary unpublished and future-dated fixtures or inspect equivalent existing fixtures. Build and check their absence in route HTML, sitemap, feeds, category results, related content and search output. Delete temporary fixtures afterwards.

Exercise duplicate/diacritic TOC headings; a known search title, body phrase, no match and no-JS/index failure; keyboard-only FAQ/copy/download controls; direct article load and mobile layout. Use the project's existing testing tools when possible. Record what was actually tested in `site-plan/qa.md` and stop when the concrete risk is resolved.
