# Release artifacts and distribution

Use this workflow for projects that ship a CLI, desktop app, mobile app, or tablet app. Scope monorepos to the selected product and shared build inputs. Inspect the selected release's manifests, build scripts, and CI. Check Cargo.toml, package.json, pyproject.toml, Package.swift, Xcode projects, Gradle files, pubspec.yaml, and Tauri or Electron configuration where relevant. Confirm the artifact types, operating systems, and CPU architectures from supported build targets and release configuration.

Record the version and ref, detected artifact types, supported OS and architecture pairs, evidence, and unknowns in the showcase handoff or existing release record. Keep it outside the public site bundle. Track each target's build result, smoke test, signing status, asset name, checksum, public URL, and verification result. Record each distribution channel and its approval status.

## A. Build and verify

- Use the project's build commands for every supported OS and CPU architecture. Prefer native CI runners. If you cross-compile, smoke-test the artifact on the target OS and architecture.
- Test each artifact on a clean target environment before publication. For CLIs, check version, help, and an offline command where supported. For apps, install and launch on a suitable runner, device, or supported emulator. Check final signed files before upload. Report any missing or untested targets and why.
- Use stable asset names such as `tool-linux-arm64.tar.gz` in the form `<name>-<target>.<ext>`. Keep the version in the release tag. Generate `SHA256SUMS` from the exact files to publish after packaging, signing, and notarization. Identify which files can be installed directly and which are for store upload or testing.

## B. Signing and channels

When planning new signing work, ask the applicable questions in this order, one at a time. Wait for the maintainer's answer before asking the next.

1. Do you have an Apple Developer Program account for signing macOS, iOS, and iPadOS builds and notarizing direct macOS distribution?
2. Do you have a Windows code-signing certificate or Azure Trusted Signing?
3. Do you have Google Play Console access and an Android keystore?

Show the relevant destinations before creating or publishing anything.

| Artifact type | Channels to present |
| --- | --- |
| CLI | GitHub Releases, Homebrew starting with the project's own tap, Scoop and WinGet on Windows, the relevant language registry such as crates.io, npm, or PyPI, and a Linux package where practical. |
| Desktop | Signed and notarized macOS download, signed Windows installer, and AppImage or a deb or rpm package on Linux. |
| Mobile and tablet | TestFlight and App Store for iOS and iPadOS, and Google Play for Android phones and tablets. |

Prepare signing steps in the release workflow that consume repository secrets and run only for the corresponding release jobs. Tell the maintainer which secret names the workflow expects and what each is for. Ask whether the secrets are configured. Never request, read, print, or store certificates, keys, passwords, or tokens. The maintainer creates the secrets. Obtain explicit approval for each named store, registry, tap, or listing before submitting, publishing, or creating it. Record each channel as approved and live, approved and pending, or not approved.

If a signing secret is missing, skip that signing step. Ship the tested unsigned GitHub artifact where the approved distribution path allows it. Document its unsigned status and expected first-run warning or restriction. Where signing is required for installation or submission, record the blocker and keep the channel pending. Label unsigned builds that can only be inspected as such.

[macOS notarization](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution/) · [Android app signing](https://developer.android.com/studio/publish/app-signing)

## C. Publish the release

1. Before dispatch, check the manifest version, tag and its commit, existing release assets, and in-flight workflows. Reuse an existing matching release and its verified assets. For a mismatch or partial release, report the discrepancy and follow the project's recovery policy with maintainer approval. Never duplicate a release, move its tag, or replace its published assets.
2. Use the project's approved on-demand workflow to publish tested artifacts for all supported targets and the checksum file. Sign where credentials and signing support are confirmed. If targets are missing, report each one and obtain approval for the reduced release scope before dispatch. Changes to existing release or deployment workflows require explicit maintainer approval and a pull request. Follow repository version and commit rules.
3. After publishing, follow redirects and verify a final HTTP 200 on every asset URL. Check downloaded files against the published checksums. Run at least one downloaded binary on its target OS. For app-only releases, install and launch at least one downloadable app where available, or record the unavailable check. Record every published asset with its URL and verification result.

[Linking to GitHub Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/linking-to-releases) · [Check before dispatch](publishing.md#check-before-dispatch)

## D. Keep installation documentation in sync

Update the GitHub Release notes, README, and GitHub Pages or the chosen public site from the same verified release record. For maintainer-owned files, stage the edits for review and apply them only when authorized. Publish note edits through the release publication approval.

The README and site follow the [page format](state.md#page-format): update only their version and install commands. Put the requirements, download table and build steps below in the installation document they link to.

1. Add **Requirements** covering software and hardware, including platform, architecture, minimum OS, dependencies, and resources where verified.
2. In **Installation**, list the install commands for the live distribution channels before downloads and source builds. Run each command or reuse matching release and platform evidence. [Verify installation for publication](state.md#verify-installation-for-publication). Report failed or unverified entries in the handoff and keep them and non-live channels out of published instructions.
3. Add a **Download the latest version** table with a `https://github.com/<owner>/<repo>/releases/latest/download/<asset>` link per verified OS and architecture, plus a link to Releases. Check the tag-specific asset URL for the release under review and separately verify that each stable URL serves the intended current release. An asset can exist under the tag while its stable link is broken. Report missing targets. State signing and notarization status per target, and any verified first-run warnings for unsigned downloads. Store-only channels use their verified store install routes.
4. Put **Build from source** last when supported. List prerequisites before the commands and include the clone and ref, build steps, output path, and startup check. [Build from source instructions](state.md#installation)

Check final HTTP 200 responses for all installation links. Compare downloads and install commands across the three surfaces. On every refresh, re-check even when the repository diff is empty. Stage fixes together in the same PR when authorized, including the release note draft so the corresponding GitHub note edit can be approved separately. Verify all published surfaces again after publication.

## Final report

Report the targets built and smoke-tested, their signing or notarization status, published assets and URLs, verification results, channel statuses, and skipped work with reasons. List the decisions and actions only the maintainer can take, including creating the named secrets and approving specific channels.
