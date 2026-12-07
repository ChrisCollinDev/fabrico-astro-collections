# Layout recipes

## Shared foundation

Use the site's design tokens, navigation and footer. Use an article measure around 65–75 characters as a starting design target, not a hard accessibility standard. Give long prose a comfortable line height, distinct H2/H3 hierarchy and consistent spacing. Let tables, code and diagrams scroll in their own containers instead of widening the whole page.

Render breadcrumbs from the route taxonomy, with a labelled `<nav>`, ordered links and `aria-current="page"` on the current item. Each page owns one H1. Navigation labels must reflect a visitor's task, not the implementation collection name.

Desktop TOC can occupy a narrow side column when space allows; mobile uses an in-flow disclosure. A sticky TOC must not cover the footer or header controls. Give anchor targets `scroll-margin-top` appropriate for the actual sticky header. The document remains readable without JavaScript; active-section highlighting is optional enhancement.

## Recipe A: editorial article

| Position | Module | Content rule |
|---|---|---|
| Start | Breadcrumbs and category | Link only to existing indexes |
| Header | H1, descriptive deck | Promise what the article actually answers |
| Metadata | Author, publication/update dates, reading estimate | Show only confirmed author/dates; estimate from text |
| Answer | Brief direct answer / key takeaways | Make it useful without needing to read everything |
| Navigation | Generated TOC | H2/H3 from the rendered body |
| Body | Explanation, examples, steps, comparisons | Match the search intent; support specific factual claims |
| Media | Relevant image/table/video | Explain a point; no decorative stock image requirement |
| End | Sources and contextual related reading | Link specific citations where the claim appears |
| Next action | One relevant product or resource CTA | Optional; must follow naturally from the topic |

Use full paragraphs for explanations and ordered steps for procedures. A formula, calculation or example must disclose its assumptions. Do not introduce “research results” or percentages without a source. Keep hypothetical examples clearly labelled.

## Recipe B: task guide / help article

| Position | Module | Content rule |
|---|---|---|
| Start | Breadcrumbs in help taxonomy | Reflect task category |
| Header | Action-oriented H1, intended result | E.g. configuring a confirmed feature |
| Coverage | Verified product version/build and review date | Required for publishable product walkthroughs |
| Before starting | Role, permissions, plan or prerequisites | Only confirmed requirements |
| Navigation | Generated TOC | Include meaningful task stages, not every tiny click |
| Instructions | Numbered steps with exact real UI labels | One action and observable result per meaningful step |
| Evidence | Screenshots or verified demonstration | Place beside the step they explain |
| Finish | How to confirm success | Explain an actual visible/system result |
| Recovery | Common errors and fixes | No invented error codes or unsupported recovery steps |
| Next | Related task and support channel | No aggressive sales block inside the procedure |

Separate role-dependent and version-dependent branches. If a user may lose work by following a step, describe the actual consequence at that step, not as a generic warning list. Do not invent a required permission to make a walkthrough look complete.

A guide without product evidence stays draft. Complete the visual layout and content model, then report the exact missing source. When only broad functionality is known, write an educational explanation rather than pretending to know the product UI.

## Recipe C: feature landing with guides

| Position | Module | Content rule |
|---|---|---|
| Hero | Outcome, capability name, CTA | Use brief-approved capability and action |
| Demonstration | Real screenshot or labelled concept | Never present a concept as shipped functionality |
| Workflow | Three to five logical stages | Ground in product evidence |
| Detail | Capability/benefit groups | Link to accurate supporting guides |
| Constraints | Requirements or relevant limitations | Include material constraints from evidence |
| Learn | Two to four selected tutorials/articles | Choose by task relevance, not arbitrary recency |
| FAQ | Evaluation questions | Answer only supported questions |
| End | Primary conversion CTA | Match the buyer's stage |

Use a wider marketing composition than the article body. Keep visual hierarchy and whitespace; do not turn this page into a giant documentation sidebar. Use the same capability IDs as `brief.features` and the claim registry.

## Supporting recipes

### Blog hub

Offer a clear topic statement, optional one featured article, meaningful category links and a paginated list. Cards need title, useful excerpt, category, public date when available and an actual link. Show a count only if computed from the displayed/public dataset. Avoid empty tag archives.

### Knowledge hub

Prioritize search, first steps and task categories. Include popular items only if analytics support popularity; otherwise label them “Recommended” or “Start here.” A category card names its task and offers representative links. Give a clear support path after unsuccessful search.

### FAQ

Use short answers written from actual policy/product facts. Follow complex answers with a help link. Native `<details>/<summary>` is a reasonable baseline; custom toggles need correct state, keyboard support and visible focus. Render the answer in HTML. Build FAQ for users; do not promise Google FAQ rich results or assume obsolete schema advice remains current.

### Tutorial/video library

Each verified video gets a title, outcomes, topic/category and the actual link. A tutorial page includes text sufficient to understand its subject even if the player fails. See `video-and-media.md` for media behavior; do not create fictitious channel history or durations.

### Glossary

Lead with a one-paragraph definition, then an example in the product's domain and links to related concepts or guides. Create alphabet/category navigation from real entries. Do not create hundreds of near-empty pages to populate a glossary.

### Template / resource landing

Show what the resource accomplishes, what it contains, format, prerequisites, usage steps and a real preview. Use a working download link or copy control. Label original examples as examples; do not claim legal approval or official status. Do not require email merely to imitate another site's lead magnet; add gating only when requested and a real endpoint exists.

### Changelog

Record dated shipped changes and link affected guides. Separate released, beta and planned capabilities. Do not invent release cadence. Correct the help version coverage after a relevant UI change.
