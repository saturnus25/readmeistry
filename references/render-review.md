# Visual review: look at the result, not only the source

## Levels of verification

- **R3 GitHub:** actual rendered target README on GitHub (only if already available or publication explicitly authorized). Inspect both themes and narrow width when possible.
- **R2 local render:** render actual Markdown with available trusted GFM-compatible renderer and local assets, not a separate hand-designed HTML page that gives the Markdown credit for unavailable CSS. Browser screenshots or visual tool inspection at about 900 px content width and 360-430 px narrow width, light/dark. Note renderer differences.
- **R1 asset/static:** open real images where possible; review source, links, image dimensions, alt, layout and fallback. If no visual tools, clearly label static only. Do not claim R2/R3.

Prefer highest level available without installing tools, publishing or uploading private content. Inspect generated assets individually, not just filenames. Local preview styling may mimic GitHub defaults only; do not inject custom decoration unavailable on GitHub. Verify that native Markdown is still useful if external badges or images fail.

## Review passes

1. Three-second first impression: can I identify product, purpose, next action? Is it visually distinctive and brand-correct? Look away and describe one signature element.
2. Scroll pass: observe alternating text/visual blocks, density and meaningful hierarchy; identify one stretch of flat prose and revise if needed. Confirm body contains a meaningful graphic, not only a divider.
3. Craft pass: examine assets at native and mobile scale. Look for clipped shadows, low contrast, pixelation, bad labels, excessive glow, inconsistent line weights, overlapping objects and awkward whitespace. Check real screenshots against originals.
4. Semantics pass: icons are meaningful; metaphors do not turn into unrelated imagery. Charts are sourced. Every essential claim/action exists as text. No misleading mockups.
5. Adversarial pass: imagine stripping the banner. Does the page still have visual personality? Imagine changing the product name: if the artwork still fits unchanged, revise. Imagine images disabled: is the README still readable and usable?

Record the weakest item, what changed, and the final verification level. Do not include an invented 100/100 score or claim real user approval. The structural checker cannot inspect beauty, contrast, authenticity or actual rendering. If unavailable, say what was not checked rather than silently skipping the gate.

## Screenshot and backdrop stress test

Inspect the actual asset on white and a near-black page. Zoom out to the README display width and down to mobile; open the original for evidence details. Check separately: visible backdrop composition, subject centering relative to stage (both axes), balanced margin pairs, subject readability, true exterior shadow, the outer alpha margin, dark-mode separation, cropping and file size. Is there a hard edge where a shadow meets the outer image boundary? Does the colored panel feel glued to the subject? Does the graphic still look distinctive if the title is covered? Compare a richer stage and a simpler floating treatment when the first design feels flat. Choose the most suitable version, not the version with the largest number of effects.

Record the observation and resulting edit, e.g. “Backdrop was a uniform slab; created offset shape fields and independent shadows, then checked both themes.” If the available source is already framed and raw capture cannot be retrieved, say so. If rendering is not possible, do not claim these observations were made.
