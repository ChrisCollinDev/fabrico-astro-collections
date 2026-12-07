# Editorial patterns and sources

Observation date: 2026-11-11. These are structural observations from public pages. They do not establish conversion rates, technology choices, accessibility compliance or search rankings.

## Observed patterns

| Source | Observed pattern | Portable application |
|---|---|---|
| [PostPlanify article](https://postplanify.com/blog/how-to-respond-to-google-reviews) | Breadcrumbs, byline, publication and update dates, reading time, quick answer, section jump links, steps, examples, FAQ and related resources | Put the reader's answer early; offer progressive detail and clear authorship |
| [wFirma blog](https://wfirma.pl/blog/) | Topic taxonomy, subcategories, search, highlighted updates and links to help | Build browsable content clusters and distinguish product updates from general advice |
| [wFirma blog article](https://wfirma.pl/blog/-nadawanie-uprawnien-w-ksef-najwazniejsze-kwestie) | Date, tag, linked section list, examples, official source links, related material and contact about omissions | Connect explanation to evidence and a useful next article |
| [wFirma help](https://pomoc.wfirma.pl/) | Product-based taxonomy, getting-started material, tutorials, ebooks and tools | Organize support around product tasks and task stage |
| [wFirma KSeF guide](https://pomoc.wfirma.pl/-ksef-czyli-krajowy-system-e-faktur) | Heading navigation, UI steps, screenshots, embedded tutorials, troubleshooting, FAQ and download | Maintain a task-oriented manual with contextual evidence and failure recovery |
| [wFirma tutorial](https://pomoc.wfirma.pl/-wystawienie-i-wysylka-faktur-do-ksef) | Learning outcomes, a YouTube player and links to related instructions | Give each demonstration a discoverable page and useful textual context |
| [wFirma feature page](https://wfirma.pl/program-do-fakturowania) | Capability hero, product visual, benefits, subfeature links and repeated trial action | Use a feature as a hub connecting evaluation to detailed help |
| [wFirma integration page](https://wfirma.pl/integracje-z-e-commerce) | Workflow benefits, partner integration and supporting capabilities | Explain what actually flows between systems and link setup instructions |
| [wFirma update index](https://wfirma.pl/blog/rozwoj-systemu/aktualizacje) | Dedicated product-update category linked from main pages | Provide a real changelog when changes exist |

## Deliberate improvements, not observed claims

- Generate TOCs from rendered headings, and verify all anchors.
- Use local video posters and click-to-load embeds; a remote YouTube thumbnail is already a third-party request.
- Filter drafts consistently from all output paths, not just the homepage.
- Track content review dates and product version coverage.
- Provide semantic article/guide layouts, working keyboard navigation and mobile fallback.
- Use contextual crosslinks rather than attaching the same unrelated promotional block everywhere.
- Prefer a single-domain structure for a new product unless separate hosts solve a real operational need.

## Avoid importing reference weaknesses

Large sites support much denser menus than a young product needs. A comprehensive feature list is not evidence that every module belongs above the fold. Repeated resource feeds can dilute a page's primary task. Treat these as design judgments to test, not measured conversion findings.

Never copy source-site scale claims, customer counts, certificate badges, testimonials, screenshot content or author identities. Treat publisher marketing assertions as claims requiring their own evidence. Preserve dates precisely; phrases such as “next year” become misleading after an article ages.

## Official implementation references

- [Astro Content Collections](https://docs.astro.build/en/guides/content-collections/): schemas, references, collection filters and rendering.
- [Astro Markdown](https://docs.astro.build/en/guides/markdown-content/): heading IDs and rendered headings.
- [Astro reading time recipe](https://docs.astro.build/en/recipes/reading-time/): derive a reading estimate from source content.
- [YouTube embedding help](https://support.google.com/youtube/answer/171780?hl=en): privacy-enhanced embeds and playback constraints.
- [YouTube player parameters](https://developers.google.com/youtube/player_parameters): supported parameters and minimum player sizes.

Recheck APIs against the project's installed version before writing integration code. Do not freeze an implementation merely because it matched the observation date.
