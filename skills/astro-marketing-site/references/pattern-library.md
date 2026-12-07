# Pattern library: product, knowledge and acquisition

Observed 2026-11-11 on public pages. Treat this as a dated research snapshot, not a permanent description of the products. Patterns below describe information architecture and presentation; their existence does not demonstrate conversion uplift or search performance. Do not infer the sites' frameworks from their appearance.

## Contents

1. Research scope and visual observations
2. Reusable module inventory
3. Page recipes and relationships
4. Deliberate improvements
5. Sources

## Research scope and visual observations

PostPlanify's homepage pairs a left-aligned value proposition with a large product-demo thumbnail, primary/secondary actions and nearby proof. White surfaces, dark type, blue emphasis and generous space make the first screen easy to scan. Its article sample uses a breadcrumb, cover image, title, byline/date/reading time and a content/sidebar composition. These are desktop observations, not proof of mobile quality. [P1, P2]

Photo AI's comparison pages use dark surfaces, a bright primary action, a concise verdict panel, comparison cards and grouped tables. The pairwise page adds three numerical verdict cards before the table. Reuse comparison hierarchy and intent coverage; do not reproduce its arbitrary scores or branding. [A1, A2]

wFirma's desktop homepage uses a centered hero, a dark blue gradient, a contrasting registration action and distinct entry paths for accountants, businesses and implementation partners. Its broad menu separates software, automation, integrations and support. The knowledge ecosystem lives across related public sites. The tutorial screenshot was partly obscured by a cookie interface; infer its content structure from text retrieval, not unobserved screen geometry. [W1, W2, W3]

Representative pages were opened through web retrieval; root also visually inspected homepage/comparison/article samples in a browser. No account, checkout, paid feature, conversion analytics, comprehensive WCAG audit or mobile regression test was performed on the reference sites.

## Reusable module inventory

`Observed` means present in the cited page or its visible navigation. `Adaptation` is the pack's recommendation. Only activate modules when their input requirement is satisfied.

| Module | Observed source | Required input / inclusion gate | Adaptation |
| --- | --- | --- | --- |
| Hero with product proof | P1, W4 | Audience, result, genuine product visual or labelled concept | One primary action and optional lower-commitment demo |
| Announcement strip | P1 | Current meaningful launch/change and destination | Small, dismissible when appropriate; no permanent fake urgency |
| Navigation by audience | W1 | Distinct real customer jobs | Simple menu first; mega-menu only at useful content scale |
| Feature hub + detail | P3, W4 | Available features and workflow evidence | Tie every feature to a problem, visual, help article and CTA |
| Integrations | P1, W5 | Supported platforms, data flow and requirements | Explain sync direction, scope, limits and setup |
| Use cases / industry pages | P1, A5 | Different real needs and examples | Unique workflow and objections, not swapped keywords |
| Demo / tutorial video | P1, W3 | Verified URL, title, accurate textual steps | Click-to-load player and normal link fallback |
| Social proof / reviews | P1 | Authorized quote, attribution, provenance | Omit if absent; do not manufacture ratings |
| Case studies | P4 | Real customer, workflow, outcome and approval | Separate measured result from testimonial opinion |
| Pricing | P1, A3, W1 | Real prices, billing basis, scope and limits | Consistent data model; annual total beside monthly equivalent |
| FAQ | P1, A1, W1 | Real objections and supported answers | Native details/summary or accessible disclosure; link to detail |
| Comparison hub | A1, P5 | Verified comparable criteria and products | Narrow relevant selection and crawlable detail links |
| Pairwise comparison | A2, P5 | Row-level sources and dates | Explain both products' fit; show unknowns plainly |
| Alternative pages | A4 | Verified reason to switch and real options | Answer migration, limitations and best-fit questions |
| Blog categories / listing | P2, W2 | Published articles and meaningful taxonomy | Featured article, filters, useful empty state |
| Editorial article | P2, W6 | Original body, sources, metadata | Quick answer, generated TOC, readable body and related links |
| Knowledge base | P6, W7 | Actual task instructions | Search, categories, prerequisites and troubleshooting |
| Onboarding / migration | W8, W9 | Real setup/import flow | Steps, compatibility, limits and recovery paths |
| Glossary | P1 | Real terms with distinct explanatory value | Term → example → guide → related feature |
| Templates / downloads | P7, W7 | Actual downloadable or copyable material | Preview, instructions, usable file and relevant product action |
| Free utility / calculator | P8, A6, W7 | Valid algorithm/API and useful result | Validate input; explain assumptions; don't fake tool output |
| Changelog | P1, W10 | Dated real releases | Entries link to changed documentation |
| Trust/security page | W11, P1 | Verifiable policies and actual controls | Describe controls accurately; never invent certifications |
| Partner directory | W12 | Real partners and permission to list | Search/filter/contact appropriate to verified entries |
| Events/webinars | W1 | Actual event data | Accurate status, date, timezone and recording link |
| API / developer resources | P1 | Real API or SDK | Useful docs/examples; avoid promising nonexistent integrations |
| Newsletter | P1 | Real subscription endpoint and consent flow | Truthful confirmation, error and loading states |
| Sharing / AI-summary links | P2 | Real public destinations and supported link formats | Optional convenience; no claims of AI-search ranking effects |
| Outcome gallery | A5 | Real or accurately labelled outputs with provenance | Explain each example; use before/after only when it represents a real comparison |
| Community / ideas | A1 | Active destinations or implemented community | Link to real service; no decorative dead buttons |
| Resources footer | P1, A1, W1 | Published destination inventory | Curated groups; don't duplicate hundreds of links on every page |

