# OSS Showcase threat model

This review covers the skill source, its marketplace bundle, installation and publication surfaces, and repository workflows. Priorities reflect impact and required access. The public scanner verdicts describe older snapshots and will be reassessed by their providers.

The agent reads a target checkout and external research. A Python renderer turns reviewed facts and templates into a staged Pages artifact. Separate workflows can publish the artifact or create a release. Drafts, templates, media, release credentials and publisher identity cross distinct trust boundaries.

| Priority | Risk and scanner mapping | Mitigation and remaining exposure |
| --- | --- | --- |
| High | E004. The Claude marketplace publisher label differed from the repository owner. A misleading label can influence a user who is deciding whether to install the skill. | Align the marketplace identity with ifthenelse. Verify it against the repository and review the install ref. |
| High | W011 and Gen Agent Trust Hub INDIRECT_PROMPT_INJECTION. External research and checkout content can request execution, disclosure or publication. | Treat research as data, verify claims and commands, and require authorization for external actions. Use synthetic data for demos. |
| High | A reviewed manifest can contain active page elements or an SVG served directly to visitors. Unsafe forms and redirects can transfer users to unreviewed destinations. | Reject automatic redirects, forms and indirect request attributes. Reject active SVG constructs and external SVG references. The validator is a format check. Human review still covers templates, CSS, images and metadata. |
| High | W013. Release credentials and Pages deployment can publish unreviewed material or grant write access to untrusted code. | Keep scoped write permissions in release or deployment jobs, gate them on trusted refs and keep PR jobs read-only. Retain the reviewed Pages manifest and hashes. |
| Medium | W012. A changed upstream tool or skill installation can execute unexpected code in CI or on developer machines. | Pin Actionlint to a reviewed commit and CI actions to SHAs. Verify the bundled skill matches its sources. |
| Medium | Gen Agent Trust Hub DYNAMIC_EXECUTION. Local model wrappers and demo scripts execute commands with the local process privileges. | Supply trusted local commands only. Review demo scripts, sanitize fixtures and keep optional model execution outside required CI. |
| Low | A checksum can prove artifact consistency while private text remains visible in screenshots. | Inspect screenshots and review the allowlist before publication. |

## Verification

The Security audit workflow checks changed Git history for secrets on pull requests and pushes, scans reachable history on schedule, checks GitHub Actions configuration, and compares packaged skill files with the canonical copies.

Public scanner reports from [Snyk](https://skills.sh/ifthenelse/oss-showcase/oss-showcase/security/snyk), [Gen Agent Trust Hub](https://skills.sh/ifthenelse/oss-showcase/oss-showcase/security/agent-trust-hub), and [Socket](https://skills.sh/ifthenelse/oss-showcase/oss-showcase/security/socket).

## Snyk release gate

GitHub release workflows scan the exact commit before publishing. Configure
`SNYK_TOKEN` as a GitHub Actions secret in each repository. The audit can also
run separately by dispatching **Snyk release audit** on the default branch.

The gate scans both skill entry points and their resources from a snapshot of
tracked files. Snyk receives the submitted skill content for analysis. The
workflow prints finding names and scores and fails on high or critical results
(scores of 600 or greater), missing results, and scanner or authentication
errors. Low and medium scores remain visible in the log. This scan does not
refresh the public Skills.sh report.

[Agent Scan JSON format](https://github.com/snyk/agent-scan/blob/v0.7.5/docs/json-output.md) · [Risk scores](https://github.com/snyk/agent-scan/blob/v0.7.5/docs/risks.md#risk-scores)
