<img src="docs/assets/oss-showcase-lockup.svg" width="520" alt="">

# OSS Showcase

**Your code runs. Give people a quickstart, a demo, and a project site they can trust.**

OSS Showcase is an Agent Skill for maintainers with a working GitHub project. It reads the repo, checks claims against code and tests, and proposes a plan you can review before it changes files.

[![CI](https://github.com/ifthenelse/oss-showcase/actions/workflows/ci.yml/badge.svg)](https://github.com/ifthenelse/oss-showcase/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/ifthenelse/oss-showcase)](https://github.com/ifthenelse/oss-showcase/releases/latest)
[![License: MIT](https://img.shields.io/github/license/ifthenelse/oss-showcase)](LICENSE)

[Features](#features) · [Install](#install) · [Quickstart](#quickstart) · [Demo](#demo) · [Usage](#usage) · [Distribution](#distribution) · [Contribute](#contribute)

## Features

- **README, demo and project site.** Ground the quickstart and feature claims in repository files and tests. Record a reproducible demo and stage a static site for GitHub Pages.
- **Release workflows.** Prepare manual GitHub Release and Pages workflows when the target repository needs them. Reuse existing release and deployment paths.
- **Package recipes.** Draft Homebrew, MacPorts, Scoop and Chocolatey recipes from verified release archives. Put verified package manager commands first in the generated README.
- **Launch planning.** Research alternatives, choose channels, and draft posts and a calendar for review.

## Install

With Node.js and npm available, run this from the project you want to showcase:

```sh
npx skills add ifthenelse/oss-showcase --skill oss-showcase
```

Choose Codex, Claude Code, GitHub Copilot or another compatible agent when prompted. The bundled generator and site validator require Python 3.10 or later. Demo recording and publishing may require additional tools or authenticated services, depending on the target.

To use a downloaded copy, unpack the [latest tagged release](https://github.com/ifthenelse/oss-showcase/releases/latest) and run `sh scripts/install.sh` from the extracted directory. The installer copies the skill into `~/.agents/skills/oss-showcase/` and creates a Claude Code link. Check the [changelog](CHANGELOG.md) and the release tag for what is available in each version.

## Quickstart

Open an agent session in the project you want to showcase.

| Agent | How to start |
| --- | --- |
| Codex | `$oss-showcase` |
| Claude Code | `/oss-showcase` |
| GitHub Copilot or another compatible agent | “Use OSS Showcase on this repository.” |

Give the agent the package path in a monorepo and the public site URL if you know it. The first result is an ordered plan for your repository and a prompt for the first step. The [Task Counter demo](#demo) shows that interaction.

## Demo

[![Watch OSS Showcase plan a showcase for Task Counter](docs/assets/showcase-demo-poster.png)](docs/assets/showcase-demo.mp4)

On a tiny synthetic Python CLI, Codex CLI and Claude Code CLI propose a showcase plan and pause at the first decision. The Claude desktop clip shows the plan and approval screen. [Reproduce the walkthrough](.agents/showcase/demo/README.md).

[See both terminal GIFs on a fictional project](.agents/showcase/demo/rizz-goblin-panic-button/README.md).

## Guided showcase workflow

1. **Find the angle.** Identify the audience, compare alternatives, and choose a message the code can support. [Market discovery](references/research.md)
2. **Make it tangible.** Set the visual direction, prepare the README, and record a real run on a safe fixture. [Branding](references/branding.md) · [Demo recording](references/demo.md)
3. **Stage the project site.** Generate HTML, CSS, and a sitemap with bundled Python tools. Verify copy, discovery metadata, and the files allowed into the Pages build. [Generation](references/state.md) · [SEO, GEO, and AEO](references/publishing.md#discovery)
4. **Plan the announcement.** Pick channels and dates, draft the posts, and verify the live site before sending traffic. [Launch distribution](references/distribution.md)

Use **Accept once** for one local step, **Always accept** for the remaining eligible local steps, or **Cancel** to skip the current step. Tasks appear in the client when supported. The handoff tracks unfinished work, and deploys and posts require separate confirmation. Existing project files stay read-only unless the skill can verify that it created them and they still match its last write. Existing project logic and workflows stay read-only. [Execution and approvals](references/execution.md)

## Usage

| Goal | Mode |
| --- | --- |
| Review a README or site in read-only mode | `audit` |
| Verify audience, alternatives, and positioning | `research` |
| Review what changed and refresh stale showcase material | `refresh` |
| Verify a release and prepare eligible package recipes | `prepare-release <ref>` |
| Draft a channel plan, calendar, and posts | `launch` |
| Publish to an approved destination | `publish` |

See [all operating modes](references/modes.md) and [optional integrations](references/integrations.md).

## Distribution

| Target | What OSS Showcase prepares |
| --- | --- |
| GitHub Release | A manual workflow on the default branch. It can publish GitHub's source archives or attach artifacts and SHA-256 checksums from an existing build script. |
| GitHub Pages | A manual workflow that stages the reviewed public files. Branch-based or external deployments can use their current path. |
| macOS | Homebrew tap formula and MacPorts Portfile. |
| Linux | Homebrew tap formula for matching Linux binaries. |
| Windows | Scoop manifest and Chocolatey package files for supported ZIP archives. |

For package recipes, the skill needs a tagged release, asset URLs and SHA-256 checksums, and the executable's location inside each archive. Each recipe is a draft for testing and review. The README advertises an install command once the package is available and the command has been verified.

[Workflow details](references/publishing.md#draft-an-on-demand-release-workflow) · [Package formats and inputs](references/packages.md#render-recipes-for-portable-binaries) · [Project site](https://ifthenelse.github.io/oss-showcase/)

## Contribute

From a checkout of this repository, run the local checks:

```sh
scripts/verify
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for development and PR guidance, [architecture](docs/architecture.md) for the package layout, and [SECURITY.md](SECURITY.md) for private vulnerability reporting.
