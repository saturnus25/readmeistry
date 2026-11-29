# Delivery: compatibility, accessibility and maintainability

The target is the actual GitHub rendered README, not a local HTML recreation that adds styling to make it look better. Local previews should render the same Markdown and assets with only platform-like styles. Never use HTML preview-only effects as evidence that the actual README looks that way.

## What belongs where

- Native Markdown: H1, explanations, headings, links, instructions, command examples, warnings and exact data tables. Preserve reading order and meaningful text alternatives.
- Standalone image: complex backgrounds, shadows, textural details, vector illustration, custom pictograms, diagrams or screenshot composition. Essential information repeated in concise native text.
- Source assets: original captures and data, editable SVG or scene JSON, generation scripts when valuable. Don't modify an existing brand asset in place.
- Optional additional docs: large reference tables, setup variants, troubleshooting and longer technical detail. Avoid making essential first-run steps inaccessible behind details.

GitHub sanitizes rendered HTML; custom CSS/JS, raw inline SVG and web-app layouts should not be required. Supported Markdown diagrams such as Mermaid may be useful; use official docs and test the actual renderer. For theme-adaptive pictures use GitHub-supported `picture`/`source`/`img` with an actual fallback, and verify in the target context. Do not rely on arbitrary styles, media queries inside the Markdown or remote fonts. A self-contained image with stable colors can work well in both themes.

Example theme-aware pattern (illustrative, replace paths with real files):

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.png">
  <img alt="Project overview showing three stages of the workflow" src="assets/hero-light.png">
</picture>
```

## Inspect at realistic widths

Check desktop content area around 750-900 px and a narrow 320-420 px page. A 1600 px screenshot reduced to 320 px has tiny labels: provide a close-up or full-size link and native explanations. Test line wrapping, table scroll, text contrast, headings, alt, visible action and independent image shadows against light and dark. Avoid color-only status encoding. Keep screenshots truthful and stable. Provide descriptive link text rather than bare 'click here'. Do not rely on decorative glyphs for meaning.

## File budget and provenance

Choose quality relative to actual visual value, not arbitrary asset count. SVG is efficient for scalable vector art; complex SVG or embedded raster can be heavier than PNG/WebP. Optimize after visual review. Start with a moderate width (often 1000-1600 px for a hero), then tune to the content and avoid upscaling weak originals. Keep sufficient resolution for full-size views. Measure total assets actually embedded, not just ZIP size. Review files over 1 MB individually; larger demos may be justified with a static preview/link. Don't impose a cap that makes important information unreadable. Keep reproducible sources if needed, exclude temporary drafts, contact sheets and intermediate exports from production distribution. No hidden secrets, real private paths, identity details, third-party logos without context or unsupported claims. Respect image licenses and provenance; only copy external art if authorized.

## Source references

- [GitHub markup pipeline](https://github.com/github/markup) - sanitization and processing overview.
- [GitHub basic writing and formatting](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) - native Markdown and images.
- [GitHub diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) - supported diagram syntax.
- [W3C image tutorials](https://www.w3.org/WAI/tutorials/images/) - meaningful alternatives for imagery.

Review current platform behavior if relying on a particular format. Local previews, static checks and successful browser image rendering are separate from a real GitHub render.
