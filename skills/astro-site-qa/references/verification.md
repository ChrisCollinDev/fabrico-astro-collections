# Verification guide

## Hard gates

- Source compiles and the intended output is generated with the project's actual dependency versions.
- Public navigation/CTA links reach working intended destinations. Real form success requires a successful authorized backend outcome; a local demo explains its scope honestly.
- Planned/draft content is absent from generated pages, lists, sitemap, RSS, search and related items.
- Marketing and comparison facts have evidence. Assumption/unknown/contradicted claims cannot silently become public facts.
- No invented product screenshots, reviews, customers, case-study outcomes, prices, security claims or video IDs.
- No catastrophic mobile overflow, inaccessible primary navigation or unreadable content.
- Indexing/canonical behavior matches preview vs production intent.

## Qualitative review rubric

Use pass / needs work / not tested with concrete examples, not an arbitrary total score.

| Dimension | Review question |
| --- | --- |
| Positioning | Can the intended visitor identify the problem, product and next action? |
| Originality | Does the design fit this product rather than reproduce a reference brand? |
| Visual coherence | Are type, spacing, colors, imagery and layout consistent throughout? |
| Product explanation | Do visuals demonstrate actual tasks and results? |
| Information architecture | Can users move from question to feature/help/comparison without dead ends? |
| Editorial quality | Is the article useful, navigable and supported rather than keyword padding? |
| Comparison integrity | Are criteria fair, scoped, sourced and consistent with FAQ and pricing? |
| Interaction quality | Do controls operate, communicate state and have appropriate fallback? |
| Accessibility | Are semantics, keyboard, focus, labels, contrast, reflow and media alternatives reviewed? |
| Performance | Does the page avoid unnecessary hydration, embeds, font loads and oversized images? |

## Browser sample

Inspect each implemented layout once plus variants that introduce distinct behavior. Typical sample: homepage, feature, article, guide, comparison, pricing and search. At minimum check a narrow and wide viewport; use intermediate width for dense/navigation layouts. Device widths are test samples, not proof of all-device coverage.

Perform keyboard checks: skip link, Tab order, Enter/Space activation, Escape on overlays, focus return, clear field labels and errors. Inspect reduced-motion support. If using accessibility automation, record version and violations and manually verify relevant items. Do not equate zero automated findings with complete WCAG compliance.

Check text contrast using the actual foreground/background: WCAG AA generally requires 4.5:1 for normal text and 3:1 for qualifying large text. Check non-text contrast, target size and focus rules in their actual scope; do not reduce accessibility to one number.

## Performance

Use measured output. The Core Web Vitals good thresholds are LCP <=2.5s, INP <=200ms and CLS <=0.1 at the 75th percentile, with mobile and desktop assessed separately. These are real-user goals. A local Lighthouse run does not certify field INP or field CWV.

For a new static marketing page, aim to keep most content in prerendered HTML, defer optional embeds, optimize images and limit hydrated islands. Choose budgets appropriate to assets and hosting; explicitly state any project-specific budgets instead of claiming a universal kilobyte limit.

## Search and structured data

- Inspect actual generated HTML metadata. Check one canonical per indexable route; exclude query/filter duplicates or handle them deliberately.
- Verify sitemap entries point only to public canonical pages. Preview noindex is intentional; production noindex is a blocker unless requested.
- Use schema types only for visible truthful entities with required data. Never synthesize AggregateRating/Review to decorate a SaaS page.
- FAQ remains useful UI. Google Search no longer displays FAQ rich results as of May 7, 2026; don't add old promises to a deliverable.
- Do not claim llms.txt increases Google rankings. A plain machine-readable product summary can still be useful if explicitly requested.
- Programmatic pages require unique value and actual evidence. Avoid combinatorial pages that only replace product, city or industry names.

## Script scope and limitations

`audit_site.py` parses local generated HTML with the Python standard library. It checks local URLs, basic document metadata, H1 count, duplicate IDs, img alt presence, local src/href existence and JSON-LD syntax. It checks plan entries whose paths identify concrete routes; it does not expand route patterns. For existing backend routes outside the generated static output, use explicit `--allow-route /app` or `--allow-route "/app/*"`; the report marks them as not tested and they still require independent verification. It also detects the editorial templates' WYMAGA_UZUPELNIENIA markers and canonical URLs pointing to absent local output. It does not evaluate JavaScript, CSS, actual accessible names, visual contrast, external link availability, API behavior, source truth or all sitemap/search content. Use browser and content review for those.

For adapters with `dist/client`, point at that directory only for its rendered HTML coverage. Do not report SSR routes as checked just because asset scanning passed.

## Official references, checked 2026-11-11

- https://www.w3.org/WAI/WCAG22/quickref/
- https://web.dev/articles/vitals
- https://developers.google.com/search/updates
- https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
- https://docs.astro.build/en/guides/images/
- https://docs.astro.build/en/guides/on-demand-rendering/
