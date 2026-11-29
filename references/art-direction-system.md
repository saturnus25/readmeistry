# Art direction system

## Design contract

Before drafting, identify the audience, intended emotional response, project-specific motif, main action, palette (primary, secondary, neutral), icon family, visual sequence and asset budget. Keep this brief outside the published README. If the project already has a brand, use its actual colors and forms. If no brand exists, invent an original decorative identity, not a fictional product logo or screenshot. Ask only if an irreversible brand decision is needed. New documentation-only assets are in scope by default for a full README or redesign unless the user forbids them.

## Working brief: translate the brief into design decisions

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

## Explore alternatives before committing

For a full redesign, consider at least two genuinely different compositions, not merely two colorways. For example:

- A compact mark and expressive hero followed by a real app capture on a layered backdrop.
- A floating product screenshot as the hero, a small wordmark, and an evidence-led infographic in the body.
- A terminal-led cover with a distinct type treatment and a technical motif in the margins.
- An asymmetric arrangement of a small visual next to an explanatory block, then a larger sequential workflow.

Choose based on project identity, first-use clarity and visual effect. Do not copy a reference image literally, alter logos just for novelty, or treat a prebuilt generator as the final aesthetic answer. If initial variants feel interchangeable between unrelated projects, design a better concept rather than renaming the same asset.

## Compose as a sequence of visual beats

Imagine a narrow editorial page rather than a free-layout website. GitHub owns the main typography and margins. Put extra design into safe standalone graphics and use native Markdown for editable content. Think in beats:

1. Arrival: clear name, concise promise, distinctive visual moment, one primary action.
2. Recognition: an actual screenshot, short verified example, useful diagram or focal feature.
3. Orientation: a compact set of icon-led concepts, choices or capabilities.
4. First success: instructions that remain copyable, readable and technically complete.
5. Discovery: detail, evidence, comparisons, diagrams, secondary tools and links as justified.
6. Closure: relevant links, license and contribution or support information.

This is not a required section order. Installation-first may be better for a CLI. A showcase app may benefit from a screenshot first. Long command sequences deserve room. Use native formatting, typographic symbols, icon-led lists, purposeful emphasis and pictograms to vary rhythm. A README that becomes a wall of equally weighted headings or tables after the hero is unfinished.

## Visual language: color, form, material and motion

- Palette roles: choose base, dominant brand color, accent, neutral and semantic colors only as needed. Derive a darker/lighter family from brand tones, not unrelated colors from a default template. Status colors have meaning; do not confuse decorative green with a passed security check.
- Shape language: a scanner can suggest lenses, beams, layered evidence cards or trace lines; a terminal tool can use grid, cursor and pane geometry; a package manager can use containers, paths and modular blocks. Avoid obvious clichés if the product already has a stronger motif.
- Material: translucent color fields, soft shadows, translucent layers, crisp outlines, subtle grain, light beams, paper-like panels, or abstract geometric surfaces can add finish. Select the properties that suit the identity; not all at once.
- Type in assets: use an available readable font, deliberate type scale, spacing and contrast. Native Markdown carries essential text and real commands. Do not manufacture a pixelated poster of the entire README.
- Symbols: use actual meaningful emoji, consistent pictograms or editorial glyphs, not an arbitrary sparkle on every line. A colorful README can still be serious. Do not make icons carry indispensable information without text.
- Motion: a real short demonstration can clarify interaction; animation purely for novelty can distract and inflate the repo. Use a static alternative and caption; avoid flashing and auto-looping motion as essential evidence.

## Choose a visual language, not a generic template

| Direction | Appropriate use | Color example | Signature motif |
| --- | --- | --- | --- |
| Soft editorial | Creative tools, approachable utilities | Lavender #A78BFA, rose #FB7185, deep ink #241D38 | Layered ribbons, soft geometric marks |
| Precision instrument | CLI, infrastructure, low-level libraries | Cyan #22D3EE, slate #172554, white | Grid, terminal glyph, fine rules |
| Industrial | Build tools, system utilities | Amber #F59E0B, graphite #20252E | Diagonal cuts, modular blocks |
| Botanical | Sustainability or calm productivity | Mint #34D399, evergreen #064E3B | Organic curves, layered leaves |
| Product studio | Desktop and web applications | Actual brand accent and neutral surfaces | Real screenshot, product wordmark |
| Security lab | Auditors and defensive tools | Teal #2DD4BF, slate #0F172A, amber reserved for risks | Scan lines, signal and trace motifs |
| Academic / formal | Research, specifications, regulated environments | Navy #1E3A8A, neutral ink | Small typographic mark and clean hierarchy |

