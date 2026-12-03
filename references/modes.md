# Operating modes

Invoke `$oss-showcase [mode]` in Codex or `/oss-showcase [mode]` in Claude Code. Start with the default guided mode when your project works and you want help deciding what to prepare. Use `audit` when you only want a review. Stage numbers refer to [stage routing](stages.md).

| Mode | When to use it and what you get |
| --- | --- |
| Guided (default) | Follow the [guided workflow](execution.md#guided-workflow). Plan the showcase, execute the approved steps and track the remainder. |
| `research` | Produce the [market discovery and competitor memo](research.md) and positioning. Include a domain shortlist when it is in scope. |
| `build` or `init` | To prepare the public materials for the first time, run stages 1–9 using the [generation workflow](state.md). Add stage 10 if launch drafts are requested. Build writes locally. Review missing [release and Pages workflows](publishing.md#draft-deployment) before merging. |
| `refresh` | Compare changed code, docs and configuration with the materials the project needs. Preview missing or outdated outputs and reuse current ones. See [how refresh compares inputs and outputs](state.md#refresh-plan). Re-check [release downloads and installation guidance](release-artifacts.md#d-keep-installation-documentation-in-sync) even when no files changed. Write new files or update verified skill-owned outputs. |
| `audit` | Inspect existing surfaces using relevant parts of stages 1 and 4–9. Run read-only checks, use scratch for diagnostics and report severity, evidence, affected paths and fixes. |
| `prepare-release <ref>` | Verify the requested tag or ref and changelog. For shipped tools and apps, follow [artifact detection, build, and signing preparation](release-artifacts.md). Inspect it in a scratch checkout if it differs from the working tree. Update release-specific showcase claims and examples. Keep working install commands and evergreen release links. Refresh the demo if its inputs or displayed version changed. Run affected checks, draft release notes when needed, and generate eligible [package recipes](packages.md#render-recipes-for-portable-binaries) once their release asset facts are verified. |
| `plan [ref]` or `launch` | Review current market research, positioning, landing copy and discovery readiness first. Draft the [channel plan and calendar](distribution.md), tracker and posts in `.agents/showcase/launch/` or the project's existing planning location. When asking for feedback on Reddit, use the [community shortlist and posting checks](reddit-feedback.md). Include eligible [package drafts](packages.md) for apps and CLIs. |
| `publish` | Execute the [approved plan](execution.md#publication) for the named destinations. For binary releases, use the [release publication checks](release-artifacts.md#c-publish-the-release). [Check delivery history](publishing.md#check-before-dispatch) before starting a release or site workflow. Use the [site hosting guide](site-hosting.md) for the selected code host or [channel publication](distribution.md#publish-approved-channel-material) for the selected step. |

For apps and CLIs, `launch --submit-packages <release> <channels>` authorizes only the named [package requests or PRs](packages.md), such as `launch --submit-packages v1.2.0 homebrew,winget`. Review and approval for other distribution remain separate.

## Existing repositories

Scope monorepo facts and fingerprints to the selected package. Preserve existing public documentation, licenses and links. Apply approved changes to existing release or deployment workflows through a pull request. The generator targets a single homepage under `docs/`. For a site the skill does not own, stage a separate preview with matching asset paths for the maintainer.
