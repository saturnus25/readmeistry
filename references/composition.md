# Composition: design a landing page within GitHub

## Design the hierarchy

Treat the first viewport as a cover: name, purpose, visual signature and action. Size the hero to fit rather than dominate; a logo is not automatically a full-width banner. If a product screenshot explains more than decorative art, make it the star. Use centered elements for short opening copy only; body paragraphs are easier to read left-aligned. Use a single accessible H1, even when a logo is included. Avoid putting the only title or command inside an image.

Choose one primary focal point per visual group. Use a secondary accent for evidence, actions or status; keep background tones quieter. Reuse 2-4 deliberate colors (more if the brand warrants), not arbitrary rainbow badges. Maintain contrast and do not encode status by color alone. Design with spacing inside the artwork; GitHub controls page margins, heading styles and text colors.

## Composition patterns, not templates

- **Product spotlight:** compact centered logo + purpose + download, then large framed real screenshot; a short icon-led overview and installation. Suitable for GUI tools.
- **Terminal-first:** distinctive compact wordmark, rendered terminal transcript of verified output, copyable quickstart and a useful workflow diagram. No invented commands or output.
- **Technical atlas:** small strong hero, evidence flow or component map, concise features, setup, deeper reference links. Good for scanners and infrastructure.
- **Gallery:** responsive sequential visual examples, each paired with a real caption. Use a simple two-column table only when mobile readability is acceptable.
- **Editorial rhythm:** alternate text, graphic, practical code block and short callout; avoid an identical table for every section.
- **Compact library:** precise API sample early, original small motif, compatibility and comparison only when warranted. A huge decorative hero can be counterproductive.

Vary the visual density rather than demanding a fixed number of elements. A clean whitespace break, custom pictogram row, meaningful alert, framed image, or diagram can create a pause. A plain list is fine for a small group of requirements; not every line needs a symbol. Keep navigation short, semantic and anchored. Use named anchors or verified generated heading IDs when icons change headings.

## Iconic rather than generic

Derive a visual grammar from the project's recognizable shapes: lens and signal for scanner; terminal glyphs and paths for CLI; windows and layers for desktop; nodes and connections for service. Pick a consistent stroke, corner radius, shape language and spacing in graphics. Emojis can complement this system; do not force emoji or color inside the logo itself. Custom icons are welcome as local SVG images, with text labels in Markdown. Keep decorative and functional marks distinct.

## Failure signals

The hero could be renamed and used for another tool; all sections have identical density; a screenshot is hidden despite being a major selling point; artwork and icons conflict with subject; the first actionable link is buried; giant image-only text is unreadable on mobile; badges imply nonexistent functionality; empty panels and generic illustrations fill space. Revise these defects rather than counting design devices.

## Depth and scene hierarchy

For each focal image, distinguish the outer canvas, stage, ambient shadow, contact shadow and foreground. A single foreground window defaults to horizontal and vertical alignment with the stage center and balanced margins. Make the backdrop asymmetrical if useful, independently of the foreground. An intentional editorial arrangement or a group of subjects can depart from centering with a clear visual reason; never overhang simply to expose a shadow. A transparent floating treatment is also valid. See [alignment and balance](alignment-and-balance.md). Design the visible perimeter with deliberate lighting and geometry; not every screenshot needs the same treatment. Check [backdrops and depth](backdrops-and-depth.md) and [studio examples](../examples/studio/README.md). Never rely on CSS styling in GitHub or flatten the full README into a poster.
