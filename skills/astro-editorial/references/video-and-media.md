# Video and media contract

## Verify before embedding

Accept a YouTube ID/URL supplied by the user or found and inspected from an appropriate source. Validate the ID's syntax and derive the embed/watch URLs; syntax alone does not establish that a video exists, is embeddable, is relevant or belongs to the product.

Record title, subject, source and verification result. If access is blocked, say which part could not be checked. A user-supplied URL can remain a plain link with honest metadata, but do not claim playback verification. Do not substitute an invented demo, unrelated film or guessed video ID.

Prefer the product's own demonstration when teaching its UI. A third-party educational video may supplement a topic, but do not imply endorsement or authorship. Link to the creator and source when that context matters.

## Player behavior

1. Render a semantic title/description and an ordinary watch link in HTML.
2. If a legitimate local poster exists, render it with dimensions and appropriate alternative text. Otherwise use a simple branded play surface; a poster is optional.
3. Enhance with a real button that inserts the iframe only after activation. Until then, do not request YouTube scripts, iframe, remote thumbnails or speculative preconnects.
4. Use `https://www.youtube-nocookie.com/embed/<validated-id>` and supported parameters. Do not start audible media automatically. Respect the site's actual consent model; do not claim nocookie removes every privacy obligation or third-party request.
5. Give the iframe a descriptive `title`, responsive geometry, controls, keyboard access and fullscreen support. Keep the external link visible even after insertion.
6. Preserve a suitable HTTP Referer. Do not use `referrerpolicy="no-referrer"`; YouTube documents blocked playback when the required Referer is missing. `strict-origin-when-cross-origin` is a reasonable default when compatible with the deployment.
7. Prefer no Player API dependency for a basic click-to-load embed. If using API events, handle errors by preserving the external link and textual content.

Use sufficient player dimensions to keep controls usable. Test on a narrow viewport; let video geometry expand vertically when a strict 16:9 box would violate the player's minimum height. Do not crop the player or hide its attribution/controls.

## Textual counterpart

State what the viewer will learn and the prerequisites for a product tutorial. Provide accurate key steps or a description so the article remains useful when the video cannot load. If a verified transcript/captions are available and reusable, include them or link them; never reconstruct a purported transcript from a title.

Distinguish a summary written by the site from verbatim captions. Preserve uncertainty about sections that were not watched/read. Timestamp chapter links only when checked against the actual video. Do not guess duration, upload date, view count or author.

## Images and downloads

Use original/licensed product media or screenshots the user authorized. Mark a proposed UI image as a concept if the feature is not shipped. Crop screenshots to the relevant task without removing important state/error context. Provide meaningful captions where they clarify the step.

Optimize dimensions/formats via the site's established Astro pipeline. Supply intrinsic dimensions to avoid layout shifts. Lazy-load below-fold media; do not lazy-load the genuine hero/LCP image just by applying a universal rule.

Resource links must target actual files. Show type and file size only from real metadata. A copy button must copy the intended complete snippet and communicate success/error accessibly. Never show “downloaded,” “subscribed” or “sent” without the underlying action succeeding.

## Verification record

In `site-plan/qa.md`, record: source URL, metadata verified, embed activated, playback checked or untested with reason, fallback link verified, poster provenance, and whether third-party requests occur before activation. Test the initial state and activation with the real browser's network behavior when tooling allows; otherwise describe the limitation.
