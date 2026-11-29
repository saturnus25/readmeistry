# Scene compositor: practical configuration and constraints

The optional tools are available when Python 3.9+ and Pillow 10.1+ are installed. They work locally, without network requests or external services. They do not generate or verify a real application screenshot. The input must already exist and be authorized. Preserve raw files. Do not install dependencies into a user's environment without permission. For standalone artwork or complex vector illustration, other available tools can be better; this renderer is not a mandatory template engine.

## Quick framing

From the skill directory:

```shell
python scripts/frame_screenshot.py capture.png presentation.png --background ribbons --accent '#75CAA1' --secondary '#336A9B' --base '#152B2B'
```

Other backgrounds: `transparent`, `studio`, `gradient` (legacy simpler field), `ribbons`, `contours`, `mesh`. The default `studio` is a starting point, not automatic art direction. Use `--shadow floating`, `--shadow subtle` or `--shadow none`. `--radius 0` retains square corners; `--max-width 1600` caps input scaling. PNG output only; existing outputs are not overwritten. Choose a new output filename and inspect it. The tool always preserves aspect ratio.

## Full composition from JSON

Copy an existing scene example from the [workshop gallery](../examples/studio/README.md) to a directory containing authorized inputs. Adjust it to your project, then run:

```shell
python scripts/compose_scene.py path/to/scene.json path/to/presentation.png
```

Illustrative scene structure (the source is a local placeholder to replace with a real, existing image):

```json
{
  "version": 1,
  "canvas": [1120, 760],
  "layout": "centered",
  "backdrop": {
    "style": "custom",
    "box": [0.035, 0.035, 0.93, 0.93],
    "base": "#213B38",
    "accent": "#68B79B",
    "secondary": "#397CA7",
    "radius": 22,
    "lights": [
      {"x": 0.17, "y": 0.11, "radius": 1.0, "color": "#A6DB9A", "strength": 0.7},
      {"x": 0.92, "y": 0.68, "radius": 0.8, "color": "#164F70", "strength": 0.75}
    ],
    "shapes": [
      {"type": "polygon", "points": [[-0.1, 0], [0.45, -0.1], [0.1, 1.1]], "color": "#C2DEA3", "opacity": 0.38},
      {"type": "line", "points": [[-0.1, 0.96], [0.41, -0.09]], "color": "#E3F8D5", "opacity": 0.4, "width": 0.005}
    ],
    "grid": 0.12,
    "grain": 0.0,
    "seed": 7
  },
  "subjects": [
    {
      "source": "capture.png",
      "box": [0.10, 0.115, 0.80, 0.77],
      "radius": 12,
      "upscale": false,
      "edge": {"color": "#BADFD1", "opacity": 0.23, "width": 1},
      "shadow": {
        "color": "#000000",
        "ambient": {"blur": 22, "dx": 0, "dy": 22, "opacity": 0.48},
        "contact": {"blur": 5, "dx": 0, "dy": 7, "opacity": 0.28}
      }
    }
  ]
}
```

## Parameter reference

