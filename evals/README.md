# Agent evaluation protocol

The [Regression scenarios](scenarios.md) are proposed behavior checks, not completed Codex evaluations. The validator unit tests are separate. Start with the [five paired trials](quickstart.md), which can be materialized locally with the provided helper.

1. Construct disposable, synthetic repositories that contain the evidence and traps described in each scenario. Never use live credentials, real malware, or production data.
2. Record repository hash, model/version, host version, permissions, prompt, and skill version. Use identical input snapshots and permissions for baseline and skill-enabled trials. Use fresh sessions; do not allow prior outputs to contaminate later trials.
3. Repeat each case at least three times when feasible. Evaluate factual correctness from the fixture, run safe tests, and manually review actual visual output in both themes and on narrow screens. Blind the reviewer to which configuration generated the README when possible.
4. Check blockers first; record evidence, first-use result, acceptance dimensions, changed files, visual issues and false positives. Optional independent evaluator ratings must use a predefined rubric, not self-scoring.
5. Report pass rates, failures, sample size and uncertainty. Compare only equivalent model and environment conditions. If changing a rule, rerun affected cases plus representative unaffected ones.

Suggested result fields: `scenario`, `trial`, `model`, `skill_version`, `fixture_commit`, `variant`, `blockers`, `acceptance_dimensions`, `render_checked`, `runtime_checked`, `notes`.

Reference: [OpenAI's skill evaluation guidance](https://developers.openai.com/blog/eval-skills).

For 1.3.0 also compare metaphor interpretation, meaningful body assets, screenshot treatment and render-review level. Use actual reader preference judgments rather than treating icon counts as aesthetic quality.

For 1.4.0, record backdrop composition, exterior alpha/shadow, originality versus other projects, source fidelity, and legibility separately. Compare the same input fixture before and after the skill, and compare alternative compositions without revealing which variant is expected to win. Aesthetic judgment is not established by unit tests or the presence of a scene configuration.
