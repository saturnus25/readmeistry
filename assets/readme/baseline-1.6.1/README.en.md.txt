<p align="center">
  <img src="assets/readme/hero-en.svg" alt="Abstract layers of lavender and coral paper with a miniature document" width="880">
</p>
<h1 align="center">Readmeistry</h1>
<p align="center"><strong>Make the first page worth reading.</strong></p>
<p align="center">A Codex skill for distinctive GitHub READMEs, grounded in your actual code.</p>
<p align="center">
  <a href="references/catalog.md"><img src="assets/readme/catalog-en.svg" alt="Reference library"></a>
  <a href="examples/README.md"><img src="assets/readme/gallery-en.svg" alt="Example gallery"></a>
  <a href="LICENSE"><img src="assets/readme/license-en.svg" alt="MIT license"></a>
</p>
<p align="center">
  <a href="#install"><strong>⚡ Install</strong></a> ·
  <a href="#first-readme">Quickstart</a> ·
  <a href="#design">Design system</a> ·
  <a href="README.es.md">Español</a>
</p>

---

## ✦ Not just another README template

A README is the first encounter with a project. It should communicate what the software does, how to use it, and why its identity is worth remembering. Readmeistry combines technical inspection with editorial design rather than filling the same template for every repository.

| | Discipline | What it changes |
| :--: | :-- | :-- |
| 🎨 | **Art direction** | Project-specific colors, original artwork, purposeful symbols and visual rhythm. |
| 🔎 | **Evidence** | Features, versions, commands and requirements checked against the repository. |
| 🧭 | **Reader journey** | Installation and first success before exhaustive reference material. |
| 🛡️ | **Quality gates** | Independent editorial and technical reviews; blockers cannot be offset by good looks. |

<a name="install"></a>

## ⚡ Install

You need Codex with skill support. The instructions themselves require no additional software. Python 3.9+ runs the artwork generator, chart helper and structural checks; manual equivalents are available. The optional screenshot compositor requires Pillow 10.1 or newer.

Download or clone this repository, then copy its contents into a folder named `readmeistry` in one of these locations:

