# Install OSS Showcase

[Skills.sh listing](https://skills.sh/ifthenelse/oss-showcase/oss-showcase)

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

### Aider

Clone the skill next to your target working tree. Open Aider from that target project with the skill entry point as read-only context:

```sh
git clone https://github.com/ifthenelse/oss-showcase.git ../oss-showcase-skill
aider --read ../oss-showcase-skill/SKILL.md
```

Then ask: “Use OSS Showcase to review this project and draft a README and demo plan.” If Aider needs a bundled file, add it with `/read-only`, using its path in the skill checkout. Keep references/, scripts/, templates/ and docs/assets/ accessible. Run any required shell steps in the target project's terminal or with Aider's `/run`.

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
