# Review protocol: independent passes

## Pass 1: reader and evidence

Read the proposed README as a newcomer. Can the reader tell what it does, who needs it, how to obtain it and what success looks like? Trace claims to repository files, public release artifacts or explicit user-provided evidence. Inspect changed paths only as needed. Check prerequisites, executable names, shell syntax, working directory, defaults, required permissions, side effects, reversibility and limitations. Do not infer platform support from a language or framework. A dependency's capability is not necessarily implemented by the project.

## Pass 2: visual/editorial review

Review the draft separately from the evidence pass. Write down its art direction, why the visual motif belongs to this project, and the next action. Assess the six rubric categories independently. Find the weakest visual moment and improve it before finalizing. Compare the opening with two relevant patterns from the catalogue if feasible. Check light/dark, mobile, text hierarchy, alt text and accessibility. For single-window scenes, inspect the fitted foreground center against the stage center and compare opposite margins; do not measure the shadow as part of the window. Do not use subjective self-scoring as proof; state what was actually checked. Retain the project's voice, avoid generic slogan soup, and remove redundant features/badges without flattening the visual identity.

## Pass 3: adversarial check

Look specifically for the most costly failure: fake download, unsafe installation, unsupported platform, outdated command, false security claim, invented feature, hidden user data, bad licensing or missing dependency. Then check smaller problems: dead links, anchors, untracked assets, clipping, duplicated sections and placeholders. Distinguish files present in the working tree from files that will actually ship. Check `git status --short` and `git diff -- README.md` when available. Do not stage or commit unless requested. Never let a lint pass override evidence or visual blockers.

## Result format (outside the README)

- Files changed and purpose.
- Technical claims corrected or omitted, with evidence paths when useful.
- Art direction selected and why; render checks actually performed.
- Automated/static/runtime checks, with explicit distinction.
- Remaining unknowns, blockers, and any decision not given by the user.

For a review-only task, report findings ordered by severity and do not edit. For a concise maintenance request, scope all passes to the change and preserve the existing design. If a blocker remains, label the draft not ready; do not make it sound finished. Do not generate an elaborate scorecard unless useful or requested.
