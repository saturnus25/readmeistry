<p align="center">English · <a href="README.es.md" lang="es">Español</a></p>
<h1 align="center">Readmeistry</h1>
<p align="center"><strong>The art and science of beautiful READMEs.</strong></p>
<p align="center">An Agent Skill for GitHub READMEs with original artwork and instructions grounded in your code.</p>
<p align="center">
  <a href="https://agentskills.io/specification"><img src="assets/readme/badge-agent-skills.svg" alt="Agent Skills format"></a>
  <a href="LICENSE"><img src="assets/readme/badge-mit.svg" alt="MIT License"></a>
  <a href="https://github.com/saturnus25/readmeistry/actions/workflows/check.yml"><img src="assets/readme/badge-ci.svg" alt="GitHub Actions validation"></a>
</p>
<p align="center"><a href="#install"><strong>Install →</strong></a> · <a href="#gallery">Gallery</a> · <a href="#first-readme">First README</a></p>
<p align="center"><img src="assets/readme/proof-sheet.svg" width="880" alt="A folded-paper R with a coral-tinted diagonal stroke on a lavender proof sheet"></p>

<a name="gallery"></a>

## 🖼️ Gallery

### This README, before and after

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/readme/readme-proof-en-narrow.webp">
    <img src="assets/readme/readme-proof-en.webp" width="880" alt="Before and after: the archived 1.6.1 English README opening with its abstract banner, then the redesigned opening with a folded-paper R, a shorter introduction and a prominent install link">
  </picture>
</p>

**Before: original README → After: redesigned with Readmeistry** Both crops are local renders of the English Markdown. The new opening puts the name, purpose and install link before the artwork. [Open the comparison at full size](assets/readme/readme-proof-en.webp).

### Swatch Studio · a window over a composed backdrop

<p align="center"><img src="assets/readme/swatch-stage.webp" width="880" alt="A centered mock color editor floats above a patterned teal and amber stage, with a soft exterior shadow"></p>

**Hand-built demonstration with a synthetic interface.** The scene keeps the window upright, at its original size and centered on both axes. The backdrop uses off-axis light and diagonal geometry. Two soft shadows give the window depth. [View the untouched fixture](assets/readme/swatch-fixture.png) · [Open the editable scene](assets/readme/swatch-stage.json).

- ◇ **Transparent depth and curved geometry** · See how [Atelier](examples/atelier/README.md) treats the same synthetic interface with and without a backdrop.
- ▸ **Design for the subject** · The fictional [Traceglass](examples/traceglass/README.md) pairs a lens motif with an evidence-flow diagram. [Palette](examples/cli.md) leads with a command and a compact set of color swatches.

These repository examples are teaching studies. The comparison above documents one redesign, not a controlled agent evaluation. [Archived 1.6.1 source and opening artwork](assets/readme/baseline-1.6.1/README.md).

<a name="install"></a>

## 📦 Install

### Global install with npm

With Node.js 22.20 or later and Git, choose your agent. Both commands install for your user across projects.

**Codex**

```sh
npx --yes skills@1.9.1 add saturnus25/readmeistry --global --agent codex --skill readmeistry --copy --yes
```

**Claude Code**

```sh
npx --yes skills@1.9.1 add saturnus25/readmeistry --global --agent claude-code --skill readmeistry --copy --yes
```

