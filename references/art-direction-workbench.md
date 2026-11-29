# Art direction workbench: design a product, not a document with stickers

Use this guide for a new README or substantial visual redesign. Read the actual product assets before selecting a direction. The purpose is to make the README enjoyable, expressive, recognizable and legible, not to maximize a count of colors, graphic files, emojis or visual effects. No palette or recipe below is a mandatory house style.

## 1. Translate the brief into design decisions

Record a compact working brief privately; do not make the user fill in a form for routine design choices:

| Decision | Question to resolve |
| --- | --- |
| Product truth | What does the actual software do, and what must not be implied? |
| Audience | Who is deciding whether to install, use, contribute or trust it? |
| Desired feeling | Which visual qualities did the user request: sweet, iconic, lively, polished, powerful, calm? |
| Existing identity | Which logo, UI palette, typography, shapes and recurring motifs should survive? |
| Signature | What will be memorable after one glance? A silhouette, material, graphic metaphor, layout or visual rhythm? |
| First action | What should the reader do next, and where does the action appear? |
| Focal images | Which existing images prove or explain the product? What new assets could make it clearer? |
| Constraints | GitHub rendering, light/dark, mobile, text, permissions, runtime, privacy and asset budget. |

Translate adjectives into *properties*, never arbitrary subject matter. Sweet can be soft contrast, warm accents, pleasant spacing, expressive color and delightful details; it is not a request for food. Iconic means a distinctive identity, not necessarily a giant logo. Professional means intentional, truthful, readable and well finished; it does not mean visually sterile. Minimal does not mean no art, and a technical subject does not require muted color.

## 2. Explore alternatives before committing

For a full redesign, consider at least two genuinely different compositions, not merely two colorways. For example:

- A compact mark and expressive hero followed by a real app capture on a layered backdrop.
- A floating product screenshot as the hero, a small wordmark, and an evidence-led infographic in the body.
- A terminal-led cover with a distinct type treatment and a technical motif in the margins.
- An asymmetric arrangement of a small visual next to an explanatory block, then a larger sequential workflow.

Choose based on project identity, first-use clarity and visual effect. Do not copy a reference image literally, alter logos just for novelty, or treat a prebuilt generator as the final aesthetic answer. If initial variants feel interchangeable between unrelated projects, design a better concept rather than renaming the same asset.

## 3. Compose as a sequence of visual beats

Imagine a narrow editorial page rather than a free-layout website. GitHub owns the main typography and margins. Put extra design into safe standalone graphics and use native Markdown for editable content. Think in beats:

1. Arrival: clear name, concise promise, distinctive visual moment, one primary action.
2. Recognition: an actual screenshot, short verified example, useful diagram or focal feature.
3. Orientation: a compact set of icon-led concepts, choices or capabilities.
4. First success: instructions that remain copyable, readable and technically complete.
5. Discovery: detail, evidence, comparisons, diagrams, secondary tools and links as justified.
6. Closure: relevant links, license and contribution or support information.

This is not a required section order. Installation-first may be better for a CLI. A showcase app may benefit from a screenshot first. Long command sequences deserve room. Use native formatting, typographic symbols, icon-led lists, purposeful emphasis and pictograms to vary rhythm. A README that becomes a wall of equally weighted headings or tables after the hero is unfinished.

## 4. Visual language: color, form, material and motion

- Palette roles: choose base, dominant brand color, accent, neutral and semantic colors only as needed. Derive a darker/lighter family from brand tones, not unrelated colors from a default template. Status colors have meaning; do not confuse decorative green with a passed security check.
- Shape language: a scanner can suggest lenses, beams, layered evidence cards or trace lines; a terminal tool can use grid, cursor and pane geometry; a package manager can use containers, paths and modular blocks. Avoid obvious clichés if the product already has a stronger motif.
- Material: translucent color fields, soft shadows, translucent layers, crisp outlines, subtle grain, light beams, paper-like panels, or abstract geometric surfaces can add finish. Select the properties that suit the identity; not all at once.
- Type in assets: use an available readable font, deliberate type scale, spacing and contrast. Native Markdown carries essential text and real commands. Do not manufacture a pixelated poster of the entire README.
- Symbols: use actual meaningful emoji, consistent pictograms or editorial glyphs, not an arbitrary sparkle on every line. A colorful README can still be serious. Do not make icons carry indispensable information without text.
- Motion: a real short demonstration can clarify interaction; animation purely for novelty can distract and inflate the repo. Use a static alternative and caption; avoid flashing and auto-looping motion as essential evidence.

## 5. Design each important visual as a scene

Read [backdrop design](backdrops-and-depth.md), [screenshots](screenshots.md) and [scene compositor](scene-compositor.md). Treat the screenshot and its environment as separate layers. Look at the actual image, not only its filename. For a focal screenshot, choose a composed backdrop or a deliberate transparent treatment; an unmodified flat rectangle is not a finished presentation unless functional constraints justify it. Design what is visible around the subject, preserve UI content and let the subject cast a soft external shadow. No arbitrary border attached to the screenshot counts as depth.

A standalone asset can have a background smaller than the canvas. Keep a single screenshot centered inside that backdrop by default; preserve transparent space for the shadow. An overlap is an exception that requires a visible compositional reason. For a transparent layout on GitHub, a dark shadow may nearly disappear in dark mode; a subtle contour or theme-specific version can help. Inspect both themes rather than substituting a bright halo for a shadow. Never reduce capture readability to make the background more elaborate.

## 6. Asset freedom, not a catalog of mandatory objects

Create a custom diagram, vector emblem, graphic header, annotated workflow, layered screenshot, evidence-backed plot, illustration, icon family, visual comparison, release download badge, animated example, or decorative accent if it helps. Use trusted available vector/raster tools and code. Combine techniques when appropriate, but don't treat the list as a quota. Use custom local art instead of stock icons or remote services when the project identity benefits. Real screenshots or generated artwork can coexist; label conceptual art and do not invent UI or data.

## 7. Revise like an independent reviewer

Read [render review](render-review.md) and [quality gate](quality-gate.md). Look at the result at realistic scale. Name the least convincing visual, then make one material change to improve it. Ask whether the page feels designed rather than assembled from documentation boilerplate. If the best result is still visually flat or generic, do not claim the design succeeded merely because tests pass. Document limitations where a visual tool, capture or evidence is missing. Keep genuine strengths from the original README instead of replacing all assets unnecessarily.
