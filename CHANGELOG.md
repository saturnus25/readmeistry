# Changelog

## Unreleased

- Redesign the English and Spanish READMEs with a shared visual identity, localized desktop and narrow-width comparisons, and an editable screenshot composition.
- Document the optional graphics dependencies and include the root README artwork in the GitHub Actions asset audit.

## 1.6.2

- Fix TODO/FIXME detection, empty image sources and alt checks, and reject image-only stubs and tiny or duplicate focal artwork. Remove mechanical emoji requirements and expose explicit visual profiles.
- Centered scenes now auto-fit large screenshots with room for their existing shadow and outline; free layouts retain strict coordinates and clipping validation.
- Consolidate art direction, alignment and review guidance; remove mandatory aesthetic self-scores and session-specific instructional references. Preserve compatibility links and rename the sketch palette to `soft-editorial`, retaining the old alias.
- Specify Python 3.9 core and Python 3.10/3.13 graphics CI checks on Linux and Windows; track the optional Pillow pin in Dependabot.
- Preserve the original comparison sources, correct bilingual public-install wording, and prepare five paired agent trials. The agent runs and remote CI remain unexecuted during preparation.

## 1.6.1

- Rename the project and Codex skill identifier to Readmeistry (`readmeistry`). Update installation paths, invocation examples, metadata and visual branding.
- Replace the previous installed skill folder before installing this edition; the skill identifier has changed.
- No changes to the 1.6.0 design workflow or graphics tools.

## 1.6.0

- Center single screenshot subjects horizontally and vertically relative to their stage by default; keep an independent shadow and balanced backdrop margins. Preserve intentional free placement through an explicit scene layout mode.
- Align the primary instructions, reference library, quality gates, example scenes and artwork with the centered default. Document the compatibility change for earlier scene JSON.
- Expand review guidance for focal alignment, visible backdrop composition, body rhythm and reproducible design iteration.
- Add a `--report` geometry audit for actual fitted bounds, stage margins and center offsets; reject clipped outer outlines.
- Improve the structural visual checker to recognize reference-style Markdown images and multi-line HTML images, and ignore image examples in inline code.
- Add regression tests for default centering, explicit free placement, stage geometry, outline clipping and image reference parsing.

## 1.5.0

- Replace the long entry point with a progressive-disclosure router; preserve the detailed workflow in references.
- Expand creative freedom through an open visual grammar, medium selection, page composition, motion and accessibility guides, and independent creative review.
- Add a hybrid SVG packaging and inspection helper, plus a two-theme raster contact sheet. Both preserve source files and refuse overwrites.
- Add Atelier: three editable vector compositions and a visual grammar diagram, using original synthetic fixtures.
- Add tool regression tests and creative behavior scenarios. Actual Codex behavior evaluation remains separate from unit tests.

## 1.4.0

- Treat screenshots as independent foreground subjects, not decorations inside flat frames.
- Add custom scene composition: radial lighting, geometry, patterns, optional texture, independent contact and ambient shadows, transparent margins and multi-subject layouts.
- Expand the quick framing helper with new backdrop families, palette control and shadow modes. Preserve original sources and reject clipped shadows.
- Add five reproducible studio compositions, synthetic source fixtures, deep art direction and scene references, and a reference study of the supplied Claude Code, EZCatch and Lip Gloss comparisons.
- Strengthen visual review and quality gates for flatness, generic preset reuse, silhouette, subject legibility and light/dark separation.
- Add automated scene geometry, preservation, validation and alpha tests. The Codex behavior evaluation remains a separate activity.

## 1.3.0

- Interpret aesthetic metaphors as feelings, not literal motifs; preserve project identity.
- Replace mandatory heading emoji quotas with semantic iconography and independent visual review.
- Require meaningful body artwork, not just decorative ribbons.
- Add composition, asset workshop, screenshot treatment, data visualization and render review guides.
- Add optional local screenshot framing and evidence-driven CSV chart tools.
- Add Traceglass concept fixture and new regression cases.

## 1.2.0

- Mandatory emoji-led major headings and icon-led body content in Showcase.
- Structural checks reject sparse iconography, repeated heading icons and plain bodies even when artwork is present.
- Added iconography reference with practical patterns and regression tests.

## 1.1.0

- Showcase mode is mandatory for full README generation unless explicitly excepted.
- Added a deterministic SVG generator, required structural visual gate and regression tests.
- Added complete visual production instructions and an actual synthetic showcase example.
- Distinguished observable visual deliverables from subjective design quality.


## 1.0.0 (prepared, not published)

- Expanded the visual design system with expressive and showcase profiles, palette and motif selection, theme and accessibility checks.
- Added independent evidence, visual and adversarial reviews, with a stricter editorial rubric.
- Extended the reference catalogue and agent regression scenarios.
- Reworked the offline README validator with approximate anchors, HTML checks, reference links, multiple input files, JSON and strict mode.
- Added automated validator tests, synthetic examples, public documentation, contribution guidelines and a least-privilege CI workflow.

Earlier local editions are not public releases.