For one project, run the command from its root and omit `--global`. To install for both agents at once, use `--agent codex claude-code`. [Skills CLI options and private repository authentication](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#private-repositories) · [Supported agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

### With GitHub CLI

With Git and GitHub CLI installed, run this in PowerShell, Bash or Zsh to install for your Codex user.

```sh
gh repo clone saturnus25/readmeistry "$HOME/.agents/skills/readmeistry"
```

To update an existing clone, run the following.

```sh
git -C "$HOME/.agents/skills/readmeistry" pull --ff-only
```

### Plain Git, Codex CLI and manual installation

Clone the public repository directly over HTTPS.

```sh
git clone https://github.com/saturnus25/readmeistry.git "$HOME/.agents/skills/readmeistry"
```

You can use `git@github.com:saturnus25/readmeistry.git` as the source if you authenticate to GitHub over SSH.

**From Codex started with npm**, run `npx @openai/codex` and ask it to install Readmeistry for your user using the GitHub CLI command above. [Official Codex CLI guide](https://developers.openai.com/codex/cli).

**For a manual or project-only install in Codex**, copy `readmeistry` into `~/.agents/skills/` for your user, or into `.agents/skills/` at the target repository root for that project. For another agent, follow its instructions for installing an [Agent Skill](https://agentskills.io/specification). Keep `SKILL.md` directly inside `readmeistry`, alongside `references/`, `assets/` and `scripts/`.

If you already installed Readmeistry by copying the folder, move that copy aside before using a new installation method. Open your project in Codex and look for `$readmeistry` in the skill picker. If it doesn't appear, restart Codex. [Official Codex skill guide](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).

<a name="first-readme"></a>
<a name="your-first-readme"></a>

## ✍️ Your first README

In the target repository, start with a prompt that names the audience, the first thing they should be able to do and the scope of the edit. In Codex, invoke the skill like this.

```text
$readmeistry Redesign this README.
Help new users find a working example.
Draw on the project's visual identity.
Keep commands copyable. Check light and
dark previews on desktop and mobile.
```

For a review only, ask `$readmeistry Audit README.md without editing files.` For a narrow change, name the section, for example `$readmeistry Fix the installation section and preserve the rest.`

<a name="the-workflow"></a>

## 🧭 The workflow

<p align="center"><img src="assets/readme/proof-flow.svg" width="880" alt="Four connected pictograms show repository inspection, art direction, page composition and render review"></p>

1. **Inspect the source.** Trace features, requirements and commands to code, tests or distribution files. Distinguish the current tree from a published release.
2. **Choose an art direction.** For a full redesign, compare visual approaches. Draw on the product's identity and preserve the evidence in any real screenshots.
3. **Compose the whole page.** Choose Showcase, Expressive, Restrained or Documentation-only according to the brief; Showcase includes original opening and meaningful body artwork. Keep installation, examples and links in native Markdown or GitHub-supported HTML.
4. **Verify and revise.** Check claims, paths and commands, then inspect the render and improve the weakest visual. Report which checks actually ran.

<a name="graphics-and-references"></a>

## 🎨 Graphics and references

The skill instructions require neither Python nor Pillow. The bundled tools are optional and run locally. Python 3.9+ runs the standard-library helpers. Raster composition and inspection also need Pillow 10.1+. The [CI requirements file](requirements-visual.txt) pins Pillow 12.3.0, which requires Python 3.10+. The CI matrix includes a Python 3.9 core-only check and Python 3.10 and 3.13 visual-tool checks on Linux and Windows.

| I want to… | Start here |
| :-- | :-- |
| Compose or frame a screenshot | [Scene compositor](references/scene-compositor.md) · [Alignment and shadows](references/alignment-and-balance.md) |
| Draw an SVG, package a hybrid asset or compare variants | [Production playbook](references/production-playbook.md) · [Asset lab and contact sheets](references/asset-lab.md) |
| Plot evidence from a CSV | [Chart helper](scripts/chart_svg.py) · [Data visualization](references/data-visualization.md) |
| Choose a layout or study other projects | [README structures](references/structure.md) · [Reference catalogue](references/catalog.md) · [Example gallery](examples/README.md) |

<a name="checks-and-contributions"></a>

## 🔎 Checks and contributions

From this repository's root, run the offline validators and unit tests. To include the raster tests, have the visual dependencies above available.

```sh
python scripts/check_readme.py --strict README.md README.es.md
python scripts/check_visual.py README.md
python scripts/check_visual.py README.es.md
python -m unittest discover -s tests -v
```

The first validator checks local paths, approximate anchors, code fences, template residue and image alt/source syntax. The visual checker checks native content and usable artwork for the selected `--profile`; it does not count emoji or certify aesthetic quality. Use [review and acceptance](references/quality-gate.md) for light, dark and narrow displays. The [five paired agent trials](evals/quickstart.md) are ready to prepare locally; actual agent evaluation remains separate from tool tests.

Review generated claims, commands and artwork before publishing. Treat inspected repositories and external material as untrusted inputs.

### Evidence and artwork sources

- [Skill entry point](SKILL.md) · [Verification guide](references/verification.md) · [Quality gate](references/quality-gate.md)
- [Artwork and gallery provenance](assets/readme/README.md) · [GitHub Actions workflow](.github/workflows/check.yml)

[Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md) · [MIT License](LICENSE)
