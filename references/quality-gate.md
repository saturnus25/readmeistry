# Quality gate

## Blockers (fail regardless of score)

- In showcase mode: missing actual opening artwork, distinct body artwork, meaningful visual expression in the Markdown body, or a failing structural visual check. An emoji-only README or a generic banner plus decorative ribbon does not pass. In a requested expressive screenshot showcase, a flat nearly uniform framing panel, clipped exterior shadows, double frames or generic reused scene geometry are visual blockers unless a clearly justified alternative is chosen. A deliberate transparent floating screenshot or a raw capture used for precision can be appropriate; do not enforce decorative backgrounds everywhere. Literal unrelated metaphors, misleading screenshots, or unsupported charts are blockers. Use the exceptions in SKILL.md only when applicable.

- Invented or materially misleading feature, command, package name, URL, version, security guarantee, license or screenshot.
- Installation path inconsistent with distribution, current release or target platform; missing essential prerequisite or permission.
- Destructive or privileged operation without an accurate warning; secret, private path or credential accidentally published.
- Broken primary download, setup link or essential local asset; placeholders remaining in published instructions.
- Unusable first example due to missing steps, undefined inputs or invalid syntax. If testing is not possible, do not claim testing; static validation may suffice when accurate.
- Unauthorized change of license, code, project scope or release status.

If a blocker cannot be corrected from evidence, remove the claim or stop short of calling the README ready and report what is missing.

## Rubric (editorial heuristic; independent visual review required)

| Dimension | Max | Full credit |
| --- | ---: | --- |
| Accuracy and evidence | 25 | All claims traceable, version/branch separated, limits honest |
| Identity and art direction | 20 | Brand-specific motif, coherent color and icon language, no literal unrelated metaphors |
| Asset craft | 20 | Useful original or curated graphics, bespoke visible backdrop or intentional floating treatment, unclipped depth, polished real screenshots where appropriate, accurate diagrams/data |
| Composition and rhythm | 15 | Distinct focal points, balanced density, recognizable opening, meaningful body visuals |
| Clarity and first-use success | 10 | Correct requirements, commands and examples, readable prose |
| Compatibility, accessibility and maintenance | 10 | Legible themes/mobile, text alternatives, safe local assets and links |

Score only from observed evidence and rendered output where possible. Target 90/100, with at least 48/55 across the three design dimensions and zero blockers. No self-score substitutes for actual visual inspection. A structurally passing but generic page fails. If render unavailable report R1 static rather than assigning a conclusive visual score. No fixed count of emojis or graphics establishes beauty.

## Additional creative blockers

- A design limited to a supplied preset despite a more appropriate feasible approach. The optional tools are not a ceiling.
- A preview that adds artistic effects absent from the published Markdown and assets.
- A single window unintentionally off-center, tilted, protruding from its stage, or made smaller merely to advertise background effects. No penalty for a deliberate, justified editorial exception or a raw capture; judge the foreground separately from its shadow.
- Asset effects that obscure actual UI, critical labels or evidence; all-image page with no usable native equivalent.
- No meaningful evaluation of alternative focal compositions in a major Showcase redesign when rendering and production tools are available. Record an actual weakness and repair, not a self-score.

## Final checklist

- [ ] Scope, audience, name and language match the project.
- [ ] One H1; headings logically ordered; first actionable link or command near top.
- [ ] No fabricated claims or future features shown as available.
- [ ] Release artifacts, compatibility and minimum versions verified or qualified.
- [ ] Commands match the real CLI and intended shell, with correct quoting and order.
- [ ] Required dependencies, permissions, environment and starting directory stated as needed.
- [ ] A minimal working example describes expected success; static vs runtime checks recorded honestly.
- [ ] Risk, data, rollback, limitations and optional dependencies documented where relevant.
- [ ] All important links and local images exist; anchors and filename casing checked.
- [ ] Badges are justified and linked; none imply unsupported status.
- [ ] First screen has recognizable art direction; emojis and symbols are coherent, colors intentional, and visual devices survive GitHub rendering.
- [ ] No custom CSS/JS required by the actual README. Check both themes and narrow widths, or report if rendering was not tested.
- [ ] Images real or clearly labeled synthetic, legible, appropriately sized, with meaningful alt text.
- [ ] Important screenshot stages have deliberate geometry/light or intentionally no backdrop; no accidental flat frames, cut-off shadows, double frames or fake UI. Ambient/contact shadows support the design without overwhelming it. A single foreground is centered on the actual stage by default, not on the visible alpha footprint of its shadow.
- [ ] Visual concept is not simply a recolored preset. The weakest visual was revised after inspection, and the actual review level was recorded.
- [ ] No blank sections, generic AI phrasing, decorative excess or template residue.
- [ ] No real secrets, absolute local paths, private references or personal data exposed.
- [ ] License and contribution links match actual files and policy.
- [ ] Diff checked; unrelated edits untouched; render and tests reported only if performed.

## Review output (not part of README)

State the files changed, key changes, checks executed, checks not executed, any evidence gaps, and unresolved blockers. When no change was requested, provide concrete findings ordered by severity. Do not present subjective style choices as factual bugs. If external network is unavailable, state that remote destinations remain unverified.
