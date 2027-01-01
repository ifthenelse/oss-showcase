# Install OSS Showcase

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

For Continue, replace `.agents/skills` in both commands with `.continue/skills`. Open a new agent session and ask it to use `oss-showcase`. See the [installation guide](install.md) for Aider and prerequisites.

### Skills.sh

For a reproducible installation, review the publisher and pin a reviewed Git commit. Apply the same review before updating a marketplace plugin.

```sh
npx skills add ifthenelse/oss-showcase --skill oss-showcase
```

### Aider

Clone the skill next to your target working tree. Open Aider from that target project with the skill entry point as read-only context:

```sh
git clone https://github.com/ifthenelse/oss-showcase.git ../oss-showcase-skill
aider --read ../oss-showcase-skill/SKILL.md
```

Then ask: “Use OSS Showcase to review this project and draft a README and demo plan.” If Aider needs a bundled file, add it with `/read-only`, using its path in the skill checkout. Keep references/, scripts/, templates/ and docs/assets/ accessible. Run any required shell steps in the target project's terminal or with Aider's `/run`.

Follow the skill-specific prerequisites even when your agent can load the instructions. For an agent without native skill discovery, open the skill's `SKILL.md` and provide its companion files from the same checkout.
