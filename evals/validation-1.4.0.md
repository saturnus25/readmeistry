# Local validation of 1.4.0

The release was built from 1.3.0 and validated locally with Python 3.13 and Pillow 12.3.0. No third-party reference screenshot is included in this archive.

| Check | Result |
| --- | --- |
| `python -m unittest discover -s tests -v` | 72 tests passed, including scene and screenshot tests |
| Strict structural and visual checks | No findings across the English and Spanish READMEs and Showcase, Traceglass and Visual Studio examples |
| Metadata, SVG/XML, YAML and JSON | Parsed successfully; main skill's local references exist |
| Local browser preview | 3 views × 2 themes × 2 viewport sizes; images loaded and no page-level horizontal overflow |
| Asset review | Examined five generated compositions and the layer illustration; light/dark and narrow display checked |
| Live GitHub rendering and remote CI | Not run |
| Codex agent behavior and comparative trials | Not run |

The local preview uses a Markdown renderer and GitHub-like default page styling. It is not GitHub's official renderer. Image assets in the preview are the same assets referenced in the Markdown; there are no preview-only shadows or backdrops. Automated tests verify code behavior and structural heuristics, not artistic quality. A model can still fail to follow the skill, and a real trial with the intended repository and Codex version is required to evaluate that.
