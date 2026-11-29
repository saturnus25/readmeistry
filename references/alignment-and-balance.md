# Alignment and balance: separate depth from placement

The default for a single real app window, terminal or device screen is an upright, centered foreground. This is not a requirement for symmetric artwork, symmetric lighting or a centered README body. The project still controls its visual language. User-requested composition and purposeful exceptions take precedence over this default.

## Four different bounds

| Bounds | Role |
| --- | --- |
| Outer canvas | Holds the complete export, including transparent shadow space |
| Stage | The intended background field or visible panel, excluding its own shadow |
| Foreground | The fitted source image, excluding any added shadow |
| Shadow footprint | The soft, direction-dependent projection of the foreground |

For a rectangular stage `(sx, sy, sw, sh)` and fitted foreground `(fw, fh)`, place the foreground at `x = sx + (sw - fw)/2`, `y = sy + (sh - fh)/2`. If no stage exists, use the canvas bounds. Preserve the source aspect ratio. Check opposite stage margins, not the centroid of the image's alpha channel: a natural downward shadow is supposed to be asymmetric. The foreground should not be shifted to compensate for a long shadow.

Start with generous stage margins and tune them by looking at the image at its actual README width. A screenshot with a complicated dense interface often needs more usable foreground area; a small app or hero with a short message can afford greater surrounding space. Do not shrink the screenshot simply to show off a background. Avoid both the postage-stamp effect and the nearly flush double frame. A pixel or two of raster rounding is not a design defect. An optical correction may be appropriate for a highly irregular silhouette, but inspect the actual visible bounds and explain noticeable intentional shifts.

## Make the backdrop dynamic without moving the subject

- Place large curved shapes, diagonal bands, interlocking geometry, a controlled color transition or a broad light field behind the foreground. Derive shapes and colors from the project rather than reusing a stock wallpaper.
- Build the composition in the margins that remain visible. A motif entirely hidden behind the window does not contribute to the design. Avoid a tiny scattered decoration in every corner.
- Choose one major direction and one quieter counterweight. A bright upper-left light and a darker lower-right shape can create a sense of motion while the foreground remains perfectly aligned.
- Let an independent diffuse ambient shadow and a tighter contact shadow provide elevation. The backdrop clip must not clip either shadow. Keep the shadow on the outer transparent canvas; leave room for the visible blur tail. The shadow can extend beyond the stage even when the window stays inside it.
- On dark GitHub backgrounds, judge the actual separation rather than increasing shadow opacity indefinitely. A quiet edge or a themed stage often works better than a colored halo.

## When free placement is justified

A clearly visible counterweight (e.g. a meaningful diagram, native headline, secondary screenshot or original graphic mark), a comparison with unequal subject sizes, or an explicitly requested editorial composition may justify off-center placement. A small deliberate shift can work; an unbalanced crop that looks accidental cannot. Keep the real UI upright unless perspective is specifically useful and does not compromise evidence. Use the same alignment and scale when comparing equivalent screenshots; different subjects may require different scales, but never obscure the important interface.

For irregular or multi-subject compositions, use a custom safe tool or `"layout": "free"` in the [scene compositor](scene-compositor.md). Record the reason for a conspicuous offset in your review. Do not treat free placement as more creative than centered placement. Do not impose centering on logos, abstract art, diagrams or the full Markdown page.

## Review procedure

1. Inspect the original source for existing border, transparent padding, captured desktop and privacy-sensitive text. Do not double-frame it. If meaningful pixels lie at a corner, keep the corner mask at zero or choose another non-destructive presentation.
2. Compare foreground center to the actual stage center on both axes. When using the compositor, `--report` exposes the fitted bounds, signed center delta and stage margins. Inspect the space above/below and left/right before considering shadows. If the single window protrudes with no visual counterweight, correct it.
3. Toggle the backdrop or temporarily hide the foreground when building the scene. The background should have visible intent, but not compete with the UI.
4. Check the rendered result in light and dark themes and at narrow width; ensure shadows are soft, no tail is abruptly clipped and the actual interface stays readable. Link to the untouched source when its full-size detail matters.
5. If the result feels flat, change the background geometry, light, depth or overall page rhythm first; do not mechanically offset or tilt the screenshot.

See the [studio examples](../examples/studio/README.md) for centered single subjects and an explicitly free two-subject arrangement, and [Atelier](../examples/atelier/README.md) for a justified editorial exception. The included tools and example geometries are starting points, not prescribed looks.
