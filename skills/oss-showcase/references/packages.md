# Package distribution

Run this stage in launch mode for applications and CLIs. In prepare-release mode validate release assets and prepare or refresh package definitions. In audit mode inspect and report only. Treat `launch --submit-packages <release> <channels>` as a request to prepare eligible submissions or pull requests for review for the named release and channels. Example: `launch --submit-packages v1.2.0 homebrew,winget`. The plain `launch` mode prepares drafts. Show the exact submission and obtain confirmation before sending it. Use the active client's approval flow when a tool requires one.

## Select channels

Confirm supported operating systems and CPU architectures from CI, release assets and documentation. Verify submission policy, access, ownership and package type on the official channel at execution time. Select appropriate package managers for the supported systems.

| Platform | Channels and submission path |
| --- | --- |
| macOS | Start with a project Homebrew tap for a portable executable. Draft a MacPorts Portfile when it serves the audience. Consider Homebrew Core for eligible source-built software and Cask for eligible prebuilt applications. |
| Windows | Start with Scoop for portable ZIPs. Draft Chocolatey packaging for the same ZIPs when useful to the audience. Consider WinGet for an eligible installer or portable artifact, using WinGet Create or the official PR path. |
| Linux | Reuse the Homebrew tap for verified Linux binaries. Consider Flathub for desktop apps, Snap for compatible apps or CLIs, and distro-specific routes such as a Debian RFP or Arch AUR package when the audience warrants them. |
| Ecosystem | Prefer an established native registry such as npm, PyPI or crates.io where it already provides the normal install path. Verify existing metadata. |

[Homebrew formula guide](https://docs.brew.sh/Formula-Cookbook) · [MacPorts guide](https://guide.macports.org/) · [Scoop app manifests](https://github.com/ScoopInstaller/Scoop/wiki/App-Manifests) · [Chocolatey packaging](https://docs.chocolatey.org/en-us/create/create-packages/) · [WinGet submission](https://learn.microsoft.com/en-us/windows/package-manager/package/)

## Render recipes for portable binaries

Populate `package_distribution` in `.agents/product-facts.json` after checking the exact GitHub release, downloading and hashing its public archives, and inspecting the executable paths. Record evidence paths in `evidence.package_distribution`. Use only supported systems. Select managers by the artifact type and audience. A source archive without a prebuilt binary needs the channel's native source-build recipe. An installer or a package with additional runtime integration needs the appropriate channel-specific installer steps. Use those channels' official tools when the portable-archive starter cannot represent the software.

This example shows the shape of a two-platform matrix. Replace the archive paths, checksum values and license URL with verified values. List each supported architecture separately.

```json
{
  "name": "sample-cli",
  "command": "sample",
  "version": "1.2.3",
  "tag": "v1.2.3",
  "license": "MIT",
  "license_url": "https://github.com/example/sample-cli/blob/v1.2.3/LICENSE",
  "managers": ["homebrew", "macports", "scoop", "chocolatey"],
  "assets": [
    {
      "os": "macos",
      "arch": "arm64",
      "file": "sample-macos-arm64.tar.gz",
      "extract_dir": "sample-macos-arm64",
      "bin": "sample",
      "sha256": "<verified SHA-256>"
    },
    {
      "os": "windows",
      "arch": "x86_64",
      "file": "sample-windows-x64.zip",
      "bin": "sample.exe",
      "sha256": "<verified SHA-256>"
    }
  ]
}
```

Use `macos`, `linux` and `windows` for `os`. Use `arm64`, `x86_64` and, for Windows, `x86` for `arch`. Omit `extract_dir` if the binary path is relative to the extraction root. The MacPorts starter expects a tar.gz archive. Windows starters expect ZIPs. The Homebrew starter is a formula for a project tap. It does not establish Homebrew Core eligibility. The Chocolatey starter requires `license_url`.

```sh
python3 "$showcase_skill/scripts/showcase.py" packages --dry-run
python3 "$showcase_skill/scripts/showcase.py" packages
```

Recipes are generated under `.agents/showcase/launch/packages/<manager>/`, independently of the site. The generator uses the recorded checksums offline. It does not fetch assets, publish packages or modify a packaging repository. When a maintainer has edited a recipe, create a separate draft for comparison. Keep package commands out of public installation guidance until the claimed package is available and the install command is verified for the exact release and platform using the [installation checks](state.md#verify-installation-for-publication).

## Verify and submit

1. Resolve the exact public release and upstream origin. Verify license, package ownership, version, architectures, fixed artifact URLs, publisher-required signing and SHA-256 hashes from actual artifacts. Never submit placeholder manifests. For a previously listed product, follow the existing package's update path.
2. Search the destination registry and open requests or PRs for equivalent package identifiers, release versions and submission scope. Reuse an existing open request. Record its URL. Avoid duplicates when rerunning or resuming after a timeout.
3. Render eligible starters and prepare the submission text, test commands and declared destination in `.agents/showcase/launch/packages/`. Invoke the destination's official validator. Test installation and a version or startup smoke check on a representative clean supported environment. Test upgrade or uninstall where the destination requires it. Report unverified architectures and skip submission where required validation is missing.
4. For the explicitly authorized channels, submit only where the release is eligible, tests are adequate and the active client exposes a supported write route. Prefer the GitHub integration or an authenticated official CLI. If an upstream PR requires a public fork or branch, check what the tooling would create. Use an existing dedicated fork and submit only the reviewed packaging files. If no appropriate fork or tool exists or there is an account, policy or maintainer blocker, keep the draft and report the exact dependency. Never include repository secrets or unrelated files. Do not push or tag the product repository or publish a release as part of the request.
5. Query the resulting URL or request ID. Update the tracker with manager, target, package ID, release, validation, status and blocker. Mark submission and upstream acceptance as separate states. HTTP success or a local CLI exit code alone does not establish acceptance. Keep this workflow outside routine CI.

Verify live eligibility and tool availability for each run. Requests are subject to upstream review. Report a draft, pending request, already listed package or verified accepted listing accurately.
