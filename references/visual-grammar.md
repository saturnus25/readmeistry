# Visual grammar: design outside the presets

Treat graphic design as a language made from primitives, relationships and constraints. The goal is to invent a visual system for this project, not to collect decorations. Nothing in this library forbids a technique simply because it has no preset or script.

## 1. Extract the visual DNA

Look at the actual logo, UI, domain objects, terminology, palette and existing artwork. Extract 2-4 distinctive properties: a silhouette, corner treatment, spacing rhythm, line motif, metaphor grounded in the product, signature color or visual action. For a scanner this could be layered evidence, a lens aperture, traced paths and confidence bands; for a compiler, transformations and structured tokens; for a music tool, waveforms and rhythm. Do not use unrelated clip art. A technical concept can be playful without becoming a joke.

Write a short working design brief: audience; desired feeling; what to show; focal subject; signature motif; color roles; texture/edge language; typography; visual exclusions; how the result survives GitHub's themes. If the project has no brand, choose an intentional, provisional visual vocabulary without overwriting its logo or claiming official rebranding.

## 2. Build from independent layers

| Layer | Possible materials | Purpose |
| --- | --- | --- |
| Canvas | Transparent gutter, neutral surface, full color field | Relationship with GitHub's surrounding page |
| Atmosphere | Radial light, tonal fields, graduated mesh, broad soft highlights | Creates depth and directs the eye |
| Structure | Curves, clipped polygons, contours, grids, line systems, overlapping planes | Provides composition and recognizable graphic DNA |
| Surface | Subtle noise, paper texture, halftone, stipple, hatching, metallic highlight | Adds character without reducing text contrast |
| Secondary objects | Symbols, small orbital nodes, label tags, exploded views, diagrams | Communicates meaning or establishes rhythm |
| Foreground | Real screenshot, original logo, object illustration, key concept, native text | Primary point of attention |
| Elevation | Ambient shadow, contact shadow, edge, localized light reflection | Separates foreground from backdrop or canvas |
| Overlay | Sparse callouts, connectors, arrows, numbering | Directs readers to real details, not fake evidence |

Not all layers are mandatory. Combine them in different orders. Keep the highest contrast and finest detail around the focal subject; reduce detail behind UI. A transparent floating screenshot can be more sophisticated than a complicated panel. Use a dark soft ambient shadow that extends outside the backdrop when the design benefits, rather than clipping the shadow to a rounded rectangle. A contact shadow is tighter and darker, not a second border.

## 3. Make shape and color do work

The following asymmetry belongs primarily to the backdrop, not to the evidence-bearing foreground. A frame can be a split field, asymmetric crop, an off-center orbit, overlapping paper planes, concentric contours, folded ribbon, line grid, gradient mesh, topographic field, geometric cutout, broken border or a silhouette related to the logo. Use custom Bézier paths, masks and clipping when needed. Create the geometry for the content: a wide terminal calls for long horizontal flow; a portrait mobile UI calls for vertical balance; two screenshots may need different sizes. Preserve aspect ratio. Avoid the same rounded rectangle plus two blobs for every app. See [alignment and balance](alignment-and-balance.md) for placement defaults and exceptions.

Choose a base, a foreground, a primary accent, a secondary accent and a restrained highlight. One or two accents with hierarchy are often more striking than six equal colors. Color must not encode meaning alone: add labels or shapes. Respect brand colors even if your favorite palette differs. Use neutral areas to let accents breathe. Gradients should have a purpose: highlight the focal point, connect regions or establish a direction. A uniform barely-visible gradient is a missed opportunity when a designed stage is requested.

Try contrast relationships instead of picking random colors: analogous color for continuity, complementary accent for tension, split-complementary for multiple planes, monochrome with a single warm highlight, or neutral base with saturated product color. Test on both page themes. Don't assume dark mode requires a dark asset: a deliberate light illustration on dark can be striking, but do not blind readers with a huge white slab.

## 4. Composition primitives

- **Anchor and counterweight:** one dominant subject balanced by a small offset motif, empty space or label.
- **Flow:** diagonals, curves, arrows, implied sightlines, ascending or descending scale. Follow reading order.
- **Overlap:** near and far elements, partial occlusion outside important UI, crossing the panel boundary only for a deliberate editorial arrangement, never as the default single-screenshot treatment. Keep a clean silhouette and avoid hiding information.
- **Rhythm:** repeated motif at varied scale, alternating dense and spacious regions, visual pauses. Repetition creates identity; variation avoids mechanical template feel.
- **Contrast:** large/small, solid/outline, dark/light, dense/quiet, matte/luminous. Avoid giving every element equal importance.
- **Continuity:** repeat a small motif or accent in later illustrations, badges or section marks, not the complete hero layout.

Try two or three thumbnails of fundamentally different composition, not the same composition recolored. Compare silhouette and focal dominance at 25% scale, then at reading size. Discard visually redundant candidates. Adapt the chosen language across the README, rather than assembling a collage of disconnected styles.

## 5. Typography and pictograms inside art

Use one display voice and one functional voice, often system sans and mono. Let native Markdown handle body text. Large readable titles, short labels, consistent baselines and generous spacing survive image reduction. Avoid a wall of text in a graphic. Never rely on a remote font or font file being available on GitHub: use broadly supported families, optionally convert short display lettering to paths using licensed local tools, or export raster. Keep the actual product title and accessible descriptions in Markdown.

A pictogram family has consistent stroke weight, corners, optical size and fill style. Derive a few bespoke icons from domain objects. Use emoji for fast semantic scanning and warmth, not arbitrary ornamentation. A search icon and a report icon can coexist with a custom diagram. Repeated emoji of unrelated foods is not a visual identity. Native text and links remain primary.

## 6. Build your own technique

If a desired visual cannot be produced by `compose_scene.py`, use SVG paths/filters/masks, a local drawing tool, a custom Pillow routine, an available image-generation tool for non-evidence art, or another safe workflow. You can write small repeatable code for a project-specific asset. Do not force the brief to fit the helper. Prefer editable source alongside the exported asset when reproducibility matters. Never fabricate a screenshot, falsely show capabilities, or create unrelated product code to make a demonstration.

See the [Atelier](../examples/atelier/README.md) for contrasting visual strategies; [production playbook](production-playbook.md) for tool selection; [delivery](delivery-and-accessibility.md) for GitHub constraints.
