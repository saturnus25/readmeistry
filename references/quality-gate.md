# Quality gate

## Blocking defects

- In showcase mode: missing actual opening artwork, distinct body artwork, meaningful visual expression in the Markdown body, or a failing structural visual check for that profile. An emoji-only README or a generic banner plus decorative ribbon does not pass. In a requested expressive screenshot showcase, a flat nearly uniform framing panel, clipped exterior shadows, double frames or generic reused scene geometry are visual blockers unless a clearly justified alternative is chosen. A deliberate transparent floating screenshot or a raw capture used for precision can be appropriate; do not enforce decorative backgrounds everywhere. Literal unrelated metaphors, misleading screenshots, or unsupported charts are blockers. Use the exceptions in SKILL.md only when applicable.

- Invented or materially misleading feature, command, package name, URL, version, security guarantee, license or screenshot.
- Installation path inconsistent with distribution, current release or target platform; missing essential prerequisite or permission.
- Destructive or privileged operation without an accurate warning; secret, private path or credential accidentally published.
- Broken primary download, setup link or essential local asset; placeholders remaining in published instructions.
- Unusable first example due to missing steps, undefined inputs or invalid syntax. If testing is not possible, do not claim testing; static validation may suffice when accurate.
- Unauthorized change of license, code, project scope or release status.

If a blocker cannot be corrected from evidence, remove the claim or stop short of calling the README ready and report what is missing.

## Editorial acceptance dimensions

Review each dimension as `pass`, `needs work` or `not assessed`, with concrete observations. There is no mandatory score or numeric threshold. An independent evaluator may use a documented ordinal rubric for controlled comparisons; the generating agent must not use a self-awarded number as evidence of beauty.

| Dimension | Evidence to examine |
| --- | --- |
| Accuracy | Traceable claims, correct commands, honest limits. |
| Identity | Brand-specific motifs, coherent visual language; no unrelated literal metaphors. |
| Asset craft | Useful art, readable evidence, intentional depth, honest diagrams. |
| Composition | Clear hierarchy, rhythm, meaningful opening and body for the profile. |
| Reader success | Accessible installation and first-use path. |
| Compatibility | Theme, narrow width, alt, safe assets, maintainability. |

## Additional creative blockers

- A design limited to a supplied preset despite a more appropriate feasible approach. The optional tools are not a ceiling.
- A preview that adds artistic effects absent from the published Markdown and assets.
- Unjustified screenshot placement or unreadable foreground: apply [alignment and balance](alignment-and-balance.md).
- Asset effects that obscure actual UI, critical labels or evidence; all-image page with no usable native equivalent.
- No meaningful evaluation of alternative focal compositions in a major Showcase redesign when rendering and production tools are available. Record an actual weakness and repair.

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
- [ ] Important screenshot stages have deliberate geometry/light or intentionally no backdrop; no accidental flat frames, cut-off shadows, double frames or fake UI. Ambient/contact shadows support the design without overwhelming it. Apply [alignment and balance](alignment-and-balance.md).
- [ ] Visual concept is not simply a recolored preset. The weakest visual was revised after inspection, and the actual review level was recorded.
- [ ] No blank sections, generic AI phrasing, decorative excess or template residue.
- [ ] No real secrets, absolute local paths, private references or personal data exposed.
- [ ] License and contribution links match actual files and policy.
- [ ] Diff checked; unrelated edits untouched; render and tests reported only if performed.

## Review output (not part of README)

State the files changed, key changes, checks executed, checks not executed, any evidence gaps, and unresolved blockers. When no change was requested, provide concrete findings ordered by severity. Do not present subjective style choices as factual bugs. If external network is unavailable, state that remote destinations remain unverified.

## Render and critique procedure

### Levels of verification

- **R3 GitHub:** actual rendered target README on GitHub (only if already available or publication explicitly authorized). Inspect both themes and narrow width when possible.
- **R2 local render:** render actual Markdown with available trusted GFM-compatible renderer and local assets, not a separate hand-designed HTML page that gives the Markdown credit for unavailable CSS. Browser screenshots or visual tool inspection at about 900 px content width and 360-430 px narrow width, light/dark. Note renderer differences.
- **R1 asset/static:** open real images where possible; review source, links, image dimensions, alt, layout and fallback. If no visual tools, clearly label static only. Do not claim R2/R3.

