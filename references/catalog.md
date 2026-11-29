# Reference catalogue

Reviewed 2026-11-28. Links point to the public repository landing page, which shows its current README, rather than guessing branch or file names. The observations describe the reviewed material, not permanent promises about future versions. This is a curated set, not a popularity ranking. No upstream text, logos, binaries or full README copies are redistributed. Use these as design references only; review licenses before copying anything.

## CLI and TUI

| Repository | What works | Adopt selectively / avoid |
| --- | --- | --- |
| [ripgrep](https://github.com/BurntSushi/ripgrep) | Explains why to use it and why not; benchmarks include commands and comparable results. | Honest trade-offs and reproducible evidence; do not copy performance figures or long benchmark tables without need. |
| [bat](https://github.com/sharkdp/bat) | Organizes installation by platform/distribution; practical package caveats. | Show exact executable names and platform-specific differences; shorten alternatives when only one OS is supported. |
| [fd](https://github.com/sharkdp/fd) | Explains relation to find, sensible defaults, examples from basic to advanced, quick navigation. | State non-goals and demonstrate actual output; avoid exhaustive manuals for small tools. |
| [zoxide](https://github.com/ajeetdsouza/zoxide) | Short functional explanation; commented everyday commands; shell-aware setup. | Show usage at a glance and distinguish installation from integration; remote script execution requires scrutiny. |
| [fzf](https://github.com/junegunn/fzf) | Highlights and detailed index; installation, integration, display modes, examples. | Use navigable task-oriented subsections for mature tools; avoid its depth for a tiny utility. |
| [uv](https://github.com/astral-sh/uv) | Capability overview connects to detailed documentation. | Describe real workflows and link to deeper guides; never adopt unsupported speed claims. |
| [Fastfetch](https://github.com/fastfetch-cli/fastfetch) | Installation grouped by OS; calls out obsolete distribution packages. | Explain version drift and the recommended supported distribution route. |
| [Lazygit](https://github.com/jesseduffield/lazygit) | Feature index organizes concrete Git tasks, with installation alternatives. | Show the tasks users can perform, not generic features; prune huge indexes for smaller projects. |
| [GitHub CLI](https://github.com/cli/cli) | Separates installation, user manual and contribution paths. | Distinguish using the tool from contributing to it. |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Release asset table distinguishes recommended binaries from alternatives. | Label platforms and artifacts clearly; its extensive command reference is not an appropriate default length. |

## Desktop, Windows and system utilities

| Repository | What works | Adopt selectively / avoid |
| --- | --- | --- |
| [PowerToys](https://github.com/microsoft/PowerToys) | Direct identity statement, primary installation and docs links, grouped utility inventory. | Useful for suites and launchers; use compact inventory rather than dozens of decorative cards. |
| [ShareX](https://github.com/ShareX/ShareX) | Explains workflows and organizes capabilities by actual task. | Show what users accomplish and how automation fits; verify privacy claims independently. |
| [Windows Terminal](https://github.com/microsoft/terminal) | Defines repository component scope, OS prerequisites and recommended install channel. | Separate preview/stable and source/consumer artifacts; don't list unrelated components. |
| [OBS Studio](https://github.com/obsproject/obs-studio) | Succinct purpose, explicit license, direct links for users and developers. | A short professional landing page can be enough when good docs exist. |
| [KeePassXC](https://github.com/keepassxreboot/keepassxc) | Quickstart links to official prebuilt downloads and the full guide. | Route ordinary users toward releases, not compilation. |
| [scrcpy](https://github.com/Genymobile/scrcpy) | Explicit device/API prerequisites, feature-specific compatibility, concrete tips. | Put hardware/OS constraints before instructions and explain exceptions. |
| [WinGet](https://github.com/microsoft/winget-cli) | Clearly distinguishes supported and experimental environments, recommended and development channels. | Document real platform restrictions and distribution paths; useful for Windows administration tools. |
| [PowerShell](https://github.com/PowerShell/PowerShell) | Separate new-user guidance and installation resources for supported operating systems. | A reader can choose user or developer path without wading through internals. |
| [PSReadLine](https://github.com/PowerShell/PSReadLine) | Stable versus prerelease install instructions; actual cmdlet examples. | State shell/module compatibility and distinguish release channels. |

## Libraries, frameworks, runtimes and services

| Repository | What works | Adopt selectively / avoid |
| --- | --- | --- |
| [Serde](https://github.com/serde-rs/serde) | Dependency and concrete serialization/deserialization example. | Include minimal runnable round-trip with the real crate/API; do not dump all APIs. |
| [Requests](https://github.com/psf/requests) | Exact install path and supported language version; concise capability inventory. | Verify runtime and package names; avoid copying popularity statistics. |
| [Express](https://github.com/expressjs/express) | Installation prerequisites and package initialization context; documentation routes. | State initial project state and runtime requirements. |
| [Vite](https://github.com/vitejs/vite) | Brief explanation of core mechanisms; package/version table and docs. | Good for multi-package projects; don't turn badges into a dependency manifest. |
| [Tauri](https://github.com/tauri-apps/tauri) | Feature list plus platform/version matrix. | Clearly document support for each target and dependency; avoid implying that all targets have equal capability. |
| [Avalonia](https://github.com/AvaloniaUI/Avalonia) | Distinguishes IDE tooling, package installation, nightlies and learning resources. | Separate IDE conveniences from real runtime/build requirements. |
| [Deno](https://github.com/denoland/deno) | Platform-specific install paths, followed by a first runnable program. | Show a complete first success; don't blindly replicate remote script pipelines. |
| [RustPython](https://github.com/RustPython/RustPython) | Online demo, toolchain guidance and source build steps; notes Windows symlink handling. | Identify platform-specific build problems; avoid dated example versions that conflict with requirements. |
| [Immich](https://github.com/immich-app/immich) | Multilingual navigation, visible backup warning, demo and separate installation documentation. | Place data-loss prevention where visible and link real localized docs. |

## Catalogs and documentation-heavy repositories

| Repository | What works | Adopt selectively / avoid |
| --- | --- | --- |
| [SecLists](https://github.com/danielmiessler/SecLists) | Multiple access methods with scope distinctions; attribution and contributing links. | Useful for external dictionaries/catalogs; document provenance, updates and formats, not the content itself. |
| [Awesome](https://github.com/sindresorhus/awesome) | Category-based navigation with short descriptions for entries. | Use a taxonomy and concise summaries in large lists; not appropriate as a generic software README template. |

## Editorial standards and supporting tools

| Source | Why consult it | Application |
| --- | --- | --- |
| [GitHub: About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) | Purpose, discovery and relative links. | Platform baseline. |
| [GitHub: Formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) | Headings, links, images, alerts and supported markup. | Verify actual GitHub rendering behavior. |
| [GFM specification](https://github.github.com/gfm/) | Formal Markdown syntax. | Diagnose parsing issues rather than guessing. |
| [Awesome README](https://github.com/matiassingers/awesome-readme) | Large curated index of projects and README resources. | Discover more examples by technique; not every aesthetic is appropriate for every project. |
| [Standard Readme](https://github.com/RichardLitt/standard-readme) | A consistent approach to README contents. | Borrow structural discipline; do not force conformance unless requested. |
| [Make a README](https://www.makeareadme.com/) | Basic questions readers need answered. | Coverage sanity check. |
| [Best README Template](https://github.com/othneildrew/Best-README-Template) | Demonstrates reusable sections and scaffolding. | Remove placeholders, repeated navigation and irrelevant sections. |
| [Diátaxis](https://diataxis.fr/) | Distinguishes tutorials, how-to guides, reference and explanation. | Decide what belongs in the README and what should be linked elsewhere. |
| [markdownlint](https://github.com/DavidAnson/markdownlint) | Markdown style validation. | Use an existing repo config or explicitly agree one; lint does not prove factual accuracy. |
| [lychee](https://github.com/lycheeverse/lychee) | Link checking for documentation. | Check external links if network access is allowed; handle private links and rate limits. |
| [Agent Skills specification](https://agentskills.io/specification) | Defines the skill folder and metadata format. | Maintain compatibility of this skill. |
| [OpenAI: Build skills](https://developers.openai.com/codex/skills) | Codex skill authoring and discovery. | Check scope, path and invocation when installing. |
| [OpenAI: Testing Agent Skills Systematically](https://developers.openai.com/blog/eval-skills) | Evaluate behavior across repeatable test cases. | Use regression scenarios; avoid claiming perfect reliability. |

## Combine patterns, not entire READMEs

- CLI/TUI: fd + zoxide for concise examples, ripgrep for honest limitations, Lazygit for complex task navigation.
- Windows desktop utility: PowerToys + Windows Terminal for distribution and prerequisites, ShareX for actual workflows, scrcpy for constraints.
- PowerShell module/installer: PSReadLine + WinGet + Deno for release channels, shell-specific installation and first use; review execution safety.
- Rust/C# hybrid: Tauri + Avalonia for platform/dependency separation, PowerToys for user entry point.
- External dictionaries/scanners: SecLists + ripgrep + Immich for provenance, limitations and visible warnings. Do not copy their technical claims.
- Library: Serde + Requests + Express for dependency setup, executable example and runtime versions.

A popular project can have a poor README. Judge each technique independently. These reviews are qualitative and not full accessibility or installation audits. References are living URLs; recheck before depending on an exact current section.

## Additional visual design references (review before borrowing)

| Source | Technique to investigate |
| --- | --- |
| [Gum](https://github.com/charmbracelet/gum) | Distinctive visual branding with practical terminal examples; examine how demonstrations support real usage. |
| [Charm](https://github.com/charmbracelet) | Explore the consistent identity across projects; do not reuse brand assets. |
| [Starship](https://github.com/starship/starship) | Candidate for compact project identity, shell-oriented quickstart and international navigation. |
| [GitHub quickstart](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github) | Theme-responsive images and native formatting. |
| [GitHub Docs style guide](https://docs.github.com/en/contributing/style-guide-and-content-model/style-guide) | Accessibility, language and meaningful alt text. |
| [WCAG contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) | Verify contrast for actual color pairs. |
| [OpenAI skill evals](https://developers.openai.com/blog/eval-skills) | Compare agent outcomes with and without the skill. |

These additions are a discovery shortlist; inspect the current sources before applying specific patterns. The catalogue is not a license grant, and sources may change.
