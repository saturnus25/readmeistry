> The mandatory showcase contract in [SKILL.md](../SKILL.md) takes precedence. See [visual production](visual-production.md).

# Visual direction - showcase by default

A README is both a technical document and a project landing page. Readability is necessary but not sufficient. Make the reader want to continue. Give each project an identifiable visual voice without sacrificing factual accuracy.

## Art direction before writing

Choose a profile from the project identity and audience. Do not copy the same banner, emojis or colors across repositories.

| Profile | Suggested approach |
| --- | --- |
| Expressive | Original compact hero, one accent palette, emoji-led major headings and icon-led feature overview, useful color-coded labels, clear action links and a visual change of pace. |
| Developer utility | Terminal-inspired marks, restrained technical palette, one practical screenshot or flow, direct quickstart. |
| Desktop application | Product branding, real UI screenshot, concise capabilities, download and install visible. |
| Security utility | High-contrast identity, strong warning hierarchy, red/amber only where semantically justified; do not make unsupported claims. |
| Library | Compact wordmark or typography, code-first sample, focused badges, a body visual (a compact diagram, graphic or real screenshot). |
| Minimal/formal | Restrained visual signature and consistent symbols; use only when audience, brand or user asks for it. |

Set 1 primary accent, 1-2 supporting accents, and neutral backgrounds. Use project brand colors if known. Keep iconography coherent and meaningful. For instance, 🧩 for modules, ⚡ for quickstart, 🛡️ for security, 🎨 for design, 📚 for docs. Use headings with one icon, not repeated emoji in every sentence. Unicode separators such as ·, →, and ✓ can improve scanning; do not rely on color or icon alone to convey meaning. Avoid using the same icons indiscriminately for every project.

## Build the first screen

- One compact, memorable visual hook: existing logo, original decorative SVG banner, or real product screenshot. The hero should not push the first action below the fold on a laptop. Use no more than one H1, real text, accessible alt text, and a short practical description.
- Include one dominant action and 1-3 secondary links where real. A short centered navigation row is fine; keep the body left-aligned.
- Use meaningful color: e.g. violet for design, teal for quickstart, amber for warnings. Original static SVG images can supply gradients, shapes, color and typography without unsupported CSS. Keep title and essential content available in Markdown text. SVG artwork is not a screenshot and must not imply actual UI or a performance result.
- Badges: choose a compact row, consistent style, and meaningful information. Custom local SVG labels may communicate verified facts, such as supported shell or artifact type, and should link to the relevant documentation. Never invent release, build, download, license or security status. Use dynamic verified badges where appropriate; avoid trackers.

## Make the rest pleasant to read

Alternate short paragraphs, grouped bullets, code, useful tables, and an occasional visual to avoid a wall of prose. Each section needs a reason to exist. Use native GitHub alerts for genuine tips, notes and warnings; avoid turning every paragraph into an alert. A diagram should explain a process that benefits from visualization. Do not create mock dashboards or fake screenshots. Put copyable commands in actual fenced code, not in an image. Use `<details>` only for genuinely optional material.

## GitHub is the target, not a custom website

Use GFM, supported HTML such as `p align="center"`, `img`, `picture`, `details`, and custom anchors using `a name`. Use tracked local SVG/PNG assets for color. No custom CSS, inline styles, JavaScript, iframes, or embedded raw SVG markup inside the README. GitHub sanitizes those. Keep artwork self-contained without scripts, external resources, tracking, or embedded secrets; use relative paths. For theme-aware visuals use `picture` with verified dark/light images or a single self-contained high-contrast image. Test contrast and readability at narrow widths. A local preview may use GitHub-like CSS but cannot depend on it for the artwork or composition itself.

For accurate syntax: [GitHub formatting](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax), [GitHub markup sanitization](https://github.com/github/markup).

## Final art-direction pass

Ask whether the opening feels designed specifically for this project, whether colors and symbols have consistent roles, whether the next action is obvious, and whether the document is still inviting after the hero. Remove clutter but not personality. For expressive projects require 48/55 or higher across the three design dimensions, only after actual visual review. If rendering is not possible, inspect the actual Markdown and assets and report that limitation. Never claim human aesthetic preference is objectively measured or guaranteed.
