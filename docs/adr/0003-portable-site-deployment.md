# 0003. Portable site deployment

- Status: Accepted
- Date: 2026-11-29

## Context

The static site generator already accepts a project site URL independently of the source repository URL, but it previously produced a GitHub Pages workflow for every repository.

## Decision

Reuse the validated public bundle across GitHub, GitLab, Bitbucket Cloud, Codeberg, Azure Repos and SourceForge. Select a pipeline by repository host, with an explicit provider for self-hosted instances. Keep source and site addresses separate. Preserve existing workflows; expose a preview for manual integration when a root pipeline file is already in use. Keep service configuration, credentials and deployment decisions outside the generator.

## Consequences

Each starter has provider-specific infrastructure and access requirements. Azure Repos uses a separate Azure Static Web App. SourceForge uses an external Jenkins runner. The generator can be tested without authorizing a deployment or visiting the site.
