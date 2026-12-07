# Composition and interaction contracts

## Page families

| Family | Useful composition | Mobile rule |
| --- | --- | --- |
| Marketing homepage | Navigation, concise hero, product demonstration, workflow/features, proof, offer/action, FAQ | Readable promise and primary action early; visual below/alongside according to content |
| Feature / audience | Specific job and outcome, illustrative workflow, capabilities, limits, related guides | Keep steps in meaningful reading order |
| Editorial article | Breadcrumb, title/summary, factual metadata, answer, TOC, 60–75ch body, sources and related items | TOC disclosure near intro; avoid sticky sidebars squeezing body |
| Documentation | Search/categories, task context, prerequisites, steps, expected result, troubleshooting | Collapse navigation but preserve a clear path back to category |
| Comparison | Publisher context, verdict by use case, scoped matrix, methodology/sources, FAQ, next action | Scrollable table with labelled region and sticky first column or two-product selector |
| Pricing | Billing control, plan cards, limits, total cost, comparison of included services, questions | Keep currency/period/annual total together; no hidden material condition |
| Tool/template | Clear task, inputs/preview, output/download, explanation, relevant CTA | Inputs and results remain usable with touch and keyboard |

## Components

**Header.** Use a compact navigation for small sites. A mega-menu needs genuinely useful groups and published pages. A disclosure button has an accessible name and state; Escape closes an overlay; focus remains visible and returns to its trigger when appropriate. Close on navigation. Avoid hover-only navigation.

**Hero.** Communicate who the product serves and what it enables. Use one main CTA, useful supporting copy and a product visual that demonstrates the job. Do not put crucial text inside an image. Keep a decorative treatment subordinate to the content.

**Feature section.** Pair a benefit with the mechanism and evidence. A large relevant screenshot often explains more than six generic cards. Link to a feature or guide only when that destination exists.

**Trust module.** Display only real, attributable proof. Customer logos, partner logos and media mentions are different relationships. Label them accurately. A claim about measured savings requires the underlying measure and context.

**FAQ.** Native details/summary is a good default. Custom disclosures must expose state and relationships, remain keyboard-operable and keep text in HTML. Do not hide all useful content behind animation.

**TOC.** Derive anchors from the rendered H2/H3 identifiers. Avoid duplicate slug algorithms. Add scroll margin for a sticky header and optionally indicate the current section. Prevent nested H3 links appearing as peers without context.

**Video.** Show an informative poster when one is available; a real text link remains useful without it. Load the player after intentional activation. Do not preload many third-party embeds. Provide a text explanation of the actual task and captions/transcript when available.

**Tables.** Use caption, row/column headers and text labels for statuses. Put a large table in its own overflow region, not by hiding page overflow. Preserve critical caveats on small screens. Do not compress text until unreadable.

**Search.** Show loading, empty and error states when applicable. Label search and results. Start with a real index/filter or a clear link to browsable categories; never display a decorative input that does nothing.

**Forms.** Provide labels, validation and real outcome states. A demo must not say that data was sent when no backend exists. A working form is part of implementation, not a design annotation.

**Motion.** Prefer subtle feedback over continuous decoration. Respect reduced motion. Avoid autoplaying audio, inaccessible carousels and effects that obscure content during scroll.

## Originality and measured claims

Observed reference cues (2026-11-11): PostPlanify combines product video with a direct value proposition; Photo AI prioritizes dark comparison/result surfaces; wFirma organizes a broad product around multiple audiences. Choose the underlying communication pattern, not a branded skin.

These are design decisions and hypotheses. Without analytics or an experiment, do not call a pattern "high-converting" as a measured fact.

## Primary standards

Check current guidance when implementing:

- WCAG 2.2 quick reference: https://www.w3.org/WAI/WCAG22/quickref/ — normal text contrast 4.5:1, qualifying large text 3:1; keyboard, focus, reflow and target-size criteria apply in their stated contexts.
- Astro image handling: https://docs.astro.build/en/guides/images/ — use the project's supported image optimization path.
- Web Vitals: https://web.dev/articles/vitals — validate performance separately from visual appearance.
