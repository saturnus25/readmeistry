# Screenshot treatment without misleading the reader

A real screenshot is often the strongest body asset for a GUI. Do not hide an informative screenshot behind a plain link just because Markdown is easier to write. Do not invent an application UI. If no capture is available, make a conceptual diagram and label it as such; report the missing capture.

1. Inspect source screenshot at full resolution. Confirm it represents the actual version or label version/fixture. Check secrets, usernames, file paths and personal data. Use a safe capture or redact explicitly without changing the technical meaning.
2. Choose a crop that preserves the relevant context; retain the raw image when useful. Do not retouch values, controls, status or results. Avoid fake title bars if they imply nonexistent UI. Scale proportionally; never stretch.
3. Design a separate stage with brand-derived color fields, layered geometry, lighting or a deliberate transparent treatment. Reserve enough margin for both a tight contact shadow and broad diffuse ambient shadow; these belong on the outer canvas, not clipped within the colored backdrop. Avoid a nearly uniform frame as the default. A transparent canvas lets light/dark GitHub backgrounds show through; ensure dark-on-dark separation through a subtle edge or a theme variant. See [backdrops and depth](backdrops-and-depth.md). Perspective is optional for decorative thumbnails, not for evidence-bearing screenshots where legibility matters.
4. Export PNG for text-heavy UI and transparency; WebP can be useful if tested. Keep source unchanged. Check small-screen readability and offer full-size original.
5. Embed with informative alt and caption outside the image. Keep keyboard-accessible link to raw capture if needed.

## Optional local helper

If Pillow is already installed (do not install automatically):

```shell
python /path/to/skill/scripts/frame_screenshot.py input.png output.png --accent '#2DD4BF' --secondary '#5677D1' --background ribbons
```

For bespoke composition, [compose a scene](scene-compositor.md) with custom lighting and geometry or several subjects. Use `--background transparent` for a floating treatment, `--radius 0` if masking would hide meaningful pixels, and `--max-width 1600` to reduce oversized source. The tool refuses overwrite. It is an optional presentation helper, not a screenshot generator. Inspect its result and adjust to match the product.

## Anti-patterns

Do not create a cartoon UI as proof, add invented results, blur text beyond usability, add a macOS title bar to Windows UI, use excessive shadow, conceal an error state, or place essential information only in the image. Do not claim a preview is a real capture. Keep surrounding Markdown functional with images disabled.

For a real screenshot, preserve the raw file and never invent a source by drawing a mock window. Existing framed images may need the raw capture to improve them without doubling borders. A purposeful transparent image can be more effective than a decorative panel.

## Foreground placement

A screenshot is the product, not an ornament. Center a single screenshot in its stage horizontally and vertically by default. With a transparent stage, center on the canvas. Check the actual fitted image rectangle, not the requested box or the shadow bounds. Do not tilt, lower, overhang or add a decorative fake window simply to demonstrate creativity. A meaningful comparative or editorial layout may intentionally shift subjects. See [alignment and balance](alignment-and-balance.md).
