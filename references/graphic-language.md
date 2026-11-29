# Original graphic language beyond screenshots

The goal is recognizable design, not an inventory of decorative tricks. Choose the most useful visual language for the project. A README can feel lively through color, emojis, typographic marks, art, diagrams or contrasts between sections. It does not need all of them at once.

## Build a visual system from the product

Identify two or three authentic cues from the logo, interface, output, domain, name or actual operation. For example, a file indexer may use paths and stacked sheets, an audio utility waveforms and rhythm, and a scanner lens geometry and evidence traces. Make a few reusable choices: stroke thickness, corner treatment, palette roles, line shapes and spacing. Use a recognizable motif across art and custom pictograms without repeating an entire banner. Preserve the existing brand. No generic abstract background should stand in for identity by itself.

| Graphic device | Best use | Craft rule |
| --- | --- | --- |
| Compact emblem | Opening and section accent | Recognizable silhouette, not tiny type; preserve actual logo |
| Bespoke hero | Establish product identity | One main subject, large negative space and relevant graphic language |
| Floating UI or terminal | Demonstrate product | Preserve actual capture or transcript, independent shadows, honest caption |
| Exploded layers | Explain an architecture or visual technique | Explicit real components, clear ordering, distinguish decorative from semantic layers |
| Icon-led feature group | Help scan capabilities | Consistent pictograms, real text labels and verified feature claims |
| Illustrated workflow | Explain steps | Keep step labels and arrows readable, include textual equivalent |
| Comparison panels | Clarify genuine differences | Common scale and conditions; avoid invented comparison values |
| Miniature diagrams | Introduce concepts | Keep node count manageable and use real relationships |
| Chart or map | Show meaningful evidence | Real source, units, scale, legend, accessible text; no fabricated data |
| Custom section accent | Create rhythm | Small and visually quiet, never substitute for useful content |
| Custom action art | Guide to download or docs | Clear text or alt, actual destination, no fake status |
| Animated demo | Show meaningful interaction | Real recorded operation, short duration, static alternative, modest size |

## Work with visual constraints rather than against them

GitHub's main body is a single-column document. Don't try to build a fully custom website with unsupported CSS. Put artistic composition inside standalone assets; put action links, commands, headings and essential explanations in native Markdown. Use a small icon with real text when helpful. Use `picture` with light/dark sources and an `img` fallback when the design requires distinct theme versions. For mobile, a sequential layout is usually more legible than a wide table of tiny cards. If you create a visual table, check the narrow version and include text equivalents.

### SVG and vector design

Choose a viewBox, establish focal points, then build intentional layers from paths, polygons, gradients, masks and filters. Give soft shadow filters a generous region; reserve transparent margins within the viewBox. Add contrast using geometry rather than indiscriminate glow. Use separate layers for art and labels, align elements, and test actual output. SVG filters may render differently; rasterize with a trusted available tool when reliable appearance is more important than vector scaling. Keep SVGs self-contained, no scripts, events, external resources, foreignObject or tracking. Avoid stuffing entire paragraphs into SVG. Use readable type at the final display width and preserve the original source or generation config if useful.

### Raster and photography

Use authorized source images. Composite on a transparent canvas with real alpha where depth is wanted. Use a larger canvas and proportional scaling, not fake interface contents. A photograph can be cropped and framed if the subject remains accurate. Do not generate or alter an image that is evidence of real software behavior in a misleading way. If illustrative art is created by a model, label it as conceptual when it could otherwise be mistaken for a real capture. Keep image processing local when possible; avoid uploading private screenshots. Avoid repetitive large gradients or heavy grain where small files matter.

### Typography and symbols

Typographic symbols such as `✦`, `→`, `◇`, `▸`, and meaningful emoji can establish a light, distinctive tone without custom CSS. Use them as part of the reading path, not an arbitrary prefix to every line. A technical project may use playful color when its identity supports it. Custom SVG pictograms can echo the project's visual motif while visible Markdown labels make their meanings accessible. Do not combine unrelated icon styles just to add variety. Test colorblind legibility for status and charts; use labels and shapes as well as color.

## Practical creative workflow

1. Open original project assets and identify their visual cues. Sketch two options, including one that does not use a generic hero banner.
2. Select a composition that makes the first-use path and product identity stronger. Choose a palette and the most helpful graphical device for the first body visual.
3. Create actual local assets using available tools: hand-coded SVG, a trusted vector/raster library, local image editor, chart renderer or image generation when appropriate. For screenshots, use [scene compositor](scene-compositor.md) or an equivalent independent-layer workflow.
4. Review the asset by itself, then in the actual page; compare native and mobile scale. Inspect both themes or disclose limitations. Refine the weakest asset and remove unused generated files.
5. Make the native text still pleasant and navigable if artwork is hidden. Keep graphics subordinate to the purpose of the page and technical facts.

A beautiful output does not require the bundled scene helper, a particular color scheme, a minimum number of emojis, or any particular external website. The only hard constraints are truth, scope, compatibility, readability and completing the requested visual deliverables. The [quality gate](quality-gate.md) treats an unreviewed generic composition as unfinished in Showcase mode.
