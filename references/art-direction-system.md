> The mandatory showcase contract in [SKILL.md](../SKILL.md) takes precedence. See [visual production](visual-production.md).

# Art direction system

## Design contract

Before drafting, identify the audience, intended emotional response, project-specific motif, main action, palette (primary, secondary, neutral), icon family, visual sequence and asset budget. Keep this brief outside the published README. If the project already has a brand, use its actual colors and forms. If no brand exists, invent an original decorative identity, not a fictional product logo or screenshot. Ask only if an irreversible brand decision is needed. New documentation-only assets are in scope by default for a full README or redesign unless the user forbids them.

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

- **Expressive:** a recognizable opening composition, coherent palette, intentional symbols, at least two complementary visual techniques and a body that still feels designed. For short projects one excellent composition can satisfy this without extra artwork.
- **Showcase (default for new READMEs and full rewrites):** design a signature motif, strong visual opening, two or three distinct moments of visual delight, and a consistent closing. Use original assets if appropriate. Prioritize a memorable reading experience over raw ornament count.
- **Restrained:** use when existing branding, explicit instructions, audience or very small scope demand it. Do not equate professional with colorless.
- **Documentation-only:** if asset creation is out of scope, use meaningful symbols, clean composition, Markdown and existing artwork. Report the constraint rather than faking colors with unsupported HTML.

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

Use WCAG contrast guidance as a target: 4.5:1 for normal text and 3:1 for large text; meaningful graphical elements should be distinguishable. Use alt text for informative visuals, empty alt for purely decorative images, and readable link text for linked badges. Check both light/dark and narrow width (around 375 CSS pixels), no horizontal scrolling except code/table content that genuinely needs it. Render the real Markdown if authorized and possible, not a custom website substituting for it. Inspect the first screen at roughly 1280x800 as a heuristic. Check the fallback asset separately. If a render is unavailable say so.

## Compare before passing

Imagine the project with its name removed. If the opening could be pasted into any unrelated repo unchanged, revise its motif or composition. If removing all decoration reveals that the reader cannot install or use it, fix the content first. If two plausible layouts exist, choose the one with better first-use clarity and stronger project identity. Do not demand needless variants from the user. Never score taste by counting emoji or badges.

References: [GitHub formatting](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax), [WCAG contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [GitHub markup](https://github.com/github/markup).

Treat feeling words as visual properties, not depicted objects. See [brief translation](brief-translation.md). The palettes are examples, not a finite list of allowed styles.