Prefer highest level available without installing tools, publishing or uploading private content. Inspect generated assets individually, not just filenames. Local preview styling may mimic GitHub defaults only; do not inject custom decoration unavailable on GitHub. Verify that native Markdown is still useful if external badges or images fail.

### Review passes

1. Three-second first impression: can I identify product, purpose, next action? Is it visually distinctive and brand-correct? Look away and describe one signature element.
2. Scroll pass: observe alternating text/visual blocks, density and meaningful hierarchy; identify one stretch of flat prose and revise if needed. For Showcase, confirm body contains a meaningful graphic, not only a divider.
3. Craft pass: examine assets at native and mobile scale. Look for clipped shadows, low contrast, pixelation, bad labels, excessive glow, inconsistent line weights, overlapping objects and awkward whitespace. Check real screenshots against originals.
4. Semantics pass: icons are meaningful; metaphors do not turn into unrelated imagery. Charts are sourced. Every essential claim/action exists as text. No misleading mockups.
5. Adversarial pass: imagine stripping the banner. Does the page still have visual personality? Imagine changing the product name: if the artwork still fits unchanged, revise. Imagine images disabled: is the README still readable and usable?

Record the weakest item, what changed, and the final verification level. Do not invent a numerical score or claim real user approval. The structural checker cannot inspect beauty, contrast, authenticity or actual rendering. If unavailable, say what was not checked rather than silently skipping the gate.

### Screenshot and backdrop stress test

Inspect the actual asset on white and a near-black page. Zoom out to the README display width and down to mobile; open the original for evidence details. Check separately: visible backdrop composition, alignment and margin pairs according to [alignment and balance](alignment-and-balance.md), subject readability, true exterior shadow, the outer alpha margin, dark-mode separation, cropping and file size. Is there a hard edge where a shadow meets the outer image boundary? Does the colored panel feel glued to the subject? Does the graphic still look distinctive if the title is covered? Compare a richer stage and a simpler floating treatment when the first design feels flat. Choose the most suitable version, not the version with the largest number of effects.

Record the observation and resulting edit, e.g. “Backdrop was a uniform slab; created offset shape fields and independent shadows, then checked both themes.” If the available source is already framed and raw capture cannot be retrieved, say so. If rendering is not possible, do not claim these observations were made.

### Review in three scales

**Thumbnail:** shrink the whole page and focal assets. Can you distinguish this project from another? Is there a dominant visual, a clear path for the eye, and appropriate quiet space? Does the main object float, sit or overlap intentionally? Are all assets same-shaped generic banners?

**Reading size:** inspect theme and narrow-width layout. Does the foreground stay legible? Are symbols meaningful? Do images clarify text? Is the body visually inviting, not a long default manual under a nice cover? Is the action immediately identifiable? Are shadows exterior, diffuse, not clipped, not too muddy? Does the background have discernible composition and enough room for the subject? Does any illustration look disconnected from the product?

**Native size:** check pixel quality, aliasing, awkward joins, text, masking, unwanted transparent edges, evidence integrity, labels, source data and file weights. Check actual hyperlinks and code. Contrast, hierarchy and aesthetics must not come at the cost of accuracy.

### Compare before choosing

Produce distinct thumbnails or prototypes for the main visual when the task is a full redesign. A comparison is meaningful only if the visual direction changes: e.g. a transparent floating window with off-panel depth versus a centered subject over an asymmetric geometric stage versus a more narrative multi-image arrangement. Recoloring a preset is not exploration. Pick the version that improves the project's recognizable identity and reader task. Keep the discarded drafts outside the delivered README. Do not seek user approval for every routine aesthetic decision unless requested.

### Common failure -> concrete repair

