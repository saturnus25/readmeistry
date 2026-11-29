# Production playbook: choose the medium, then make it

The skill is not a closed graphics application. Select tools based on the output rather than asking whether a supplied helper implements the desired design.

| Intent | Strong first choice | Alternative |
| --- | --- | --- |
| Logo-adjacent hero or brand motif | Hand-authored SVG, custom vector geometry | Raster illustration with transparent canvas |
| Real app screenshots | Pillow or scene compositor, preserve original pixels | SVG stage with embedded raster, export PNG if renderer compatibility demands |
| Complex curved shapes, masks and layered objects | SVG path/clipPath/mask/gradient/filter | Vector editor or a custom renderer |
| Interface comparison | Matched real screenshots, aligned framing | Annotated detail crop plus untouched original |
| Architecture, flow, evidence map | Custom vector diagram, Mermaid where appropriate | Simple native text with a complementary graphic |
| Performance or distribution | Reproducible plot from actual source data | Native table when exact numbers matter |
| Demonstration | Recorded real workflow, edited responsibly | Sequential screenshot storyboard or short annotated image |
| Abstract, tactile or illustrated art | Available local drawing/image generation tools | Procedural vector/raster composition |
| Symbols and UI-style ornaments | Original small SVG icons, existing licensed brand icons | Relevant emoji and typographic symbols |
| Native action affordance | Actual Markdown link, factual badge | Local SVG badge image wrapped in native link |

## SVG as an open-ended canvas

Use a well-defined viewBox, transparent or intentional background, and explicit color roles. Compose arbitrary shapes from rect/circle/ellipse/path/polygon, groups and transforms. Define reusable gradients, patterns, clips, masks, and filters in defs. Keep ids unique. Use one directional gradient per surface where meaningful, radial lights for atmosphere, broad soft black shadow for depth, a subtle stroke for edge. Expand filter bounds; explicitly test whether outer edges clip. For a complex foreground, group the subject and shadow as different layers. Avoid filters on evidence-bearing pixels if they blur content. Use explicit presentation attributes for portability; no scripts, foreignObject, remote CSS or network-loaded dependencies. Rasterize unsupported or unreliable effects.

Example design exercise: draw a soft asymmetric color field from a curved path and radial light, cut it to a backdrop shape, then center an independent screenshot on both axes inside the shape, with its own shadow extending beyond it as appropriate. Draw a thin motif behind the screenshot, not on it. Export as PNG or a self-contained SVG. This is a starting idea; use a different geometry for the next project.

To embed a local screenshot in an SVG without requiring a network or sibling URL at render time, author the source with a relative image href, then use `asset_lab.py pack`. See [asset lab](asset-lab.md). Keep raster source intact and label synthetic fixtures. For artwork requiring fonts, CSS or filters that fail in image context, export a static image. Do not claim all SVG features are guaranteed by GitHub.

## Raster craft

Use original captures, never a redraw of application output unless explicitly labeled conceptual. Work in RGBA, source at native resolution, proper resampling on resize, background separate from foreground, a centered single subject by default, shadow mask from actual silhouette, blur and offsets in pixel units, enough canvas for the 3-sigma tail, clear negative space. Use local palette sampling and custom shapes if appropriate. Resize for legibility rather than expanding into huge image dimensions. Export PNG for transparency/text, WebP or JPEG for photo-heavy opaque art if supported by your target, with inspected quality. No unrequested invasive edits or private information exposure.

When a user's supplied reference is an example of composition, borrow layout techniques and not its logo, screenshot, brand or pixels. An asset may be a single composition, paired canvases, a small diagram in a table, a transparent floating object, or a full-width illustration. Use reference imagery only with authorization and compatible rights. Do not hard-code motifs from the skill's gallery into unrelated projects.

## Build sequence

1. Collect authorized source assets and real data. Inspect their dimensions, sharpness, transparency, visual identity and rights. Decide what is evidence and what is decorative.
2. Sketch alternate compositions using a low-resolution drawing, SVG or small prototype. Choose focal priority, accent placement, typography, negative space and image ratios. Pick a visual story rather than a template.
3. Implement the best composition and any necessary body visuals. Author source files for complex diagrams, chart data and reusable templates in the target docs asset tree, not the installed skill directory.
4. Export separate light/dark variants if necessary. Check at rendered widths, not merely full-size. Compare using a local browser or contact sheet. Fix artifacts, clutter, excessive texture or illegible labels. If a graphic only looks good at 100%, redesign or add a full-size link.
5. Integrate with native Markdown. Keep real H1, actual action links, installation and caveats available outside images. Place visuals where they explain the text. Recheck the whole page's pace and test every local path.
6. Document provenance, any transformations, generation command and limitations. Keep original assets when needed; avoid publishing redundant drafts or heavyweight intermediates.

The official GitHub [markup pipeline](https://github.com/github/markup) and [diagram documentation](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) describe the rendering environment. The local tools and preview are approximations, not the production GitHub renderer.
