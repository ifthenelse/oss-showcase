# Architecture

The same validated public bundle can be deployed through the [supported code hosts](../references/site-hosting.md).

OSS Showcase helps maintainers get a working repository ready to share. The installed skill coordinates market research, branding, public assets and launch planning. Its Python scripts handle deterministic generation, state and validation.

- `SKILL.md` and `references/` describe how the host agent inspects a project, selects a mode and uses optional integrations.
- `scripts/showcase.py` reads the selected profile and shared facts, applies templates and tracks generated files and stage fingerprints. It vendors the standalone validator into the target project.
- `scripts/validate.py` checks the generated site and stages the public manifest and its files for Pages. `templates/pages.yml` is the deployment template for a target project. `templates/release.yml` is the corresponding on-demand GitHub Release template.
- `scripts/distribution.py` uses verified versioned asset metadata to draft portable binary recipes and inserts verified package install commands in the README and site.
- Templates, CLI behavior, shared facts consumed by the generator and generated public paths form the user-facing contract for releases.

## Project artifacts

| Artifact | Role |
| --- | --- |
| `.agents/showcase/research.md` | Dated audience evidence, alternatives, and observed or unmeasured demand. It informs brand and launch decisions. |
| `.agents/product-marketing.md` and `.agents/product-facts.json` | Positioning and evidence-backed facts. The generator consumes the JSON and checks its source references. |
| `.agents/showcase/public.json` | The allowlist and hashes for reviewed Pages files. The validator stages the matching public files. |
| `.agents/showcase/launch/` and `docs/HANDOFF.md` | Channel choices, calendar, drafts, and the approval and progress record. Keep these out of the Pages artifact. |

[Refresh](../references/state.md#refresh-plan) compares the last verified inputs and expected outputs with the current project. Stage fingerprints help identify which inputs changed. The host agent checks whether expected artifacts are missing or stale before proposing a patch. A changed research memo prompts brand and launch review. A changed landing prompts launch review. The agent resolves those decisions through the [guided workflow](../references/execution.md#guided-workflow).

See [contributing checks](../CONTRIBUTING.md#verification), the [threat model](security/threat-model.md) and [release operations](deployment.md).
