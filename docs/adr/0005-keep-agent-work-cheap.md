# 0005. Keep agent work fast and cheap in tokens

- Status: Accepted
- Date: 2026-12-28

## Context

Agents do most of the development on this repository, so tool schemas, tool output and instruction files all cost tokens in every session. An MCP server adds its tool definitions and often verbose responses to the context; an installed CLI such as `gh` adds only the command and the output it prints, which can be filtered.

## Decision

Prefer an installed CLI over an MCP server for the same operation, and use the MCP server only when no suitable CLI is available. Keep command output and file reads narrow. Weigh runtime, CI minutes and token cost when a change adds a dependency, workflow, model call or instructions, and use the `/engineering:architecture` skill, when installed, for decisions that materially affect them.

This applies to developing the repository. The installed skill's connector order in [execution](../../references/execution.md) is a product behaviour and is unchanged.

## Alternatives considered

- MCP first (the previous rule): typed tools and managed authentication, at a higher context cost.
- CLI only: cheapest, but blocks work on hosts without the CLI or where only a connector has access.

## Consequences

Sessions load fewer tool definitions and less output. Contributors need authenticated CLIs. Revisit if hosts stop loading MCP tool definitions into context.
