# 0002. Release and package scaffolding

- Status: Accepted
- Date: 2026-11-29

## Context

Showcase readers need working ways to install a project. Some repositories already have release and Pages delivery. Others need a starting workflow or package definition that fits the public artifacts the maintainers actually ship.

## Decision

Generate missing manual workflow files, preserve existing delivery, and check remote settings in the guided workflow where local evidence is incomplete. Run an optional checked-in release asset producer before granting the publishing job write access. Create package recipe drafts from verified asset facts tied to an exact release and promote an installation command to the README after its channel is available and the command has been verified.

## Alternatives considered

Generating a full build matrix from project type would make assumptions about toolchains and targets. Publishing packages during routine generation would couple local writes to externally reviewed actions. The selected approach keeps project-specific build logic with the project and publication in the separately authorized delivery step.

## Consequences

The generator remains offline. Maintainers can review workflows and recipe drafts independently from publication. Branch-based Pages and external release delivery still need an explicit check. Packages with native installers or source-build requirements use the corresponding official channel procedure.
