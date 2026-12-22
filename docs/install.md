# Other ways to install OSS Showcase

The [README](../README.md) lists the one-command installs. The bundled generator and site validator require Python 3.10 or later. Use one method per environment to avoid duplicate entries.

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