These colors are illustrative accents, not validated text/background pairs. Test actual contrast. Never force a soft editorial aesthetic onto a project that needs a different character. Expressive means thoughtful, not necessarily saturated.

## Visual intensity and selection

[SKILL.md](../SKILL.md) owns the profile definitions and their defaults. The following examples explain how to apply them.

For Showcase, compare genuinely different opening concepts and create meaningful visuals through the body. Expressive can use one excellent composition and thoughtful native typography for a small project. Restrained does not mean visually sterile, and Documentation-only is not an excuse to fake artwork. The project and brief decide which techniques to use; there is no compulsory emoji, badge or accent count.

## Techniques: choose what actually earns its space

| Technique | Purpose | GitHub implementation | Failure mode |
| --- | --- | --- | --- |
| Wordmark and hero | Recognition and tone | Local SVG/PNG plus real H1 | Giant banner repeats title and hides setup |
| Useful badge strip | Quick facts and destinations | Linked local SVG or genuine dynamic badges | Fake status, trackers, unreadable labels |
| Symbol-led headings | Scannable section roles | Unicode or GitHub emoji | Every sentence gets an emoji |
| Visual rhythm | Change of pace | Short paragraphs, tables, code, rule, screenshot | Identical dense cards everywhere |
| Theme-adaptive art | Contrast and polish | `picture` with dark/light source and fallback | Missing fallback, unreadable transparent logo |
| Screenshot framing | Evidence of actual interface | Real screenshot with meaningful alt and caption | Fabricated interface or private info |
| Compact diagram | Clarify workflow | Mermaid where supported or static SVG with text fallback | Decorative workflow with no useful information |
| Editorial closing | Clear next action | Short links or restrained motif | Empty slogan and social badges |

Use a small deliberate palette; do not make every badge a different unrelated color. Reserve danger colors for real warnings unless the brand itself is red, then use additional text/symbols to distinguish warnings. Do not rely on emoji rendering identically across platforms. Avoid repeated centered paragraphs after the hero. Avoid wide layout tables solely for decoration; mobile readers need a linear sequence.

## Asset production

Use original geometry and system fonts in standalone SVG with viewBox, no scripts, external resources, CSS imports, foreignObject, data collection, animation tricks or embedded credentials. Prefer relative paths and stable descriptive filenames under the repo's existing docs/assets directory. Use a single theme-neutral asset if it works in both themes; otherwise create a matching pair with fallback. SVG text may render with different fonts; use safe fallbacks and enough padding. Essential content must remain in real Markdown. Avoid rasterizing text, except for decorative wordmarks. Do not reproduce an upstream logo or mascot without authorization. Optimize asset size; aim for <100 KB per decorative SVG, and review images above 500 KB. Budgets are heuristics, not quality scores.

## Accessibility and visual acceptance

Use WCAG contrast guidance as a target: 4.5:1 for normal text and 3:1 for large text; meaningful graphical elements should be distinguishable. Use alt text for informative visuals. Purely decorative HTML images can use `alt=""` with `role="presentation"` or `aria-hidden="true"` when supported; the checker warns about unmarked empty alt text for review. Use readable link text for linked badges. Check both light/dark and narrow width (around 375 CSS pixels), no horizontal scrolling except code/table content that genuinely needs it. Render the real Markdown if authorized and possible, not a custom website substituting for it. Inspect the first screen at roughly 1280x800 as a heuristic. Check the fallback asset separately. If a render is unavailable say so.

## Review

Use the canonical [review and acceptance guide](quality-gate.md), and the [production playbook](production-playbook.md) for medium selection. See [alignment and balance](alignment-and-balance.md) for screenshot geometry, not a house style.

References: [GitHub formatting](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax), [WCAG contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [GitHub markup](https://github.com/github/markup).

Treat feeling words as visual properties, not depicted objects. See [brief translation](brief-translation.md). The palettes are examples, not a finite list of allowed styles.
