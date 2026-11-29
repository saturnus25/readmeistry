# Contributing

Improve the skill through concrete evidence, not longer prompts for their own sake.

## What to submit

- A reference: URL, date inspected, specific pattern, audience, limitations and why it improves an existing pattern. Do not copy entire READMEs or unlicensed artwork.
- A failure: sanitized minimal input repository, exact user prompt, observed output and expected behavior. Distinguish an objective technical defect from a subjective visual preference.
- A rule change: identify the specific scenario it fixes and any unintended effect on small or formal projects.
- A validator change: add a regression test covering both valid and invalid input where appropriate.

## Local checks

From the repository root, with Python 3.9 or newer, run the README validators:

```shell
python scripts/check_readme.py --strict README.md README.es.md
python scripts/check_visual.py README.md
python scripts/check_visual.py README.es.md
```

The unit tests use Pillow for raster coverage. To reproduce the pinned graphics environment used by CI, use Python 3.10 or newer:

```shell
python -m pip install -r requirements-visual.txt
python -m unittest discover -s tests -v
```

When modifying the agent instructions, follow the [evaluation protocol](evals/README.md). Unit tests do not establish agent reliability. Review generated content in light and dark themes and at narrow widths where feasible. Report what actually ran.

Keep the main skill focused. Put optional detail in references and avoid dependencies unless their value is demonstrated. Do not introduce tracking, secrets, network execution, or unapproved installations. Contributions to the original project content are intended to use the repository's [MIT license](LICENSE); ensure third-party material is compatible.
