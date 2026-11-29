# Asset workshop

Create original documentation assets, not just Markdown. Choose tools already available; never assume a particular image model, browser, font or library exists. Prefer local assets; avoid external render services for private content. Keep sources or a reproducible script when practical.

| Device | Implementation | Use when |
| --- | --- | --- |
| Hero | Standalone SVG with viewBox, color fields, original vector motif, limited text | Need recognizable opening |
| Screenshot frame | PNG with separate original backdrop or transparent canvas, ambient/contact shadows, rounded mask and padding | Real UI helps explain software |
| Pictograms | 24/32/48-unit SVG, matching strokes, optical alignment, clear text label nearby | Features or evidence types |
| Architecture diagram | Mermaid or custom SVG; explicit nodes, arrows, labels and legend | Reader needs a mental model |
| Graph | SVG or PNG from measured data, source and units, textual summary | Quantitative evidence is relevant |
| Motion | Short optimized GIF/WebP with static fallback/caption | Real action is difficult to explain in stills |
| Section accent | Small abstract motif, restrained divider or emblem | Breaks dense content; not a substitute for useful visuals |
| Badge | Factual linked status or locally drawn action label | Helps choose/download/evaluate |

## SVG craft

Use a well-proportioned viewBox and actual dimensions. Provide a background when text contrast depends on it. Use gradients, masks, paths, rounded shapes, and `feDropShadow` or explicit shadow shapes inside the standalone SVG. Allow enough viewBox padding for shadows. Use `font-family="system-ui, sans-serif"` as a fallback; test rendering. Avoid tiny text, nested external resources, scripts, foreignObject, events, external fonts and animated filters. Escape user strings. Never embed credentials or personal paths. Keep essential content in Markdown. If SVG filters render inconsistently, export a PNG using an available trusted renderer and keep the SVG source.

## Build sequence

1. Inventory, inspect and identify source/license for real assets. Preserve existing source files.
2. Plan dimensions and motif. Draw two variants if the first looks stock; select based on brand fit, clarity and mobile scale.
3. Create files under an existing docs asset directory. Use semantic filenames (`findings-framed.png`, `evidence-flow.svg`), not `image1.png`.
4. Embed assets with relative paths, descriptive alt text for informative art, explicitly marked decorative HTML images where empty alt is appropriate (see [accessibility](art-direction-system.md#accessibility-and-visual-acceptance)), and a nearby equivalent for complex diagrams.
5. Open the actual generated file and examine its content, clipping, contrast, alignment, typography, theme and compression. Do not ship an asset merely because XML parses.
6. Remove unused generated files from the change set (never delete existing user assets without permission). Keep raw capture available when needed for inspection.

## Budgets (guidance, not quotas)

Prefer compact SVGs, generally tens of KB; optimized screenshots typically hundreds of KB, not multi-MB raw exports. A GIF may need more; choose a static image if animation adds little. Avoid unnecessarily large images and duplicated payloads. A longer complex diagram may justify more space. Use 1x and 2x exports only when they genuinely improve readability. Do not rasterize all text into a poster. Keep SVGs self-contained and use repo-relative paths.

## GitHub-safe building blocks

GitHub sanitizes inline CSS and scripts. Use `<img src="..." width="880" alt="...">`, simple alignment attributes, native headings, tables, links, details and alerts. For different image variants use `picture` with light/dark media sources and a default `img`, checking both. Do not assume arbitrary HTML/CSS layouts, dynamic widgets or inline SVG work in GitHub Markdown. See [GitHub markup](https://github.com/github/markup) and [diagram support](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams).

## Layered compositions

Use the [scene compositor](scene-compositor.md) for controlled independent background, geometry, light and image layers, including more than one screenshot if needed. Other available tools can produce richer curves, custom diagrams, vector art, typography and original backdrops. Use the [visual studio](../examples/studio/README.md) to compare visual approaches, not as a template. Background art can be bespoke, subtle or absent. Never let it obscure the subject.
