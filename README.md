<img src="docs/assets/oss-showcase-lockup.svg" width="520" alt="">

# OSS Showcase

**Your code works. Now you need to show people what it does.**

I built OSS Showcase because I kept getting my code to work and putting it on GitHub, then getting stuck on how to tell people about it. I still had to screenscast a demo, write the instructions or develop a setup wizard, put up a public presentation page, and figure out where to share it. I wanted a set of steps I could reuse for the next project.

OSS Showcase helps your coding assistant take a working open source project from “the code runs” to “here's how to try it.” It reads your repo, helps you work out who it's for and how to describe it, and uses a real example to prepare a README, a demo, and a project site.

If you need more, it can help draf the visual identity, prepare release and website workflows, draft package manager recipes, and draft announcements and pick the right channels and communities for feedback. When the project changes, it checks which materials need updating. It starts with a plan. You choose the steps, edit the drafts, and approve anything before it goes public.

[![CI](https://github.com/ifthenelse/oss-showcase/actions/workflows/ci.yml/badge.svg)](https://github.com/ifthenelse/oss-showcase/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/ifthenelse/oss-showcase)](https://github.com/ifthenelse/oss-showcase/releases/latest)
[![License: MIT](https://img.shields.io/github/license/ifthenelse/oss-showcase)](LICENSE)

[When to use it](#when-to-use-it) · [What it helps with](#features) · [Install](#install) · [Quickstart](#quickstart) · [Demo](#demo) · [Usage](#usage) · [Launch and feedback](#launch-and-feedback) · [Distribution](#distribution) · [Contribute](#contribute)

## When to use it

Use it when someone can already run your code and you still need to explain effectively what it does or how to try it. Use it again when a release changes the way people install or use the project and several materials need updating. If you only need a quick README draft, a single prompt may be enough.

For example, if you've built a command line tool, start with one command and a sample of its output. The README can show how to run it, the demo can show what happens, and the project page can link people to those instructions.

## Features

- **README, demo and project site.** Use real commands and examples from the project. Show the same example in the instructions, the demo, and a page people can visit. See [which code hosts can publish the site](references/site-hosting.md).
- **Release and site workflows.** Prepare a manual GitHub Release workflow and a site workflow for your code host when needed. Reuse existing release and deployment paths.
- **Package recipes.** Draft Homebrew, MacPorts, Scoop and Chocolatey recipes from verified release archives. Put verified package manager commands first in the generated README.
- **Launch planning.** Work out who might use the project, how to describe it, and where to share it. Review any draft announcements before posting.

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

Give the agent the package path in a monorepo and the public site URL if you know it. The first thing you see is a plan for your project and a choice about the first step. For example, say “Use OSS Showcase to help me get this repo ready to share. Start with the README and a demo.” The [Task Counter demo](#demo) shows that interaction.

## Demo

[![Watch OSS Showcase plan a showcase for Task Counter](docs/assets/showcase-demo-poster.png)](docs/assets/showcase-demo.mp4)

On a tiny synthetic Python CLI, Codex CLI and Claude Code CLI propose a showcase plan and pause at the first decision. The Claude desktop clip shows the plan and approval screen. [Reproduce the walkthrough](.agents/showcase/demo/README.md).

[See both terminal GIFs on a fictional project](.agents/showcase/demo/rizz-goblin-panic-button/README.md).

## How it works

1. **Pick what to show.** Decide who the project is for and choose a real example from the code, docs, or tests.
2. **Prepare the materials.** Start from the README and demo, then add a project page or draft an announcement if you need one.
3. **Review before sharing.** Edit the drafts and check the steps someone will follow to try the project. For docs you already maintain, review a proposed patch or a separate draft. Publishing takes a separate approval.
4. **Come back when the project changes.** Compare what changed in the repo with the README, demo, site, and launch materials you still need. Keep examples and recordings that still match the project.

[How approvals work](references/execution.md#guided-workflow) · [Demo guide](references/demo.md) · [Launch planning](references/distribution.md)

## Who does what

Think of OSS Showcase as a small team you can ask for help:
- A developer advocate keeps the work focused on the people you want to reach.
- A technical writer helps make the README easy to follow.
- A developer educator turns a real example into a demo.
- A release engineer prepares the publishing steps.

If you ask for an announcement, the skill uses the approach that fits each channel.

For example, say “Help me prepare the README and a demo for this repo. Start with the command people should try first.” The skill uses the same roles whether your assistant can delegate or works through the steps itself.

[Team roles and what they produce](references/team-roles.md)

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

## Launch and feedback

Start a README or announcement with the problem that led you to build the project, how it helps, and one result people can verify. OSS Showcase gives you an editable draft. It can also suggest communities by project type and help you ask a specific question about what you built.

If you choose Reddit, the assistant checks the community rules and confirms that the account you’ll post from has already joined. You review the draft and approve the post separately.

[Launch planning](references/distribution.md) · [Reddit communities and posting checks](references/reddit-feedback.md)

## Distribution

| Target | What OSS Showcase prepares |
| --- | --- |
| GitHub Release | A manual workflow on the default branch. It can publish GitHub's source archives or attach artifacts and SHA-256 checksums from an existing build script. |
| Project site | A pipeline that stages and publishes the reviewed public files. See the [hosting guide](references/site-hosting.md) for GitHub, GitLab, Bitbucket, Codeberg, Azure Repos, and SourceForge. |
| macOS | Homebrew tap formula and MacPorts Portfile. |
| Linux | Homebrew tap formula for matching Linux binaries. |
| Windows | Scoop manifest and Chocolatey package files for supported ZIP archives. |

For package recipes, the skill needs a tagged release, asset URLs and SHA-256 checksums, and the executable's location inside each archive. Each recipe is a draft for testing and review. The README advertises an install command once the package is available and the command has been verified.

Before starting a release or site workflow, the assistant checks whether that version or site update has already reached the selected destination.

[Workflow details](references/publishing.md#draft-an-on-demand-release-workflow) · [Package formats and inputs](references/packages.md#render-recipes-for-portable-binaries) · [Project site](https://ifthenelse.github.io/oss-showcase/)

## Contribute

From a checkout of this repository, run the local checks:

```sh
scripts/verify
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for development and PR guidance, [architecture](docs/architecture.md) for the package layout, and [SECURITY.md](SECURITY.md) for private vulnerability reporting.
