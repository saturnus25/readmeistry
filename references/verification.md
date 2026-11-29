# Verify the project before documenting it

## Evidence hierarchy

Use the source appropriate to each claim. The following are starting points, not assumptions that these files exist.

| Claim | Inspect first | Common error |
| --- | --- | --- |
| Name and purpose | Product entry point, current docs, manifests, user brief | Marketing description unrelated to working software |
| Version | Release metadata for public release; manifest for working tree | Calling a development version the latest release |
| CLI syntax | Argument parser, subcommands, help text, tests | Inventing convenient flags |
| Install / uninstall | Real scripts, package manifest, distribution workflow, release assets | Assuming a binary name, package ID or path |
| Rust | Cargo.toml, workspace members, rust-toolchain.toml, features, CI | Confusing crate name and executable; claiming a MSRV without evidence |
| .NET / WPF | .sln, .csproj, target framework, RID, publish profile, project references | Claiming cross-platform support for WPF; confusing SDK and runtime |
| PowerShell | .psd1, .psm1, exported functions, param blocks, tests | Mixing Windows PowerShell 5.1 and PowerShell 7 syntax |
| Web / JS | package.json scripts/engines, actual lockfile, app config | Using npm in a pnpm-only project; invented env keys |
| Python | pyproject.toml, entry points, requirements, package metadata | Wrong import name, Python version or installation method |
| Docker / service | Compose, Dockerfile, environment schema, deployment docs | Guessing exposed ports, volumes or default credentials |
| Compatibility | Supported matrix, CI, documented platform support, code constraints | Treating one successful build as support for every platform |
| License | LICENSE/COPYING, manifest, third-party notices | Assuming MIT or calling an unlicensed repo open source |
| Security and privacy | Actual data flows, permissions, network calls, storage, policy | Claiming zero telemetry, safety, encryption or no data collection without evidence |
| Performance | Reproducible measurements, benchmark source, environment | Turning a developer's anecdote into a guarantee |
| Visuals | Tracked assets, actual screenshot provenance, branding | Inventing UI, path, fake output or unofficial logos |
| CI / coverage | Existing workflows, public status provider, matching branch | Static badge saying passing or 100% |

## Practical inspection

- Start at the correct repository root. Read applicable project instructions. Inspect Git status and avoid overwriting unrelated edits.
- Enumerate files using available read-only tooling. Prefer targeted searches, ignore generated/vendor directories unless relevant. Don't dump secrets or full environment files.
- Follow the actual code from public entry point to implementation. Confirm exported functions, parameters, defaults, required arguments and their names. A README can be stale; resolve contradictions using evidence, not guesswork.
- When version differences matter, check the exact release, renamed commands/classes, moved files, deprecations, compatibility shims and generalized implementations. Do not rely on outdated examples.
- Separate consumer instructions (released binary/package) from contributor instructions (build from source). Do not combine incompatible paths into one required sequence.
- Check whether installer requests elevation, writes to PATH, creates services, downloads dependencies or modifies settings. Explain where relevant. Check whether uninstall actually removes config/data before saying it does.
- For optional dependencies and external DLLs, document who provides them, how they are selected, the supported combinations, and whether redistribution is authorized. Do not instruct users to copy/rename them when the application expects in-place loading.
- For dictionary/catalog projects, confirm source, format, updating model, and whether content is embedded or external; don't claim automatic updates unless implemented.
- For scanners, distinguish detection signals from proof; explain false positives, privileges, scan scope, local/external data, and limitations. Do not present probability categories as measured statistical probabilities without calibration.

## Safe validation ladder

1. Static: verify against parser, manifest, scripts, docs and release evidence. No execution necessary.
2. Local non-mutating check: use existing trusted executable help/version or pre-existing lint/test workflow only where safe and permitted. Unknown executable or script is not trusted just because it is in a repository.
3. Runtime smoke test: if authorized and dependencies are available, use an isolated environment, temporary data, least privilege and no secrets. Confirm exit status and expected output. Do not run installer or destructive commands on user's host to validate documentation.
4. External links: if network access is allowed, use existing link-checking tool or read-only retrieval. Distinguish inaccessible, rate-limited, private and broken. Avoid sending internal URLs, tokens or local paths to external services.
5. Render: inspect GitHub preview or available compatible renderer, including narrow display and dark/light themes. If unavailable, state that only source review was possible.

Never claim all commands are tested because the source was read. Never claim supported hardware was tested because CI compiled. If a necessary fact cannot be verified, either omit it, document uncertainty, or request the smallest missing detail. A missing license is not an invitation to add one.

## Internal evidence record (not necessarily published)

| Claim | Evidence (path/line or release URL) | Verification | Publish? |
| --- | --- | --- | --- |
| Example only: command name | Argument parser declaration | Static | Yes |
| Example only: installer asset name | No release access | Unknown | No |

Keep this record out of the final README unless the user requests an audit. Never insert internal local paths or personal identifying information into public documentation.
