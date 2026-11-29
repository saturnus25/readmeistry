# Editorial and visual design

## Voice: specific, plain, technically confident

Write for an engineer or user who wants to act, not for a marketing audience. Use active verbs, concrete nouns, short paragraphs, stable terminology and direct instructions. Match existing capitalization and localization. Prefer one idea per paragraph. Do not begin with a mission statement when a functional description will do.

Avoid generic phrases such as: powerful and seamless, robust cutting-edge solution, unlock the full potential, revolutionize your workflow, designed with simplicity in mind, game-changer, effortless, blazing-fast (unless substantiated), whether you're a beginner or expert. Spanish equivalents: solución integral, revolucionario, intuitivo y potente, de vanguardia, lleva tu experiencia al siguiente nivel, diseñado para maximizar tu productividad. Do not mechanically blacklist a technical word when its use is factual and specific.

Bad: "A powerful, modern, all-in-one tool that streamlines your workflow."
Better (fictional): "Lists duplicate files by SHA-256 hash and exports the results as CSV."

Bad: "Supports all major platforms and provides enterprise-grade security."
Better: "The Windows build runs on the supported x64 target. The scanner reports matches; it does not delete files." Only use such facts when established for the actual project.

Bad: "Features" followed by five sentences beginning with bold marketing labels and a colon.
Better: group related real capabilities into short bullets or task-oriented subsections. No need to list generic features such as a modern UI, ease of use or high quality.

Do not rewrite coherent human prose solely to change its style. Keep author personality where compatible with clarity. Keep normal hyphens in prose, use carefully chosen emoji and symbols when they support the chosen design profile, no exaggerated claims, no generic closing pitch, no unnecessary horizontal rules.

## Visual hierarchy

- One H1 for project name. H2 for primary sections; H3 for real subtopics. Don't skip levels just to change font size.
- Put the functional description before sponsorships, social links, stack badges or contributor stats. First screen should not be swallowed by a banner.
- Use Markdown for prose; reserve simple HTML for useful layout, image width, `picture` or `details`. GitHub sanitizes HTML; don't rely on JavaScript, external CSS, iframes or custom layout that GitHub doesn't support.
- Center only a compact hero when needed. Avoid centering body text or wide tables; keep a consistent left edge.
- Prefer a logo with clear padding and readable contrast in both themes. Use existing assets; if none exists, design an original compact visual motif or decorative SVG where supporting assets are in scope. Never invent product UI or claim the graphic is an official logo. A logo width around 96-160 px is a discretionary starting point, not a requirement. Large screenshots can use natural responsive width, avoid forcing a huge fixed height.
- A single real screenshot or compact terminal recording should demonstrate a capability. Avoid multiple near-identical images, huge animations, unverified mockups, generic SVG waves, visitor counters, random typing effects and excessive hero graphics. A purposeful custom banner or diagram is welcome.
- Add alt text that explains what an informative image depicts. For purely decorative HTML images, follow the [accessibility guidance](art-direction-system.md#accessibility-and-visual-acceptance). Don't hide important instructions in an image. Use local repository assets with verified case-sensitive paths. For theme-specific artwork, use GitHub-supported picture markup only with both verified variants.
- Avoid overly wide tables, nested tables and layout tables for long prose. Check reading order on a narrow screen. Tables work for comparable requirements, commands and options; bullets work better for independent points.
- Use bold for emphasis, not entire paragraphs. Use inline code for literal identifiers, paths and flags. Use separators sparingly for visual rhythm and avoid headings that merely restate the preceding paragraph.

## Badges and links

0-4 meaningful badges is a default editorial heuristic, not a universal rule. Use none if nothing useful can be verified. Release, package version, license and CI status can help when real and linked to authoritative sources. Choose one consistent visual style. Avoid fabricated static status, hardcoded version drift, pointless language badges, visitor tracking and redundant star/fork counters. GitHub already shows repo statistics. A badge should be understandable in text, link to meaningful evidence, and not be the only source of critical information.

Use descriptive link text: "Download the Windows build" instead of "click here". For repo files use relative links; for other repositories or official sites use verified absolute links. Check case, filenames, branch, URL encoding and heading anchors; GitHub normalizes headings and adds suffixes to duplicates. Avoid absolute links to a developer's machine. Do not promise that remote links were checked if network was unavailable.

## Code and warnings

Use language-tagged fences (`powershell`, `bash`, `cmd`, `json`, `toml`, `yaml`, `rust`, `csharp`, `python`, `typescript`, `text`). Match the intended shell: PowerShell is not Bash, `cmd.exe` is not PowerShell. Commands meant for direct copy must not contain shell prompts or interleaved output. Separate alternatives and outputs. Group consecutive commands when designed to be copied together; use separate fences when each is a choice or has a different risk.

Introduce working directory and prerequisites before commands. Show minimal actual success output separately if useful. Never mix real credentials into examples. Use explicit, documented example values for tokens and environment variables and tell the reader how to substitute them. Remove authoring placeholders from final deliverables.

GitHub alerts (`> [!NOTE]`, `> [!IMPORTANT]`, `> [!WARNING]`, `> [!CAUTION]`, `> [!TIP]`) are useful selectively. Put actual risks before the relevant command. A warning must communicate what happens, who is affected, and how to avoid harm. Prefer official signed release or package-manager routes when supported. If a project offers `irm | iex` or `curl | sh`, explain that it executes remotely fetched code and provide a reviewable alternative if the project genuinely offers one; never invent an alternate script path or tell users to bypass security controls.

## Localization

Keep one language per README by default. For real multilingual repos, link existing translated README files near the top using names in their own languages. Synchronize technical facts. Do not duplicate entire documents in two languages without request. Keep commands, identifiers and filenames unlocalized.
