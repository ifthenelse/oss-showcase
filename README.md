# OSS Showcase

<img src="docs/assets/icon.png" width="300" height="300" alt="OSS Showcase logo">

Agent skill for preparing open source launches with a README, demo, project site, release workflows, package recipes and launch drafts.

[Latest release](https://github.com/ifthenelse/oss-showcase/releases/latest)

## Installation

[Find OSS Showcase on Skills.sh](https://skills.sh/ifthenelse/oss-showcase/oss-showcase).

Run one command from your project directory with Node.js 22.20 or later and npm. The Skills.sh command prompts you to select an agent. The other commands target a specific client.

| Install via | Command |
| --- | --- |
| Skills.sh | `npx skills add ifthenelse/oss-showcase --skill oss-showcase` |
| Claude Code | `npx skills add ifthenelse/oss-showcase --skill oss-showcase -a claude-code` |
| Cursor | `npx skills add ifthenelse/oss-showcase --skill oss-showcase -a cursor` |
| Codex | `npx skills add ifthenelse/oss-showcase --skill oss-showcase -a codex` |
| GitHub Copilot | `npx skills add ifthenelse/oss-showcase --skill oss-showcase -a github-copilot` |
| Windsurf | `npx skills add ifthenelse/oss-showcase --skill oss-showcase -a windsurf` |
| Gemini CLI | `npx skills add ifthenelse/oss-showcase --skill oss-showcase -a gemini-cli` |
| Cline | `npx skills add ifthenelse/oss-showcase --skill oss-showcase -a cline` |
| Amp | `npx skills add ifthenelse/oss-showcase --skill oss-showcase -a amp` |
| Antigravity | `npx skills add ifthenelse/oss-showcase --skill oss-showcase -a antigravity` |
| OpenClaw | `npx skills add ifthenelse/oss-showcase --skill oss-showcase -a openclaw` |
| Hermes Agent | `npx skills add ifthenelse/oss-showcase --skill oss-showcase -a hermes-agent --global` |
| Continue | `npx skills add ifthenelse/oss-showcase --skill oss-showcase -a continue` |
| Goose | `npx skills add ifthenelse/oss-showcase --skill oss-showcase -a goose` |

Hermes Agent uses a global install in its active profile. Open or reload your agent in the target project and ask it to use `oss-showcase`. In Codex, you can invoke `$oss-showcase`. For GitHub Copilot, use an [Agent Skills-compatible client](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills).

The client list includes the ten featured on the [Skills.sh homepage](https://skills.sh), plus Hermes Agent, Continue and Goose.

[Aider, manual installation and prerequisites](docs/install.md)

## Usage

Open your project and ask the agent to use `oss-showcase` to review it and propose a README and demo plan. In Codex, invoke `$oss-showcase`. In Claude Code, use `/oss-showcase`. The bundled generator and site validator need Python 3.10 or later.

[Project website](https://ifthenelse.github.io/oss-showcase/)
