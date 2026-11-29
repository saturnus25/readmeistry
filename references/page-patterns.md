# The whole page is a composition

GitHub README layout is document flow, not a website builder. Use that constraint deliberately. A hero cannot rescue a monotonous body. The project and reader's task determine the narrative, not a universal skeleton.

## Page architectures to adapt

| Architecture | Useful for | Characteristic rhythm |
| --- | --- | --- |
| Product reveal | Desktop/mobile app, end-user tool | Logo and purpose, striking real UI, download, first success, capabilities, detail |
| Live demo first | CLI, terminal UI, editor extension | Purpose, useful command, captured behavior, quickstart, examples, compatibility |
| Concept-first | Library or framework | Problem, tiny working example, visual explanation, integration, APIs/docs |
| Evidence first | Scanner, analysis or security tool | What is measured, real result, limits, workflow, technical methods, safe use |
| Portfolio | Creative toolkit or theme collection | Signature motif, curated gallery, individual examples, usage, customization |
| System map | Infrastructure or multi-component project | Purpose, clear system diagram, deployment, operational steps, configuration |
| Editorial longform | Research, specification or educational repo | Abstract and key result, selected figure, method, reproducibility, references |
| Compact utility | Single-function project | Concise hero or wordmark, direct example, install, important caveat |

These are narrative patterns, not layout templates. Blend patterns when useful. Put a meaningful visual before or near the step it clarifies, not at arbitrary intervals. Leave code and links in native Markdown.

## A library of visual moments

- Opening with existing logo and native title, then a short promise and actual download/docs links. Optional local graphical CTA with descriptive alt text. No fictional status or release badges.
- Full-width real screenshot floating over a distinctive backdrop; a transparent shadow on the surrounding page; a paired image with focused detail and an optional full-size link.
- Two or three feature blocks with distinct semantic icons and short outcomes, a native table when relationships matter, or alternating short paragraphs and visuals. Avoid four equally sized generic marketing cards with invented labels.
- A custom path/diagram that tells the mechanism in 2-5 stages, with native explanation for critical meaning. An actual benchmark plot with method and data source.
- A screenshot storyboard for first use or comparison; no more than the number of frames required to understand the task. Same scale where comparison requires it.
- A narrow decorative divider only when it creates a real transition. A distinctive section label can be a symbol or a custom small pictogram; don't stamp the same icon everywhere.
- A compact technical area with plain, readable code, clear conditions, examples, and optionally collapsible secondary details (a default suggestion, not a requirement). Installation should not require hunting through a gallery.
- A calm ending with links, contribution/license facts and optional small brand motif, not a generic motivational slogan.

## Layout mechanics that survive

Use native headings, paragraphs, lists, tables, code, alerts, and details. Center only selected visual groupings. HTML `img` with width and alt, `p align="center"`, native links and `picture` are useful where supported; test on the target renderer. Don't depend on CSS flex/grid, absolute positioning, JavaScript, custom fonts, or inline styles in the README. Avoid giant layout tables and dense cards that cause mobile horizontal scrolling. Create complex graphic composition within a single standalone image and keep essential labels in native text. A multi-column visual can be an editorial image, not a fake responsive layout.

## Rhythm and density review

Look at a scaled-down entire page. Identify the main focus, the next useful action and two or more moments of different visual density when length warrants it. If all sections look identical, change the ordering, use a well-placed real visual, simplify a table, or combine related sections. If every screen is saturated with art, cut decoration and restore readable space. The reader should understand what this project does and how to start without reading everything.

Icons, colors and images are tools, not evidence of quality. Do not enforce the same counts, exact heading set, hero width, palette or number of sections on every project. See [visual grammar](visual-grammar.md) and [creative review](creative-review.md).
