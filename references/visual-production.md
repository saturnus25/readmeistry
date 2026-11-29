# Visual production workflow

Use the execution guide for full Showcase design; adapt it to the profile chosen in SKILL.md. Read [brief translation](brief-translation.md) first, then [composition](composition.md), [asset recipes](asset-recipes.md), and [render review](render-review.md).

1. Inventory the actual logo, captures, colors, UI, project category and tone. Open images if possible. Write a private design brief: desired feeling, actual subject, audience, palette, icon vocabulary, motif, first action. Compare two concepts. Avoid literal aesthetic metaphors and stock banners.
2. Plan the opening and body separately. The opening needs a distinct focal point and a clear useful action. The body needs a meaningful graphic and scan-friendly composition. A decorative ribbon alone does not count. Use emojis, custom pictograms, symbols, and visual devices intentionally. No rigid quota. Keep meaningful text outside graphics.
3. Create or curate local assets. Design real screenshots as separate foregrounds and stages with `scripts/compose_scene.py`, the quick `scripts/frame_screenshot.py` helper or an equivalent available tool. Read [backdrops and depth](backdrops-and-depth.md) and [scene compositor](scene-compositor.md). Use actual brand-derived geometry, color and texture or an intentionally transparent floating window. Keep shadows independent of backdrop clipping. Generate explanatory vectors by hand or Mermaid. Use measured charts only with evidence. An original design may use any available safe tool and any palette consistent with brand. `scripts/make_art.py` is only a fallback starting point (the six families are editable sketches; `soft-editorial` replaces the legacy `candy` palette name): change geometry, motif, layout and composition; do not present its default output as bespoke. Keep a raw screenshot when useful and do not overwrite existing user files.
4. Compose in native GitHub Markdown and supported HTML. No inline CSS-dependent effects. Use standalone SVG/PNG/WebP for color, shadow, custom icons and diagrams. Use relative links, useful alt, readable size and light/dark variants if needed. Avoid a wall of badges or image-only instructions.
5. Run both structural checks and conduct independent render review. Revise the weakest visual section, not just the code. The scripts do not prove beauty, source accuracy, or successful GitHub rendering. See [quality gate](quality-gate.md).

```shell
python /path/to/skill/scripts/check_readme.py --strict README.md
python /path/to/skill/scripts/check_visual.py README.md --profile showcase
```

Report the level of validation actually achieved. For explicit no-asset/minimal or narrow-edit requests use the scoped exceptions in SKILL.md. Do not downgrade Showcase because a generator or browser is missing. Handwrite safe artwork if needed; disclose static-only review.
