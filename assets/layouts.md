# Layout fragments (original, illustrative)

These are authoring patterns, not files to paste blindly. `PROJECT`, uppercase placeholders and example paths must be replaced with verified values or removed. Choose one suitable opening, then the necessary body sections. Do not include headings without content.

## Minimal text-first opening

```markdown
# PROJECT

One sentence stating what the project does and the outcome for its user.

[Download](VERIFIED_RELEASE_URL) · [Documentation](VERIFIED_DOCS_URL)
```

Remove links that do not exist. This layout is often sufficient for a library, CLI or source repository.

## Compact logo opening (existing or original asset)

```html
<p align="center">
  <img src="VERIFIED_RELATIVE_LOGO_PATH" width="120" alt="" role="presentation">
</p>
<h1 align="center">PROJECT</h1>
<p align="center">Specific one-sentence purpose.</p>
<p align="center">
  <a href="VERIFIED_RELEASE_URL">Download</a> ·
  <a href="VERIFIED_DOCS_URL">Documentation</a>
</p>
```

The body should be left-aligned. Use a text H1 instead if HTML creates rendering or accessibility problems. Create original artwork only when it serves the project identity; never invent an official logo or product screenshot.

## Screenshot fragment

```markdown
![Description of the actual interface and demonstrated task](VERIFIED_IMAGE_PATH)
```

A real screenshot demonstrating the primary workflow beats a marketing banner. Do not embed large binary data into Markdown.

## Requirements matrix (only when necessary)

```markdown
## Requirements

| Component | Requirement |
| --- | --- |
| Operating system | VERIFIED_SUPPORTED_OS |
| Architecture | VERIFIED_ARCH |
| Runtime | VERIFIED_RUNTIME_IF_NEEDED |
```

Distinguish required runtime from source-build SDK, minimum from recommended, and optional feature requirements. A short bullet list can be better for two simple facts.

## Command and result (fictional illustration, not real software)

````markdown
## Quickstart

From the directory you want to inspect:

```powershell
file-inventory scan . --format csv
```

Expected result: a CSV file containing the detected entries.
````

Never reproduce this fictional command for a real project. Inspect its actual CLI. Use separate fences for alternatives, and label PowerShell/Bash/CMD contexts. Avoid shell prompt characters in copyable commands.

## Skeletons by audience

### CLI/TUI

```markdown
# PROJECT
## Installation
## Quickstart
## Common tasks
## Configuration
## Limitations
## Build from source
## License
```

### Desktop GUI / Windows tool

```markdown
# PROJECT
## Requirements
## Download and installation
## Usage
## Permissions and changes to your system
## Uninstall
## Build from source
## License
```

### Library / SDK / PowerShell module

```markdown
# PROJECT
## Installation
## Quickstart
## Examples
## Compatibility
## API reference
## License
```

### Self-hosted or web project

```markdown
# PROJECT
## Requirements
## Setup
## Configuration
## Run and verify
## Data, backup and security
## Deployment and updates
## Development
## License
```

### External catalog / dictionary / scanner

```markdown
# PROJECT
## Scope
## Installation or access
## Usage
## Data format and sources
## Updating
## Interpretation and limitations
## License
```

### Plugin / extension / mod

```markdown
# PROJECT
## Compatibility
## Installation
## Usage
## Configuration
## Permissions
## Development
## License
```

For each: remove sections without an actual purpose, add a real introduction immediately under H1, select actual instructions, and adapt ordering to the project. These are not mandatory tables of contents.

## Expressive example

See the package root `README.md` and `assets/readme/` for a complete example using a custom SVG banner, meaningful colored labels, emoji navigation and GitHub alerts. Reuse its technique, never its identity verbatim.
