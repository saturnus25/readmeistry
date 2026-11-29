# Asset lab: hybrid SVG, inspection and comparison

These tools extend the existing scene compositor without restricting creative work to any one renderer. They are optional local helpers. Python with Pillow installed is needed for raster operations; standard library suffices for basic vector inspection. No network, no automatic dependency install, no overwriting output files.

## Pack a hybrid SVG

Use SVG for arbitrary paths, curved backgrounds, gradients, clipping and layout, with actual screenshot pixels supplied as a local raster. Author a standalone source SVG with a viewBox and a relative image href to a PNG, JPEG or WebP in the same directory or a child directory. Do not embed remote URLs or SVGs as raster sources.

```shell
python scripts/asset_lab.py pack path/to/source.svg path/to/published.svg
```

The helper embeds raster bytes as a data URI, checks bounded file sizes, local fragment references, duplicate IDs and selected unsupported elements/attributes. It refuses to overwrite a file. SVG source is trusted, locally authored input; this is **not a security sanitizer** for untrusted images. Do not run or preview untrusted SVG. The helper uses a deliberately conservative static profile: no animation, style elements or attributes, scripts, foreignObject or external refs. An original design may use other compatible tools and effects when reviewed; export a safe static asset if needed.

Keep the original source and input capture; use the packed SVG or rasterize it after inspection. Browser image rendering and actual GitHub rendering may differ; check the exported result. An external image reference inside SVG may not load when the SVG is used as an image. Embedded raster solves the dependency in this local workflow, not all potential renderer constraints. If portability is doubtful, export PNG.

## Asset audit

```shell
python scripts/asset_lab.py audit path/to/art.svg path/to/screenshot.png
```

Outputs JSON: bytes, viewBox or dimensions, raster format/frames and transparency bounds when present. Selected malformed or unsupported SVG properties are errors. File size and alpha touching the canvas are review notes, not automatic judgments. For example, an opaque full-bleed image touching all edges is intentional; a floating shadow abruptly clipped by the canvas is not. Inspect the latter visually. Tool output does not certify accessibility, safety, copyright or beauty. The check is not a complete SVG renderer, file-format validator or malware scanner.

## Compare real candidates on both themes

```shell
python scripts/contact_sheet.py review.png candidate-a.png candidate-b.png candidate-c.png --width 480
```

One to twelve static raster inputs, two theme columns, labeled rows. Uses each input's alpha, does not alter source files, and refuses to overwrite. For SVG candidates, render them first with an available local tool. Compare at the actual intended display size too; a contact sheet is a selection aid, not a full-page render. Keep comparison sheets out of production docs unless they are meaningful content.

## Use the right tool

`compose_scene.py` is convenient for editable independent shadows, light fields and foreground placement. `frame_screenshot.py` is convenient for a quick composition. `asset_lab.py` is useful when your design needs custom vector paths or hybrid SVG. Use your own local script, editor, charting library or other safe tool if it provides a better result. Do not treat script limitations as the skill's creative limits.
