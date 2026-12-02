# Stage state and deterministic generation

Run commands from the repository root. Set `showcase_skill` to the resolved skill folder and use Python 3.10 or later.

## Facts and evidence

Use `.agents/product-facts.json` for evidence, `.agents/product-marketing.md` for positioning and `.agents/brand-guidelines.md` for visual and voice decisions. Initialize missing files from the corresponding templates and reuse approved assets under `docs/assets/`. Use the profile matching the project's primary user entry point. Populate the facts JSON with a verified summary, setup, example and optional observed result. Start the summary with the situation or problem that made the tool necessary and explain how it helps. Use evidence or the maintainer's own account for the need. Keep maintainer names out of generated README copy. Preserve existing credits and attribution in files the project already maintains. Keep general positioning and wording decisions in the two Markdown context files. Use `sections` objects with `title` and `body`, adapted from the profile. Map keys `summary`, `setup`, `example`, `result` (if present), and each section title to arrays of existing repository-relative evidence paths. Inspect the actual content and record exact line, test, commit or output provenance in the context files where helpful. The script checks that listed files exist. It cannot assess truth.

Use `assets` entries like `"social": {"path": "assets/social.png", "alt": "Project name and tagline"}`. Roles are `logo`, `favicon`, `social`, `demo` and `poster`. For a demo also include a `caption` that describes the action and result. Files belong under `docs/assets/`. Record `release` for a showcase tied to a specific release. Use GitHub's `/releases/latest` link for evergreen installation guidance. Use the selected language for README and site copy, captions, metadata, release and launch drafts, and handoffs. Set the facts `lang` and localize the `quickstart`, `repository`, and `demo` labels. Localize fixed visible and accessible template text using new overrides or a separate preview. Preserve commands and code examples. For a package command that is publicly available and verified, add `package_installs` entries with a translated `label` and an exact `command`, and set `evidence.package_installs` to repository evidence paths. Render these under the localized `installation` label before download and source instructions. Keep the existing `setup` and `example` for fallbacks and usage. Put `${package_installs}` before the quickstart in a README template override.

## Installation

Include an Installation section in the README and public project site when people need to install the current release. Inventory every verified method across supported operating systems and note architectures, environments, or runtimes where they affect the instructions. Use release assets, published packages, installers, app listings, and working commands as evidence. For each method, give the supported platforms, prerequisites, and a command or authoritative link. Preserve working paths when refreshing and remove obsolete ones.

Use measured adoption to put the most used method first when available. Otherwise use the conventional order for that project and audience. For apps and CLIs, put verified package manager commands before standalone archives and source builds. For agent skills, start with the documented installer or CLI. Put fallback paths last. Draft recipes and proposed channels belong in the release plan until they are available and verified. Use the same coverage and ordering on both public surfaces. For projects with only a hosted entry point, document how to access it.

### Build from source

When the project supports building and installing the tool from a checkout, put **Build from source** last in the Installation section of both the README and public site. Use the build instructions, manifests, scripts, and CI for the selected release to confirm the supported platforms and find the required tools and libraries. List the prerequisites before the commands, including required versions and platform-specific dependencies. Use the project's terminology in the selected document language.

Show the clone URL and release tag or ref, the directory to enter, any dependency setup, and the exact build commands. Explain where the build puts the tool and how to install or run it. Include a short check that exercises the built tool. If the project runs directly from its source files and has no supported build step, describe the checkout method as appropriate. For a generated preview, use reviewed README and site template overrides if the default templates cannot show the full command sequence under Installation.

