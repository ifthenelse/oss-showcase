# OSS Showcase

<img src="docs/assets/icon.png" width="300" height="300" alt="OSS Showcase logo">

Agent skill for preparing open source launches with a README, demo, project site, release workflows, package recipes and launch drafts.

[Latest release](https://github.com/ifthenelse/oss-showcase/releases/latest)

## Installation

### Codex marketplace

```sh
codex plugin marketplace add ifthenelse/oss-showcase
codex plugin add oss-showcase@oss-showcase
```

### Claude Code marketplace

Inside Claude Code, run:

```text
/plugin marketplace add ifthenelse/oss-showcase
/plugin install oss-showcase@oss-showcase
```

### Gemini CLI

```sh
gemini skills install https://github.com/ifthenelse/oss-showcase.git --scope workspace
```

### Other agents

In the root of your project, choose the skill directory for your client and clone the repository into it. These are project-level skill directories.

| Agents | Directory |
| --- | --- |
| Cursor, GitHub Copilot, Windsurf, Cline, Amp, Antigravity, OpenClaw and Goose | `.agents/skills/` |
| Continue | `.continue/skills/` |
| Hermes Agent | `.agents/skills/` |

For example, to install in the shared project skill directory:

```sh
mkdir -p .agents/skills
git clone https://github.com/ifthenelse/oss-showcase.git .agents/skills/oss-showcase
```

For Continue, replace `.agents/skills` in both commands with `.continue/skills`. Open a new agent session and ask it to use `oss-showcase`. See the [installation guide](docs/install.md) for Aider and prerequisites.

### Skills.sh

For a reproducible installation, review the publisher and pin a reviewed Git commit. Apply the same review before updating a marketplace plugin.

```sh
npx skills add ifthenelse/oss-showcase --skill oss-showcase
```

## Usage

Open your project and ask the agent to use `oss-showcase` to review it and propose a README and demo plan. In Codex, invoke `$oss-showcase`. In Claude Code, use `/oss-showcase`. The bundled generator and site validator need Python 3.10 or later.

[Project website](https://ifthenelse.github.io/oss-showcase/)
