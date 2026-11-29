<p align="center"><img src="assets/prism.svg" width="880" alt="Synthetic dark interface floating over a curved emerald and cobalt stage, with broad exterior shadow"></p>

# ✦ Atelier

**Three distinct ways to make an image belong to a README.** Original, reproducible design studies built with arbitrary SVG geometry and embedded raster fixtures. Not actual product screenshots, benchmarks or Codex evaluation results.

## 🎨 The visual language

- 🧭 **Stage:** establish direction with overlapping color fields, curved geometry and light.
- 🪟 **Subject:** preserve the actual screenshot, separate it from the stage and leave space for the outer shadow.
- ✦ **Motif:** carry a small recognizable graphic idea into the body, without repeating the entire hero.

<p align="center"><img src="assets/grammar.svg" width="880" alt="Three illustrated design primitives: background composition, foreground elevation, and motif continuity"></p>

## 🌓 A floating window without a panel

<p align="center"><img src="assets/floating.svg" width="880" alt="The same synthetic interface on a transparent outer canvas with two dark shadow layers"></p>

A different direction: use only the foreground, a fine edge and soft independent shadows. The page itself becomes the background. This is not a flat frame. Inspect both themes to decide whether the rim and shadow provide enough separation.

## ⚡ An asymmetric terminal composition

<p align="center"><img src="assets/terminal.svg" width="880" alt="Synthetic terminal offset to the right of a curved amber ribbon and plum background"></p>

This is a deliberate exception to the centered default: the terminal is offset to leave room for a visible graphic counterweight, not surrounded by a second fake window. A colored curve and linework lead the eye toward the content. Use a project-specific palette and motif rather than transferring this composition unchanged.

## 🛠️ Reproduce or invent your own

From the repository root, author an SVG with a relative local raster reference, then package it to a new filename:

```shell
python scripts/asset_lab.py pack examples/atelier/assets/prism.source.svg prism-custom.svg
python scripts/asset_lab.py audit prism-custom.svg
```

| Asset | Editable source | Original synthetic fixture |
| --- | --- | --- |
| Prism | [SVG source](assets/prism.source.svg) | [UI](assets/fixture-ui.png) |
| Floating | [SVG source](assets/floating.source.svg) | [UI](assets/fixture-ui.png) |
| Terminal | [SVG source](assets/terminal.source.svg) | [Terminal](assets/fixture-terminal.png) |

The published SVG files contain their raster inputs, so they do not depend on sibling image URLs at render time. If the target renderer has trouble with effects, export a static PNG. Keep the original capture unmodified.

[Visual grammar](../../references/visual-grammar.md) · [Production playbook](../../references/production-playbook.md) · [Asset lab](../../references/asset-lab.md) · [Visual studio](../studio/README.md)