| Scope | Location |
| :-- | :-- |
| Windows user | `%USERPROFILE%\.agents\skills\readmeistry\` |
| Linux/macOS user | `~/.agents/skills/readmeistry/` |
| Current project | `.agents/skills/readmeistry/` inside the project |

The folder must contain `SKILL.md` directly, with `references/`, `assets/` and `scripts/` beside it. Replace an earlier edition instead of installing duplicate skill names. If Codex does not detect it, restart Codex.

[Official Codex skill documentation](https://developers.openai.com/codex/skills)

<a name="first-readme"></a>

## 🪄 Your first README

Open the target repository in Codex and enter:

```text
$readmeistry Create a professional README with a distinctive visual identity.
Inspect the repository, verify every technical claim, and review the result.
Use colors, purposeful emojis and original GitHub-compatible artwork.
```

<p align="center"><img src="assets/readme/process.svg" width="880" alt="Four stages: inspect, design, write, verify"></p>

The skill guides Codex through inspection, art direction, writing and separate review passes. It does not authorize running unknown code or publishing changes.

<details>
<summary><strong>More ways to use it</strong></summary>

```text
$readmeistry Review README.md without editing any files.
```

```text
$readmeistry Redesign the visual presentation without changing verified claims.
```

```text
$readmeistry Update installation instructions only; preserve the current design.
```

</details>

<a name="design"></a>

## 🎨 One skill, different visual voices

Showcase by default for new READMEs and full rewrites. Restrained only when explicitly appropriate. The project determines its own palette, motif and composition.

| Creative tools | Developer utilities | Desktop products |
| :-- | :-- | :-- |
| <img src="examples/assets/palette.svg" width="240" alt="Violet, coral and mint swatches"> | **`>_`** · Precision and clarity | <img src="examples/assets/paperclip.svg" width="240" alt="Paper and paperclip illustration"> |
| [Palette example](examples/cli.md) | [Tiny Units example](examples/library.md) | [Paperclip example](examples/desktop.md) |

These are synthetic teaching examples, not screenshots or measured model outputs. The actual README design uses native GitHub Markdown and local artwork rather than custom CSS or JavaScript.

[Art direction system](references/art-direction-system.md) · [Visual guide](references/visual-direction.md) · [Iconography](references/iconography.md) · [Layout fragments](assets/layouts.md)

## 📚 The reference library

Borrow techniques, not content. The [catalogue](references/catalog.md) brings together established projects and editorial guidance, including ripgrep, PowerToys, Fastfetch, GitHub's formatting documentation and Diátaxis. Recheck live references before using them as current technical evidence.

<details>
<summary><strong>Explore the skill resources</strong></summary>

| Resource | Purpose |
| :-- | :-- |
| [SKILL.md](SKILL.md) | Core instructions and workflow |
| [Structure](references/structure.md) | Layouts for different project types |
| [Editorial design](references/editorial-design.md) | Language, hierarchy and anti-slop rules |
| [Verification](references/verification.md) | Source inspection and claim evidence |
| [Review protocol](references/review-protocol.md) | Independent technical and editorial passes |
| [Quality gate](references/quality-gate.md) | Rubric and blocking defects |
| [Evaluation scenarios](evals/scenarios.md) | Proposed agent regression cases |
| [Visual reference studies](references/visual-reference-studies.md) | Techniques to learn from screenshot presentations |

</details>

## ✨ Actual artwork, not just organized text

Full README creation defaults to Showcase. A colored hero, a distinct visual moment in the body, expressive iconography and meaningful body visuals are expected. The skill can generate local SVGs offline, then checks that the artwork is actually embedded. See the [complete showcase fixture](examples/showcase/README.md) and [production workflow](references/visual-production.md).

## 🖼️ Beyond the flat screenshot

<p align="center"><img src="examples/studio/assets/scene-ribbons.png" width="880" alt="Synthetic dark green workspace above a layered green and teal background with an external soft shadow"></p>

**A stage, not a frame.** Compose original backdrops with shape, color, light and optional texture. Float real screenshots above them with independent ambient and contact shadows, or use a transparent canvas with no backdrop. Keep the original UI and its evidence unchanged.

[Explore five visual studies](examples/studio/README.md) · [See the scene format](references/scene-compositor.md)

The image above is an explicitly synthetic teaching fixture, not a screenshot of a real product. The [Traceglass design study](examples/traceglass/README.md) demonstrates project-specific explanatory artwork. Aesthetic metaphors describe a feeling, not a requirement to draw unrelated objects.

| Workshop | Reference |
| :-- | :-- |
| 🪄 Translate a brief | [Metaphors and identity](references/brief-translation.md) |
| 🖼️ Compose real screenshots | [Screenshot treatment](references/screenshots.md) · [Depth and backdrops](references/backdrops-and-depth.md) |
| ✦ Design a custom scene | [Configurable compositor](references/scene-compositor.md) · [Art direction workbench](references/art-direction-workbench.md) |
| 📊 Create honest charts | [Data visualization](references/data-visualization.md) |
| 🎨 Build custom assets | [Asset workshop](references/asset-recipes.md) · [Graphic language](references/graphic-language.md) |
| 🔍 Review actual rendering | [Visual review](references/render-review.md) |

## ✦ Atelier: design beyond presets

<p align="center"><img src="examples/atelier/assets/prism.svg" width="880" alt="Synthetic interface floating over overlapping emerald and cobalt curves with an exterior shadow"></p>

The 1.6.1 edition treats composition as an open visual language, with balanced single-screenshot placement by default. The [Atelier gallery](examples/atelier/README.md) compares a curved stage, a transparent floating window and an asymmetric terminal design. All interfaces are synthetic fixtures; the effects belong to the actual published assets.

| Workshop | What to explore |
| :-- | :-- |
| 🎨 [Visual grammar](references/visual-grammar.md) | Original shape systems, layered lighting, typography and visual rhythm. |
| 🧰 [Production playbook](references/production-playbook.md) | Choose any suitable medium or write a custom asset workflow. |
| 🪟 [Asset lab](references/asset-lab.md) | Package hybrid SVG, inspect file properties and compare raster candidates on both themes. |
| 🧭 [Page patterns](references/page-patterns.md) | Design the whole reading experience, not only the hero. |
| 🎞️ [Motion and medium](references/motion-and-medium.md) | Real demonstrations, storyboards and static alternatives. |
| 🔍 [Creative review](references/creative-review.md) | Compare visual directions and repair observable defects. |

The helpers are optional: use an original technique when it better suits the project. [Delivery and accessibility](references/delivery-and-accessibility.md) explains how to preserve GitHub compatibility and useful native text.

## ◇ Balance without boring symmetry

One screenshot stays centered on both axes within its stage by default. The background can be asymmetric, and the soft exterior shadow is separate. Deliberate editorial offsets and multi-image arrangements remain available via `layout: free`. See [alignment and balance](references/alignment-and-balance.md) and the [scene migration notes](references/scene-compositor.md#migration-from-150).

## ✅ Quality, without false guarantees

The editorial target is 90/100, including at least 48/55 across the three design dimensions and zero blockers. It is a review heuristic, not a measured guarantee of model behavior.

Run the optional offline validator and its tests from this repository's root:

```shell
python scripts/check_readme.py --strict README.md
python scripts/check_visual.py README.md
python -m unittest discover -s tests -v
```

The validator checks simple relative links, approximate anchors, fenced code blocks, selected HTML issues and template residue. It does not contact remote URLs, prove command correctness, or render full GitHub Markdown. The [agent evaluation protocol](evals/README.md) is separate from validator unit tests.

> [!NOTE]
> A skill cannot guarantee a perfect README. Review generated claims, commands and artwork before publishing.

## 🤝 Contribute

[Contribution guide](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md) · [MIT license](LICENSE)

---

<p align="center"><strong>✦ Make it memorable. Make it useful. ✦</strong></p>
