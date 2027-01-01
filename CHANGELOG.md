# Changelog

## 0.6.0 (2027-01-01)

- Harden local skill installation or publication and add a security audit workflow.
- Add a Codex plugin marketplace and native installation guidance.
- Refresh the social image.

## 0.5.1 (2026-12-31)

- Document installing OSS Showcase across coding agents, including Aider.
- Refresh the project landing page and add a compact site icon.

## 0.5.0 (2026-12-22)

- Generate a short README and project site: name, latest version, description, installation commands and first command. Demos, sections and results now render only through template overrides.
- Add `version`, `service` and `install_guide` facts, and show `package_installs` on the project site.
- Ask who the audience is, beginners or power users, when the session and project do not say.
- List install commands for the five most used coding agents for agent skills, and shorten this repository's own README and site.

- Require user review and confirmation of the final material and verification results before publishing, including package submissions.
- Remove the maintainer benchmark that called the paid OpenAI and Anthropic APIs, along with its weekly workflow.
- Add maintainer KPI evals that run on a local open model and score drafts with deterministic checks.

- Guide release artifact detection, builds and smoke tests across supported targets, signing and channel approvals, and verified release publication.
- Keep release downloads and installation instructions aligned across the README, project site, and release notes on every refresh.

## 0.4.1 (2026-11-30)

- Document every supported installation method and platform in the README, project site, and previews. Apply the same installation review to target projects.
- Verify each advertised installation method for the exact release and report confirmed failures through GitHub Issues.
- Put verified source builds last in the README and site installation lists, with prerequisites, build steps, and a startup check.

## 0.4.0 (2026-11-29)

- Lead public copy with a real need, shortlist Reddit feedback communities, and check membership before posting.
- Compare expected outputs on refresh, check release and site history before dispatch, and brief specialist agents with only the context they need.
- Explain launch feedback, refresh, and publication checks in the README, reference guides, and project site.
- Keep maintainer names out of newly drafted README copy while preserving existing attribution.
- Refresh the repository's preview copy and site title to reflect current launch and refresh features.

## 0.3.0 (2026-11-29)

- Add documentation site pipelines for GitLab, Bitbucket, Codeberg, Azure Repos and SourceForge.
- Draft missing on-demand GitHub Release and Pages workflows while preserving existing delivery paths.
- Generate Homebrew, MacPorts, Scoop and Chocolatey recipes for verified portable release archives.
- Present verified package manager installation commands before download and source instructions in generated READMEs.
- Explain when to use OSS Showcase, what happens on the first run, and how to prepare materials for sharing. Cover requirements, workflows, and package recipes in the README and site.
- Clarify the full workflow in the README and skill description.
- Assign specialist roles to documentation, demos, review, release, and social outreach.

## 0.2.2 (2026-11-27)

- License OSS Showcase under MIT and include the license in shell installations.
- Clarify installation, the first approval, and what the recorded demo shows in the packaged README.

## 0.2.1 (2026-11-26)

- Keep existing project files and workflows read-only across all showcase modes. The generator updates a file only when its ledger confirms a prior write and the file still matches that write.
- Point evergreen installation and launch guidance to the latest GitHub release.
- Match showcase copy to the target project's documentation language by default and honor explicit language overrides.
- Explain how to proceed when a manual release would reuse a tag that belongs to a different commit.

## 0.2.0 (2026-11-26)

- Guide launch work through an ordered plan with per-step approvals and a handoff file for unfinished steps. Use native approval prompts and session tasks where the host supports them.
- Start with market and competitor research, then set the brand direction before refreshing the README. Review the project site's copy, SEO, GEO, and AEO before planning launch posts and dates.
- Refresh the OSS Showcase README and project site with the Otto S logo kit and demonstrations recorded in real agent clients.
- Smoke-test the installed skill in CI. Publish project releases on demand from a verified commit on `main`.

## 0.1.0 (2026-11-25)

Initial release of OSS Showcase, an Agent Skill for preparing a project's public presentation from repository evidence.

- Build or refresh a README and static project site from shared facts. Validate the files staged for GitHub Pages.
- Review an existing showcase in audit mode, or prepare release and launch materials for review.
- Use `publish` for an approved GitHub Pages deployment and verify its HTTPS URL before updating the repository homepage.
- Install with the skills CLI, or use the shell installer to copy the skill's resources without checkout metadata and local dotfiles.

See the [quickstart and supported modes](https://github.com/ifthenelse/oss-showcase#install) and the [project site](https://ifthenelse.github.io/oss-showcase/).
