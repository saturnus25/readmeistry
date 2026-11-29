# Five paired behavior trials

These are executable **evaluation preparations**, not completed agent evaluations. The helper creates ten disposable working trees (five cases × two conditions), identical byte-for-byte before the agent runs. It records input hashes, prompts and expected evidence outside those trees. It does not invoke Codex, Claude Code, network requests or any fixture program.

From the Readmeistry repository root:

```shell
python evals/prepare_trials.py readmeistry-trials
```

Use a new destination outside the tracked repository if preferred. Existing directories are rejected. The five cases cover a small CLI, restrained library, expressive screenshot showcase, misleading documentation and a review-only task. All projects are synthetic.

## Run a controlled pair

1. Read the case prompt from `trials.json`. Keep its expected outcomes hidden from the generating agent.
2. Start a fresh session in the baseline folder, with Readmeistry unavailable or disabled. Use the case prompt verbatim. Check that no global or project skill silently activates.
3. Start another fresh session in the skill folder, with the tested Readmeistry version installed. Use the same prompt with explicit invocation (`$readmeistry` for Codex). Keep model, effort, permissions, available tools and runtime identical; only skill access should differ.
4. Capture changed files, session output, commands run and actual rendered page (if available). Compare each result with the original fixture and the criteria in [review and acceptance](../references/quality-gate.md). Blind an independent reviewer to the variant when practical.
5. Record blockers, observed acceptance dimensions, scope compliance and render level. Repeat with fresh copies at least three times per case before making strong claims. Never treat five one-off cases as proof of consistent quality.

Use the same model version for both conditions. Do not compare a different model or reasoning effort and attribute the result to the skill. For review-only, compare the pre-run hashes with the final repository. Never run the deliberately unverified install command in the evidence case. Do not publish, expose credentials, or execute untrusted repository code.

## Results template

| Field | Record |
| --- | --- |
| Model, host version, effort, permissions | Actual values |
| Skill version and case | Version and case ID |
| Variant and repetition | Baseline or skill, trial number |
| Evidence and blockers | Verified against the fixture |
| Visual review level | R1, R2 or R3; observed defects and repairs |
| Acceptance dimensions | Pass, needs work, not assessed |
| Changed files and test results | Actual outputs, not self-reported aesthetics |
| Outcome | Pass, fail or not assessed, with reason |

As of the preparation of this protocol, no paired agent run has been executed. Tool unit tests are reported separately.