Follow the [installation checks](#verify-installation-for-publication) from a clean clone of the specified ref. Test the build as well as running the resulting tool on each platform you plan to advertise.

### Verify installation for publication

Check each method in the Installation section against the exact release or ref the instructions describe. Reuse a previous passing result for the same version, install steps, artifact or channel, and advertised platform or architecture if those inputs still match. A check on the default branch, an older version, or a different environment does not cover a new release. Record the release, resolved artifact or commit, method, platform and architecture, commands, result, and evidence in the handoff or existing release record. Include a CI run link when available.

For each uncovered combination, follow the proposed installation steps in a clean test environment and check that the installed product starts or completes its documented first task. Use the actual package or download for the selected version. When a channel only becomes available after release, keep its installation instructions pending until you can test that channel. Mark missing environments or access as unverified and report the specific gap.

Keep failed and unverified entries out of the published Installation section for the affected platforms. Continue with the verified entries. For a confirmed failure, search the target project's GitHub issues for an existing match and reuse its URL. If none exists, open an issue when authorized. Include the release, method, platform and architecture, reproduction steps, expected and actual results, and relevant sanitized logs or CI links. Report the issue URL in the handoff. If GitHub Issues is unavailable or authorization is pending, retain the issue draft and report the blocker. A missing test runner is a verification gap.

## Refresh plan

Start with a delta. Identify the last verified ref or stored stage fingerprints and compare them with the current code, docs, and configuration. Then inventory the expected README, demo, site, and release or launch outputs for the requested profile and scope. Record each missing or outdated output, the changed source or requirement behind it, and the smallest patch. List verified outputs that can be reused. If a baseline is missing, record it as unknown and compare against the current evidence instead.

Treat stage inputs as read-only evidence. A stale fingerprint identifies material to review. Use `preview` in a fresh scratch directory, then update only verified skill-owned outputs. Leave a separate draft for changes to existing project files. Preserve hand-maintained README and site sections, working install commands, existing publication settings and verified assets. Carry forward evergreen release links as tags change. Preserve existing build and test logic. Use the [release artifact workflow](release-artifacts.md) for approved changes to release or deployment workflows. Report changes that would require altering project behavior as follow-up work.

Keep `.agents/showcase/stages.json` current using the supplied example. Declare exact repo-relative file paths, including optional source paths that may appear later. In a monorepo include only the selected package and relevant shared inputs. Discover new stage inputs from the current source tree and add them to the spec before checking status. Keep package manifests, entry points, tests and lockfiles in appropriate input sets.

```sh
python3 "$showcase_skill/scripts/showcase.py" status .agents/showcase/stages.json
python3 "$showcase_skill/scripts/showcase.py" record .agents/showcase/stages.json demo
```

Record after a successful review, never merely to clear a stale flag. Compare the declared input and output digests in `.agents/showcase/state.json` to find the changed files. Track creative outputs and tool or template revisions as relevant. For a tool or skill revision that lives outside the repo, capture its version or resource digest in a local stage-input file. An already approved mark is a brand input for derived variants. Track the actual logo, favicon and preview paths consumed by the presentation. Remove optional example outputs from the stage spec when the project does not use them. Demo inputs should include fixture, recording recipe, tool versions, displayed release if any and affected entry points. Keep prose-only edits outside the recording fingerprint. A source change calls for checking the affected scenario, then keeping the existing recording when the observable result remains accurate. Missing or edited output requires review before accepting its hash.

For eligible releases, [check the published installation surfaces](release-artifacts.md#d-keep-installation-documentation-in-sync) on every refresh, including when fingerprints match. Keep the release and target inventory in the handoff.

## Render and review

Set the verified public URL and select the [site hosting provider](site-hosting.md) before generating a deployment pipeline.

```sh
python3 "$showcase_skill/scripts/showcase.py" plan
python3 "$showcase_skill/scripts/showcase.py" apply
python3 .agents/showcase/validate.py
```

Use `--keep-readme` on both plan and apply for a hand-maintained README. Plan and apply preserve recognizable Pages and GitHub Release workflows at any filename, including ones generated by the skill. Also inspect active release and Pages settings before scaffolding. Use `--keep-workflow` for existing Pages delivery not evident in the workflows directory and `--keep-release-workflow` for an externally managed or custom release path. Conflicts with other hand-maintained files stop the render before output writes. Use `preview` with a fresh scratch destination to review candidates for manual reconciliation.

For project-specific design, create template overrides at unused paths under `.agents/showcase/templates/` or use a separate draft when an override already belongs to the project. Keep the output and validation contract. Use the existing site as read-only evidence when the starter cannot represent it.

The plan compares content hashes. Apply serializes writers, writes files atomically and preserves the last generated hash after each write. Identical output is left untouched and does not establish ownership. Only hashes recorded after a successful generator write establish ownership. Earlier ledgers may include hashes of pre-existing files, so those hashes are insufficient for overwrites. Public files removed from the artifact manifest, such as a disabled `llms.txt`, are retained on disk and reported if previously generated. Report obsolete paths to the maintainer when the repo serves `docs/` directly. Inspect an abandoned write lock before removing the empty lock directory after an interrupted run.

Validate the final Git diff and inspect public artifacts before finishing. Approval of generated bytes is reflected in the manifest's hashes, so apply only to content that passes review. The deterministic validator checks the generated static contract and a few obvious secret patterns. Use the stage gates for copy, accessibility, external link behavior, runtime truth, media contents and secrets.