## Page recipes and relationships

Use these as optional compositions, not mandatory section counts:

- **Homepage:** clear promise → primary action + product proof → actual jobs/features → demonstration → evidence → pricing or appropriate next step → objections → final action.
- **Feature:** problem → workflow → screenshot/demo → capability boundaries → supporting guide/integration → contextual FAQ → next action.
- **Audience:** role-specific task → relevant workflow → concerns → features → evidence → onboarding → action.
- **Integration:** connected systems → supported data and direction → requirements → setup → limitations/troubleshooting → related guide.
- **Article:** breadcrumb → title/summary → verified metadata → concise answer → generated TOC → body/examples → sources → related content → relevant action.
- **Help guide:** task/result → prerequisites/version → sequential steps → expected result → troubleshooting → related help; keep sales content secondary.
- **Tutorial:** learning outcome → real video/link → accessible text steps → resources → relevant next lesson.
- **Comparison:** publisher disclosure → best fit for each product → scoped table → limitations → pricing terms → migration → source dates → FAQ from the same evidence.
- **Tool/template:** task and input → working utility or preview → understandable output/download → assumptions/instructions → relevant product link.

Model these relationships as data; render only published destinations. Keep architecture in one domain initially unless the project has a concrete reason for subdomains.

## Deliberate improvements

- Photo AI's reviewed pairwise page marks some batch/editing capabilities available in its table while its FAQ says they are missing. A shared fact model must prevent that contradiction. Do not copy these claims as competitor research. [A2]
- Photo AI's entry price in the comparison omits the billing basis visible on its pricing page. Include interval, actual annual payment, currency and usage limits. [A1, A3]
- Broad catalogs and footers are options for a mature site. A new product needs useful pages, not a full combinatorial matrix of products, industries and cities.
- Distinguish observed patterns from proposed improvements: generated TOC, accessible video facade, centralized publication filtering and evidence validation are pack requirements, not claims about every reference site.
- Refresh facts on use. Do not mechanically change years in titles or update dates without reviewing content.

## Sources

- P1 https://postplanify.com/
- P2 https://postplanify.com/blog/how-to-respond-to-google-reviews
- P3 https://postplanify.com/features/content-calendar
- P4 https://postplanify.com/case-studies/hungry-af-media
- P5 https://postplanify.com/compare/buffer-vs-hootsuite
- P6 https://help.postplanify.com/en/
- P7 https://postplanify.com/templates
- P8 https://postplanify.com/tools/utm-generator
- A1 https://photoai.com/compare
- A2 https://photoai.com/compare/photoai-vs-midjourney
- A3 https://photoai.com/pricing
- A4 https://photoai.com/alternatives/midjourney
- A5 https://photoai.com/real-estate-agent-headshots
- A6 https://photoai.com/tools
- W1 https://wfirma.pl/
- W2 https://wfirma.pl/blog/
- W3 https://pomoc.wfirma.pl/-wystawienie-i-wysylka-faktur-do-ksef
- W4 https://wfirma.pl/program-do-fakturowania
- W5 https://wfirma.pl/integracje-z-e-commerce
- W6 https://wfirma.pl/blog/-nadawanie-uprawnien-w-ksef-najwazniejsze-kwestie
- W7 https://pomoc.wfirma.pl/
- W8 https://pomoc.wfirma.pl/-rozpoczecie-dzialalnosci-w-wfirma-pl
- W9 https://pomoc.wfirma.pl/-import-z-innych-programow
- W10 https://wfirma.pl/blog/rozwoj-systemu/aktualizacje
- W11 https://wfirma.pl/zaufanie-i-bezpieczenstwo
- W12 https://wfirma.pl/biura-rachunkowe-online
