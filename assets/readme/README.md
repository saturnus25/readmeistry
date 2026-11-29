# README artwork

**Readmeistry.** [The cover](proof-sheet.svg) and [the workflow diagram](proof-flow.svg) are original, editable SVGs. Both use shapes with no language-specific display text. The Markdown supplies the accompanying text and image descriptions.

The [social card](social-preview.png) uses the same monogram and the English tagline in a 1280 × 640 px PNG.

**Before and after.** The left or upper view comes from the supplied Readmeistry 1.6.1 archive. The right or lower view shows the redesign created in the Codex session for this repository. Each language was rendered locally from its own Markdown with cmark-gfm and Chromium at 980 and 390 CSS pixels. The images combine crops of those renders. The comparisons document this redesign in a local GitHub-like preview and represent a single design case.

**Swatch Studio.** The [editable SVG](swatch-fixture.svg) and [its original PNG render](swatch-fixture.png) depict a fictional color editor composed as a teaching fixture. The bundled scene compositor places the 960 × 520 px fixture at native size, with equal left and right margins of 52 px and equal top and bottom margins of 37 px relative to the backdrop. The published WebP uses lossless encoding.

Recreate the composite from the repository root with the [optional graphics prerequisites](../../README.md#graphics-and-references) available.

```sh
python scripts/compose_scene.py assets/readme/swatch-stage.json swatch-stage.png --report
```

All original artwork in this directory is part of the project under its [MIT license](../../LICENSE).
