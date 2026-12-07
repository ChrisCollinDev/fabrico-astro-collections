---
name: astro-visual-design
description: 'Design and refine the visual system of an Astro marketing site: typography, tokens, homepage composition, product demonstrations, responsive navigation, editorial layouts, knowledge bases, pricing and comparison tables. Use when a site needs professional visual quality, coherent page families or adaptation of SaaS reference patterns. Preserve an established brand; create an original direction when none is supplied.'
---

# Astro Visual Design

Create a coherent, product-specific design system and implement it in components. Design for comprehension and credible product proof. Use visual polish to support those goals; don't claim that appearance alone demonstrates conversion performance.

## Inspect and decide

1. Read the brief, scope, existing styles and real assets. Inspect reference screenshots if provided. Record observed patterns separately from your proposals.
2. Choose a direction with a concrete reason: an operational B2B tool may benefit from calm, readable product UI; an image product may benefit from result galleries; a dense business platform may need audience navigation. Do not automatically reproduce a dark theme or a blue gradient from the reference.
3. Define a distinctive visual anchor: product workflow, outcome gallery, timeline or a strong typographic composition. Avoid adding unrelated dashboard charts as decoration.
4. Write `site-plan/design.json` using [assets/design.example.json](assets/design.example.json) as a shape. Adapt every example value. Keep internal design rationale out of public UI.

## Build the system

Read [references/compositions.md](references/compositions.md) for page families and component behaviors. Use [assets/tokens.css](assets/tokens.css) as an optional starting point, not a mandatory theme.

- Define semantic color tokens for surface, text, muted text, border, accent, positive, warning and focus. Check actual rendered contrast, including disabled/hover/error states.
- Define a type hierarchy with readable body text, distinct H1/H2/H3 and a comfortable article measure. Use fluid sizes with sensible minima/maxima. Self-host licensed fonts or use a good system stack; avoid unnecessary font families and weights.
- Set spacing, container widths, corners, borders, shadows and layer order once. Use those tokens consistently.
- Design narrow screens intentionally: visual/source order, stacked hero, tap targets, menu, TOC, comparison overflow and CTA positions. Test at 360/390, 768 and 1280/1440px; these are working inspection widths, not claims about device coverage.
- Use native semantics, visible focus, a skip link, readable error states and reduced-motion support. Prefer interactions that still expose useful content without JavaScript.

## Compose representative pages first

Implement one homepage hero plus a feature section, one article, and the densest requested data page before multiplying routes. Inspect screenshots, then propagate the corrected patterns.

Give the homepage variation in section composition: hero, large product demonstration, alternating workflow, useful comparison, meaningful proof and FAQ. Use grids for parallel items, not as the default shape of every section. Avoid repetitive icon-heading-sentence cards when a real screenshot, process or table explains more.

Keep one primary action per page intent. A secondary action should represent a useful alternative such as viewing a demo, not compete with the same prominence. Position supporting evidence near the relevant claim. Keep sales modules secondary in documentation.

## Make visuals honest and useful

Use supplied screenshots with meaningful crops/captions and readable text. If the app is not built, create code-native UI illustrations marked as illustrative where their status matters. Show real product information where available; do not invent metrics, customers or actual integrations to fill space.

Use original or appropriately licensed imagery. Do not extract reference-site portraits, logos or UI screenshots for the user's site. AI-generated illustrations are optional; never use them as a fake customer, testimonial, certification or accurate existing-product screenshot.

For galleries, state what each image demonstrates. For video, give a real title and intentional play action; use the `astro-editorial` video pattern. For comparison tables, use the `astro-comparisons` evidence model and clear unknown/partial states, not only red/green ticks.

## Verify the design

Inspect desktop and mobile screenshots and actual interactions. Fix overflow, cramped text, inconsistent alignment, clipped focus, weak contrast, illegible screenshots, excessive empty space and sticky layers covering content. Do not describe an unseen layout as verified.

Record the chosen direction, implementation deviations and untested states in `site-plan/qa.md`; run `astro-site-qa` for the complete gate. Deliver a consistent component system, not an isolated polished hero with unfinished lower sections.