| Field | Meaning and range |
| --- | --- |
| `version` | `1`, current scene format |
| `layout` | `centered` (default for one subject) or `free` (independent explicit boxes; default for legacy multi-subject scenes) |
| `canvas` | Width/height in pixels, each 128-4096, total at most 12 megapixels |
| `backdrop.style` | `transparent`, `studio`, `gradient`, `ribbons`, `contours`, `mesh`, `custom` |
| `backdrop.box` | Normalized x, y, width, height within canvas; defines background only |
| `base`, `accent`, `secondary` | Six-digit hexadecimal RGB colors |
| `backdrop.radius` | Corner radius in pixels, 0-200 |
| `lights` | Up to eight radial lights: normalized x/y (-1 to 2), radius (.05 to 3, relative to shorter side), color, strength (0-1). `[]` disables lighting. |
| `shapes` | Ordered geometric layers, up to 120; replaces preset shapes. `[]` removes geometry. |
| `grid` | Dot pattern opacity, 0-.30 |
| `grain` | Optional low-amplitude texture, 0-.08; can significantly increase PNG size |
| `seed` | Reproducible grain seed, integer 0-4294967295 |
| `subjects` | One to six foreground images, drawn in listed order; do not obscure important UI |
| `source` | Path relative to scene directory; no absolute or escaping paths; source limited to 32 megapixels |
| `subject.box` | Normalized containing box; in centered mode its width/height specify the size envelope, its position is ignored and recomputed against the stage center, with at least 4% stage inset on each side. In free mode the supplied coordinates are preserved. Subject is proportionally fitted, not stretched or cropped |
| `subject.radius` | Pixel corner mask, 0-200; choose zero if important pixels are at corners |
| `upscale` | Boolean, false by default; only upscale deliberately |
| `edge` | Optional outer outline color, opacity (0-1), width (1-4 pixels) |
| `shadow.color` | Default black; shadow color, not a glow by default |
| `ambient`, `contact` | Optional independent layers: blur (0-160 px), dx/dy (-400 to 400 px), opacity (0-1). A zero opacity disables that layer. Unspecified layers use size-relative defaults. |

A transparent backdrop accepts only `style: transparent`; the whole outer canvas remains transparent except shadows and subjects. Other backdrops occupy their own rectangle. Shadow margins use a conservative three-blur-radius rule. Centered scenes automatically reduce the fitted subject size if necessary to reserve space for shadows and the outline; the report records `auto_fit_for_effects`. Aspect ratio and center stay intact. Free layouts keep exact placement and reject clipping. If explicit effects cannot fit even after adjustment, the tool errors; enlarge the canvas or change the effects intentionally.

### Geometry

Shape `type` is `ellipse`, `rectangle`, `polygon` or `line`. Ellipse and rectangle use `box` (x, y, width, height), while polygon and line use `points` arrays of normalized coordinate pairs. Coordinates may extend outside the backdrop (-2 to 3) and are clipped to that layer. Width/height must be positive. Polygon requires at least three points; line at least two; maximum 100 points. `color` is hex RGB; `opacity` is 0-1. For a line, `width` is a fraction of the shorter backdrop side (.0002-.05).

Use these primitives to compose original visuals or use a richer local vector renderer when curves, complex masks, typographic elements or advanced illustration are needed. Do not generate huge assets by default. Keep reusable scene configurations under documentation assets if appropriate and include sources/rights information for external imagery.

## Verify after export

Open the PNG against both GitHub themes. Check transparency and unclipped shadow, native screenshot resolution, mobile legibility, no fake text or modified UI, and the actual image weight. The helper does not decide whether a scene is good-looking, certify license or data privacy, test GitHub or guarantee that a preset suits the project. Its tests verify bounded input, output format, preservation and geometry, not aesthetic quality.

## Migration from 1.5.0

Single-subject JSON scenes without `layout` now center automatically. The backdrop default is symmetric. Existing explicit x/y placement of a single subject is no longer applied unless `"layout": "free"` is set. Multi-subject scenes retain their independently authored coordinates. The renderer does not rewrite source JSON. If the scene already uses a purposely offset composition, opt in explicitly to reproduce it. This is a behavioral change; regenerate a new output and inspect it rather than silently replacing published images. The 4% inset is a helper safety floor, not a universal visual rule; a custom renderer may use other sensible spacing. A shadow still needs independent outer canvas room. If the tool rejects clipping, enlarge the canvas or reduce the blur/scale; do not move the subject down merely to expose the shadow.

## Inspect actual geometry

Add `--report` to the render command to emit JSON with the resolved layout, stage bounds, actual fitted foreground bounds, each stage margin and the signed center delta in pixels, and whether the subject was auto-fitted for its effects. Negative margins indicate an overhang. The numbers exclude shadows. For a centered rectangular stage the center delta should be zero apart from raster rounding. In free mode the report documents the offset rather than enforcing symmetry. This is a geometry report, not a measure of aesthetics or a detector for pre-existing source padding. Inspect the rendered PNG as well.

```shell
python scripts/compose_scene.py examples/studio/assets/scene-ribbons.json new-presentation.png --report
```
