# Starter and scaffolding

## Run

```bash
python3 /absolute/path/to/astro-build/scripts/scaffold.py \
  --target /absolute/path/to/new-project \
  --brief /absolute/path/to/site-plan/brief.json \
  --site https://your-real-domain.example
cd /absolute/path/to/new-project
npm ci
npm run check
npm run build
```

Resolve the actual installed skill path by frontmatter name. Do not use the example domain in production. Without `--site`, the output uses `https://example.invalid` and stays non-indexable. Scaffolding never installs or deploys.

## Brief

```json
{
  "schemaVersion": 1,
  "name": "Club product",
  "locale": "pl-PL",
  "audience": [{"id":"owners","role":"Właściciele klubów sportowych","organization":"Kluby sportowe","jobs":[],"pains":[],"objections":[]}],
  "problem": "Zapisy i informacje organizacyjne są rozproszone.",
  "primaryCta": {"label": "Poznaj zakres", "href": "#funkcje"},
  "features": [],
  "knownFacts": [],
  "unknowns": [{"id":"pricing","question":"Jaki jest cennik?","impact":"Oferta","resolution":"omit"}],
  "stage": "unknown",
  "scope": "landing"
}
```

Optional: `headline`, `description`, `eyebrow`, `secondaryCta`, `faq` (`question`/`answer`/`sourceIds`), `video` (`youtubeId`/`title`). Extra planning fields are preserved in `site-plan/brief.json`. The agent still creates a real copy deck and design.

The v1 audience array is preserved in the brief and projected into a short role label for display. A legacy audience string is also supported. Missing `stage` means the product stage is unknown; it does not mean the product is a prototype. The generated site starts non-indexable independently. An unresolved primary CTA (`label`/`href` null) becomes honest navigation to `#funkcje` and is flagged in QA, never a fake purchase or signup action. Missing product name or problem still requires a meaningful brief.

Features have `id` (safe slug), `name`, `description`, `status` (`available`, `beta`, `planned`, `unknown`) and `sourceIds`. Only available/beta records with source IDs render as current features. Planned/unknown records remain in the brief until explicitly resolved or presented as a labelled roadmap.

Supported UI locale families are Polish and English. More languages need translation. The script requires a new target, rejects symlink paths and unsafe/malformed inputs, and never overwrites a project. Existing repositories need selective integration.

## Generated parts

- Responsive homepage, menu, native FAQ, CTAs, feature cards and original CSS product-structure illustration.
- Blog/help indexes with functional title/description/tag/body search and empty states. Without JavaScript the complete published list remains visible.
- Markdown collections, publication filter, article/guide routes, renderer-derived TOC, optional author, dates, reading time, sources, related content and video.
- Canonical, OG text metadata and optional real OG image; JSON-LD; sitemap, robots and 404.
- Example article/guide are drafts: absent from routes, search and sitemap. Replace them with real content.
- Input copied to `site-plan/brief.json`; a sibling `claims.json` is preserved as the canonical registry (empty registry otherwise); `site-plan/qa.md` lists pending verification. Other strategy artifacts are not invented.

Editorial frontmatter supports all six kinds from `astro-editorial`, strict real ISO dates, optional downloads and FAQs. Public source links resolve from IDs through the shared claims registry. A planned/draft secondary CTA is omitted until its target exists; this is recorded in the original brief and must be resolved during implementation.

## Still required

Original product positioning/design, actual screenshots, real authors and proof, prices, competitive research, publication-ready writing, applicable legal content, analytics and form backends. Add FAQ only when answers are known. Resolve prototype copy before publication.
