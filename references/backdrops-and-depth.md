# Backdrops, lighting and depth

This is an art direction reference, not a fixed visual template. A screenshot is the subject; the backdrop is the stage. They should be designed independently.

## The important distinction

A screenshot pasted inside a uniformly colored rounded rectangle often looks like a picture glued to a card. A screenshot with intentional surroundings, a contact shadow and a broader ambient shadow looks like it is floating above a designed surface. A transparent image can float directly on the GitHub page without a surrounding rectangle at all. Both treatments are valid. Do not add a background to every image.

### Five-layer mental model

From back to front:

1. **Outer canvas:** normally transparent when the image needs to blend into the README. Reserve room around the entire scene, especially below and to the light-opposite side of the subject.
2. **Backdrop:** a smaller scene panel, full-bleed field, or no backdrop. Shapes, gradients and lighting stay inside this layer; they do not clip the subject shadow. Design the edges readers actually see.
3. **Ambient shadow:** large, soft, diffuse, usually dark and below or opposite the dominant light. A shadow extending onto transparent space creates the sensation of elevation beyond the panel.
4. **Contact shadow:** tighter and less blurred beneath the subject. It anchors the window to the imagined surface. Do not make it a thick black outline.
5. **Subject:** actual screenshot, terminal frame, product image or other foreground, with optional fine rim for separation. Preserve the underlying pixels and content. Do not filter the UI itself to match a color palette.

The backdrop is not a clipping parent for the shadows or window. Center a lone window in the panel by default; only the shadow may extend beyond the panel without an explicit compositional reason. Clip only the backdrop and draw shadows on the outer canvas. See [alignment and balance](alignment-and-balance.md). PNG alpha is the reliable way to preserve transparency and soft edge pixels without custom README CSS. A JPEG cannot retain alpha.

## Make the visible margins matter

Avoid a single uniform color or a barely perceptible vertical gradient as the default. Start with a dominant field and a clear secondary visual idea: color fields, diagonal ribbons, curved contours, a mesh lighting field, paper layers, an off-center abstract shape or a restrained pattern. Keep geometry mostly in the visible margins, not hidden behind the foreground. Give the backdrop its own rhythm without stealing attention from the UI.

| Approach | Visual language | Suitable contexts |
| --- | --- | --- |
| Layered ribbons | Diagonal or curved translucent panels, deliberate color progression and edge highlights | Product showcases, creative tools, striking GUI covers |
| Contours | Curved rings, topographic lines, signal arcs or lens-inspired geometry | Inspection, maps, networking, data and security |
| Studio light | Off-axis key light and a secondary color field; subtle edge or texture | Professional product presentation where detail matters |
| Mesh | Overlapping broad color fields, restrained gradient transitions and asymmetric geometry | Modern tools with softer brand language |
| Bare floating | Transparent canvas, dark external shadows, fine contrasting rim when necessary | Terminal art, richly colored UI, minimalist product pages |
| Custom editorial | Asymmetric graphic geometry drawn from product motifs, texture or illustration | A brand that does not fit the presets |

These are families of ideas. Customize angles, scale, shape vocabulary, spacing, light, palette and texture. A new logo on the same generic backdrop is not custom design. Try looking at just the background without the subject: does it communicate anything about the identity or desired feeling? If not, improve it or intentionally choose a clean floating composition instead.

## Shadow craft

A practical starting point for a medium-sized UI window is an ambient blur of around 3-5% of its shorter side, a downward offset of around 3-5%, and a smaller contact shadow with blur around 1%. These are optical starting points, not required metrics. Use more canvas margin than the estimated blur radius. Leave roughly three blur radii plus offset in the direction of the shadow, and inspect actual rendered alpha for hard cutoffs. The scene helper checks this conservatively.

Make a shadow dark enough to separate the image on a light background, but not so large or opaque that it looks like smoke. In dark mode black on near-black will be subtle: use a gentle light edge, a more contrasting stage or a theme variant instead of a giant colored glow. Vary offset with implied lighting. Strong directional light on the upper left suggests a shadow lower right. Preserve soft shadow pixels outside the rounded backdrop if the composition calls for them.

For an already framed image, recover an authorized raw capture when possible. Do not automatically put another colored frame around it. If only a finished reference is available, retain it or explain what cannot be improved without the raw source. Avoid stacking multiple browser-like or macOS-like window frames around unrelated Windows software.

## Composition checks

- At the real README width, the subject is immediately dominant and remains readable. Decorative margins should support rather than shrink it.
- The background has an intentional visual hierarchy, not multiple random blobs, gradients or harsh unrelated patterns.
- The source window is separated from its environment, with sufficient natural negative space. If floating, it is not cut off by an opaque image rectangle or a clipped shadow.
- Background, rim, lighting and icon family match the actual project and the stated feeling.
- The design is distinct at small thumbnail size but usable at full size; provide an original capture link for dense UI.
- There is no fake UI, altered data, misleading mockup, secret or private path. Synthetic concept illustrations are explicitly labeled.
- The whole page uses consistent motifs without applying the same backdrop everywhere. Secondary screenshots may be deliberately simpler than the hero.

## Implementation routes

- [Scene compositor](scene-compositor.md): configurable local Pillow renderer with multi-subject layouts, transparent margins, lights, shapes, textures and independent shadows.
- Pillow/ImageMagick or another trusted existing local image tool: equivalent custom compositions, preserving originals. Use only a tool that is actually installed.
- Standalone SVG: design the background and graphic geometry, use supported filters and generous viewBox margins, then rasterize locally if the result must composite a screenshot or if rendering differs. Avoid remote image references, CSS dependence, scripts, external fonts and broken paths.
- Image editor: place actual screenshot above separate backdrop and shadow layers. Export PNG with alpha. Do not save destructive edits over the original.

GitHub's README should embed the resulting asset, not pretend inline CSS is supported. See [visual references](visual-reference-studies.md) for what to learn from the comparison examples.