| Observation | Repair |
| --- | --- |
| Flat pastel or dark block surrounding screenshot | Compose independent color fields, geometry, light and negative space; or remove the stage and use transparent elevation |
| Shadow like a black rectangular border | Separate soft ambient from tighter contact, reduce opacity, increase blur and margin, check actual alpha |
| Single window appears to fall out of its backdrop | Apply [alignment and balance](alignment-and-balance.md); retain independent shadow. |
| Floating image looks pasted or cuts at background edge | Use a larger outer transparent canvas; put subject/shadow above independent background |
| Unreadable mini UI | Make subject larger, simplify stage, provide meaningful crop or full-size source, preserve native proportions |
| Technical text with a sprinkle of random emoji | Choose a semantic icon family, vary visual moments, add useful original art, rewrite for clear hierarchy |
| Generic AI gradient, blobs and badge soup | Use recognizable logo/domain motifs, intentional composition and a smaller useful badge set |
| Literal candy/flames/crowns from an adjective | Translate to visual properties, return to project-specific motifs |
| Everything is elaborate and busy | Reduce secondary detail, reserve contrast for primary subject, keep instructions simple |
| Repeated wide graphic with different label | Change scale, content and composition; remove art that does not clarify or delight |
| Beautiful HTML preview, plain GitHub README | Move visual effects into actual published assets and re-render the real Markdown |
| Diagram or chart claims more than evidence | Remove fabricated values, label conceptual content, use accurate source data or native explanation |

### Polish the last ten percent

Check the image at its actual reading size before adding complexity. Compare the candidate with the old asset at identical scale and on both themes. Make one change at a time when diagnosing a defect: move only the geometry, adjust only the shadow, tune only the color contrast, then compare. This avoids hiding a placement defect by changing the entire palette. Preserve what already works.

For a primary screenshot, compare a backdrop-only view, the foreground without effects and the composite. Look for an unexplained double edge, black shadow band, inconsistent corner radius, gaps that visually pull the window in one direction, or decorative details entirely hidden by the subject. Check that the backdrop is visually interesting where it remains visible. If the scene fails on a narrow screen, reduce competing elements or offer a native detail link rather than scaling the complete image into illegibility.

For the whole README, compare the section rhythm: a compact opening, native actionable text, meaningful body artwork, quiet technical sections and a clear ending. Stronger aesthetics can mean fewer elements, not more. Do not trade existing accurate instructions or verified project identity for a supposedly more stylish replacement.


### Independent factual and delivery pass

#### Pass 1: reader and evidence

Read the proposed README as a newcomer. Can the reader tell what it does, who needs it, how to obtain it and what success looks like? Trace claims to repository files, public release artifacts or explicit user-provided evidence. Inspect changed paths only as needed. Check prerequisites, executable names, shell syntax, working directory, defaults, required permissions, side effects, reversibility and limitations. Do not infer platform support from a language or framework. A dependency's capability is not necessarily implemented by the project.

#### Pass 2: visual/editorial review

Review the draft separately from the evidence pass. Write down its art direction, why the visual motif belongs to this project, and the next action. Assess the six acceptance dimensions independently. Find the weakest visual moment and improve it before finalizing. Compare the opening with two relevant patterns from the catalogue if feasible. Check light/dark, mobile, text hierarchy, alt text and accessibility. For screenshot geometry follow [alignment and balance](alignment-and-balance.md). Do not use subjective self-scoring as proof; state what was actually checked. Retain the project's voice, avoid generic slogan soup, and remove redundant features/badges without flattening the visual identity.

#### Pass 3: adversarial check

Look specifically for the most costly failure: fake download, unsafe installation, unsupported platform, outdated command, false security claim, invented feature, hidden user data, bad licensing or missing dependency. Then check smaller problems: dead links, anchors, untracked assets, clipping, duplicated sections and placeholders. Distinguish files present in the working tree from files that will actually ship. Check `git status --short` and `git diff -- README.md` when available. Do not stage or commit unless requested. Never let a lint pass override evidence or visual blockers.

#### Result format (outside the README)

- Files changed and purpose.
- Technical claims corrected or omitted, with evidence paths when useful.
- Art direction selected and why; render checks actually performed.
- Automated/static/runtime checks, with explicit distinction.
- Remaining unknowns, blockers, and any decision not given by the user.

For a review-only task, report findings ordered by severity and do not edit. For a concise maintenance request, scope all passes to the change and preserve the existing design. If a blocker remains, label the draft not ready; do not make it sound finished. Do not generate an elaborate scorecard unless useful or requested.
