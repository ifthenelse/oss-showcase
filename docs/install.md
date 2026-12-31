# Install OSS Showcase

Install from the root of the project where you want to use OSS Showcase. The installer needs Node.js and npm.

| Client | Install or load |
| --- | --- |
| Codex | Run the command below with `-a codex`. In Codex, invoke `$oss-showcase` or ask by name. |
| Claude Code | Use `-a claude-code`. Invoke `/oss-showcase` or ask by name. |
| Continue | Use `-a continue`. Open the project in Continue and ask it to use `oss-showcase`. |
| Cursor | Use `-a cursor`. Open Agent mode and ask it to use `oss-showcase`. |
| Goose | Use `-a goose`. Start Goose in the project and ask it to use `oss-showcase`. |
| Hermes Agent | Use `-a hermes-agent -g` to install into the active user's Hermes skill directory. Ask Hermes to use `oss-showcase`. |
| Aider CLI | Clone the skill and pass its `SKILL.md` with `--read`, as shown below. |
| Ollama | Use Ollama as the model provider in Goose, then use the Goose instructions. |

```sh
npx skills add ifthenelse/oss-showcase --skill oss-showcase -a codex
```

You can install for multiple clients in one command by passing their IDs after `-a`. Restart the agent or open a fresh session if the skill list is cached. Use `npx skills add ifthenelse/oss-showcase --list` to see the skill without installing it. See the [skills CLI agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) for supported paths.

### Aider and Ollama

Clone the skill next to your target working tree. Open Aider from that target project with the skill entry point as read-only context:

```sh
git clone https://github.com/ifthenelse/oss-showcase.git ../oss-showcase-skill
aider --read ../oss-showcase-skill/SKILL.md
```

Then ask: “Use OSS Showcase to review this project and draft a README and demo plan.” If Aider needs a bundled file, add it with `/read-only`, using its path in the skill checkout. Keep references/, scripts/, templates/ and docs/assets/ accessible. Run any required shell steps in the target project's terminal or with Aider's `/run`.

For Ollama, [configure Goose’s Ollama provider](https://docs.ollama.com/integrations/goose), choose a local model that supports tool calling, and run Goose from the target project. The bare `ollama run` command can discuss the supplied Markdown as prompt context. The Goose host provides the skill loader, terminal and file tools needed to execute it.

Follow the skill-specific prerequisites even when your agent can load the instructions. For an agent without native skill discovery, open the skill's `SKILL.md` and provide its companion files from the same checkout.

## Claude plugin marketplace

In Claude Code, or in the Claude Desktop plugin manager with the same marketplace and plugin names:

```text
/plugin marketplace add ifthenelse/oss-showcase
/plugin install oss-showcase@oss-showcase
```

## Release archive or Git checkout (macOS, Linux, Windows with WSL)

Download the source archive from the [latest release](https://github.com/ifthenelse/oss-showcase/releases/latest), or run `git clone https://github.com/ifthenelse/oss-showcase.git` and check out a release tag. From that directory, run:

```sh
sh scripts/install.sh
```

The installer copies the skill to `~/.agents/skills/oss-showcase/` and links it at `~/.claude/skills/oss-showcase/`.

## Manual copy

Copy `SKILL.md`, `LICENSE`, `agents/`, `references/`, `scripts/`, `templates/` and `docs/assets/` into your agent's skill folder, keeping the same structure. For example, `.claude/skills/oss-showcase/` for Claude Code, `.agents/skills/oss-showcase/` for Codex or `.github/skills/oss-showcase/` for GitHub Copilot.
