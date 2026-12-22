# 0004. Evaluate with a local open model

- Status: Accepted
- Date: 2026-12-22

## Context

The weekly benchmark called paid OpenAI and Anthropic APIs and cost more than
its results were worth. The maintainer wants KPIs from an open model on a small
computer, chosen as a Raspberry Pi 5 with 16 GB.

## Decision

Generate drafts with a local Ollama model on a schedule on that computer and
score them with deterministic checks. CI only tests the scoring code.

## Alternatives considered

- Keep the paid APIs: closer to real agent behavior, but too costly.
- Grade with a local model: covers editorial quality, but a small judge is slow and unreliable.
- A self-hosted Actions runner: shows results in GitHub, but risks running pull request code on the device.

## Consequences

Scores are comparable only on one model and hardware setup, and they measure the
skill text, not tool execution. Results stay on the device.
