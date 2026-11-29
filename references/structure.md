# Select a README architecture

A README answers what, for whom, why, how to start, and where to go next. Section names and sequence are editorial choices, not a mandatory schema. Keep only the pieces that make sense.

| Project type | Preferred sequence | Critical evidence |
| --- | --- | --- |
| CLI utility | Purpose > install > first command/output > common tasks > configuration > limits > links/license | Actual parser, packages, shell syntax, defaults, exit codes where meaningful |
| TUI | Purpose > terminal screenshot > install > launch > keybindings/workflow > config > build | Real UI, supported terminals and input, keymap |
| Desktop GUI | Purpose > screenshot > system requirements > download/install > first workflow > settings/limitations > optional build | Installer/portable distinction, runtime, architectures, screenshots |
| Windows admin utility | Purpose > requirements/privileges > install > safe use > effects > uninstall/recovery > build | UAC, services, PATH, registry, scripts, rollback |
| Rust + .NET GUI | Purpose > screenshot > supported systems > obtain release > use > optional build for both components > limitations | Cargo and csproj, native bridge, runtime vs SDK, build order, output locations |
| Library/SDK | Purpose > dependency install > minimal runnable example > main APIs/use cases > supported versions > docs > license | Package/import names, stable API, optional features |
| PowerShell module | Purpose > supported versions > installation/import > real cmdlet example > common commands > help > removal | Manifest/exported cmdlets, verb-noun, compatible editions, module paths |
| Web frontend | Purpose > real demo > requirements > development setup > configuration > build/deploy > docs | Lockfile, scripts, environment variables, deployment target |
| Self-hosted service | Purpose > architecture if relevant > prerequisites > deployment > health check > persistence/security > upgrades/backup | Ports, volumes, secrets, migration and data retention |
| Plugin/extension/mod | Purpose > supported host/version > install/enable > use > configuration > permissions > compatibility/build | Host API/version, loader, dependencies, permissions |
| Catalog/dataset | Scope > access > format > sample > provenance/updates > limitations/license | Data schema, source and usage rights, freshness |
| Security/scanner | Scope and intended use > prerequisites > safe example > interpretation > limitations > reporting | False positives, privileges, data handling, threat model |
| Monorepo | Purpose > component map > quickstart > links to component docs > development workflow | Workspace manifests, ownership, build commands |
| Small script/coursework | Purpose > prerequisites > run > example/result > caveats | Actual expected outcome; no marketing or empty sections |

## Front matter (reader-facing, not YAML)

The first screen should provide identity, function and next action. For a graphical app, one representative screenshot may be the most valuable element. For a library, a small example is often more effective. For a CLI, a short command and result can replace visual assets entirely. A header can be centered if the brand supports it; body content remains left-aligned.

## Sections and their job

- **Overview:** one specific sentence and, if needed, a short clarifying paragraph. Describe problem and outcome, not vague ambition.
- **Download / Installation:** as a default, recommend one verified path per relevant platform; group alternatives when helpful. Multiple equally useful verified options can remain visible if the audience needs them. Clarify what is optional and what requires elevation, network or special hardware.
- **Quickstart:** shortest complete path to a meaningful result. Include the starting state, command/action, and expected outcome. Do not confuse build and use.
- **Usage:** task-based examples in increasing complexity; select actual common cases. Link exhaustive parameter lists rather than manually duplicating `--help` unless it improves usability.
- **Configuration:** a minimal valid example or table only when useful. Give default, location, purpose, required status and secret handling where applicable.
- **Requirements:** hard minimum, recommended configuration, optional capabilities, and tested environment must be clearly distinct. Use a table only if comparisons matter.
- **Limitations / Safety:** real constraints close to the action they affect. A separate section may collect broader constraints, but does not replace point-of-use warnings.
- **Build from source:** explicitly contributor/developer instructions. Provide working directory, exact toolchain, order and artifact location only when known.
- **Documentation / Support:** link to existing resources, issues or help channels. No invented Discord or roadmap.
- **License:** name and link to actual terms when established; omit or report absence without assigning a license.

## Length and modularity

Practical default: small projects often need 30-100 lines; medium projects 80-200; complex projects can need more. These are editorial heuristics, not targets or limits. Never add filler to reach a line count or delete useful instructions to meet one. If the README turns into a manual, keep quickstart and common operations in the root and move depth to existing documentation with clear links. Create extra docs only when authorized by scope.

A table of contents is optional for long, multi-section documents. GitHub already offers heading navigation. Avoid repeating a back-to-top link after every small section. Prefer a single primary path to start; add alternatives where actually needed.
