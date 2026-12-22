"""Render packaging drafts from verified GitHub release metadata."""

import json
from html import escape
import re
from xml.sax.saxutils import escape as xml_escape


RELEASE_WORKFLOW = ".github/workflows/oss-showcase-release.yml"
PAGES_MARKERS = re.compile(
    r"actions/(?:configure-pages|upload-pages-artifact|deploy-pages)@|"
    r"(?:peaceiris/actions-gh-pages|jamesives/github-pages-deploy-action)@|"
    r"\bgh\s+pages\b|\bgh-pages\b",
    re.IGNORECASE,
)
RELEASE_MARKERS = re.compile(
    r"(?:softprops/action-gh-release|ncipollo/release-action|actions/create-release|"
    r"goreleaser/goreleaser-action|googleapis/release-please-action|"
    r"release-drafter/release-drafter)@|\bgh\s+release\b|\bsemantic-release\b|"
    r"\bpublish[_-]release\b|\bgoreleaser\s+release\b",
    re.IGNORECASE,
)
PLATFORMS = {
    "homebrew": {"macos": {"arm64", "x86_64"}, "linux": {"arm64", "x86_64"}},
    "macports": {"macos": {"arm64", "x86_64"}},
    "scoop": {"windows": {"arm64", "x86_64", "x86"}},
    "chocolatey": {"windows": {"arm64", "x86_64", "x86"}},
}
WINDOWS_ARCH = {"arm64": "arm64", "x86_64": "64bit", "x86": "32bit"}
VERSION = r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)(?:-[0-9A-Za-z]+(?:[.-][0-9A-Za-z]+)*)?"
GITHUB_REPO = r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+"
ARCHIVE_PATH = r"[A-Za-z0-9_+.-]+(?:/[A-Za-z0-9_+.-]+)*"


def workflow_exists(directory, markers, filename_marker, *, exclude=None):
    for path in directory.glob("*"):
        if path.name == exclude or path.suffix not in {".yml", ".yaml"}:
            continue
        if path.is_symlink() or filename_marker.search(path.stem):
            return True
        if path.is_file() and markers.search(path.read_text(encoding="utf-8")):
            return True
    return False


def release_template(facts, root, contents, safe_path):
    if not re.fullmatch(GITHUB_REPO, facts["repo_url"].rstrip("/")):
        return None
    spec = facts.get("release_workflow", {})
    if not isinstance(spec, dict) or spec.keys() - {"build_script"}:
        raise ValueError("release_workflow accepts an optional build_script.")
    script = spec.get("build_script", "")
    if script and (not re.fullmatch(r"[A-Za-z0-9_./-]+\.sh", script)
                   or not safe_path(root, script).is_file()):
        raise ValueError("release_workflow.build_script must be a repository-relative shell script.")
    return contents.replace("$build_script", json.dumps(script)).encode()


def install_entries(facts):
    entries = facts.get("package_installs", [])
    if entries and not facts["evidence"].get("package_installs"):
        raise ValueError("Package manager installation requires evidence.")
    for entry in entries:
        label, command = entry["label"], entry["command"].strip()
        if not label.strip() or not command or any(ch in label for ch in "\r\n"):
            raise ValueError("Each package install needs a one-line label and a working command.")
        yield label, command


def install_markdown(facts, plain_md):
    parts = []
    for label, command in install_entries(facts):
        fence = "`" * max(3, max((len(run) for run in re.findall(r"`+", command)), default=0) + 1)
        parts.append(f"{plain_md(label)}\n\n{fence}\n{command}\n{fence}\n")
    if not parts:
        return ""
    if guide := facts.get("install_guide"):
        parts.append(f'[{plain_md(facts.get("labels", {}).get("install_guide", "Other install methods"))}]({guide})\n')
    heading = plain_md(facts.get("labels", {}).get("installation", "Installation"))
    return "\n".join([f"## {heading}\n", *parts]) + "\n"


def install_html(facts):
    items = "".join(
        f'<h3>{escape(label)}</h3><pre tabindex="0"><code>{escape(command)}</code></pre>'
        for label, command in install_entries(facts)
    )
    if not items:
        return ""
    if guide := facts.get("install_guide"):
        label = facts.get("labels", {}).get("install_guide", "Other install methods")
        items += f'<p><a href="{escape(guide)}">{escape(label)}</a></p>'
    heading = escape(facts.get("labels", {}).get("installation", "Installation"))
    return f'<section id="installation"><h2>{heading}</h2>{items}</section>'


def package_drafts(facts):
    spec = facts.get("package_distribution")
    if spec is None:
        return {}
    repo = facts["repo_url"].rstrip("/")
    if not re.fullmatch(GITHUB_REPO, repo):
        raise ValueError("Package drafts require an exact GitHub repository.")
    if not facts["evidence"].get("package_distribution"):
        raise ValueError("Package distribution requires evidence for verified release assets.")
    name, version, license_id = spec["name"], spec["version"], spec["license"]
    tag = spec["tag"]
    command = spec["command"]
    if (not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", name)
            or not re.fullmatch(r"[A-Za-z0-9_+][A-Za-z0-9_+.-]*", command)
            or not re.fullmatch(VERSION, version) or tag not in {version, "v" + version}
            or not re.fullmatch(r"[A-Za-z0-9.+-]+", license_id)):
        raise ValueError("Provide a valid package name, version, matching release tag and SPDX license.")
    assets = {}
    for asset in spec["assets"]:
        platform, arch = asset["os"], asset["arch"]
        filename, binary, digest = asset["file"], asset["bin"], asset["sha256"]
        extract_dir = asset.get("extract_dir", "")
        if (not any(arch in matrix.get(platform, ()) for matrix in PLATFORMS.values())
                or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*\.(?:tar\.gz|zip)", filename)
                or not re.fullmatch(r"[a-fA-F0-9]{64}", digest)
                or not re.fullmatch(ARCHIVE_PATH, binary)
                or {"..", "."}.intersection(binary.split("/"))
                or (extract_dir and (not re.fullmatch(ARCHIVE_PATH, extract_dir)
                                     or {"..", "."}.intersection(extract_dir.split("/"))))
                or (platform == "windows" and not binary.lower().endswith(".exe"))):
            raise ValueError("Each package asset needs a supported target, fixed archive, executable path and SHA-256.")
        if (platform, arch) in assets:
            raise ValueError(f"Duplicate package asset for {platform}/{arch}.")
        assets[platform, arch] = {**asset, "sha256": digest.lower(), "url": f"{repo}/releases/download/{tag}/{filename}"}
    license_url = spec.get("license_url")
    if license_url and not re.fullmatch(r"https://[A-Za-z0-9_./%:-]+", license_url):
        raise ValueError("Provide a verified HTTPS license URL.")
    outputs = {}
    for manager in dict.fromkeys(spec["managers"]):
        if manager not in PLATFORMS:
            raise ValueError(f"Unsupported package manager: {manager}")
        selected = {target: asset for target, asset in assets.items()
                    if target[1] in PLATFORMS[manager].get(target[0], ())}
        if not selected:
            raise ValueError(f"No verified assets for {manager}.")
        if manager in {"scoop", "chocolatey"} and any(not asset["file"].endswith(".zip") for asset in selected.values()):
            raise ValueError(f"{manager} needs Windows ZIP release assets.")
        if manager == "macports" and any(not asset["file"].endswith(".tar.gz") for asset in selected.values()):
            raise ValueError("MacPorts needs macOS tar.gz release assets.")
        renderer = {"homebrew": homebrew, "macports": macports, "scoop": scoop, "chocolatey": chocolatey}[manager]
        if manager == "chocolatey" and not license_url:
            raise ValueError("Chocolatey requires a verified license_url.")
        for path, body in renderer(name, command, version, license_id, license_url, repo, facts["summary"], selected).items():
            outputs[f".agents/showcase/launch/packages/{manager}/{path}"] = body.encode()
    return outputs


def homebrew(name, command, version, license_id, _license_url, repo, summary, assets):
    def quote(value):
        # Suppress Ruby interpolation while preserving Unicode and quotes.
        return json.dumps(value, ensure_ascii=False).replace("#{", r"\#{").replace("#$", r"\#$").replace("#@", r"\#@")

    class_name = "".join(part.capitalize() for part in name.split("-"))
    lines = [f"class {class_name} < Formula", f"  desc {quote(' '.join(summary.split()))}",
             f"  homepage {quote(repo)}", f"  version {quote(version)}", f"  license {quote(license_id)}"]
    for os_name, ruby_os in (("macos", "on_macos"), ("linux", "on_linux")):
        platform_assets = {arch: asset for (platform, arch), asset in assets.items() if platform == os_name}
        if not platform_assets:
            continue
        lines += ["", f"  {ruby_os} do"]
        for arch, asset in sorted(platform_assets.items()):
            ruby_arch = "on_arm" if arch == "arm64" else "on_intel"
            lines += [f"    {ruby_arch} do", f"      url {quote(asset['url'])}",
                      f"      sha256 {quote(asset['sha256'])}", "    end"]
        lines.append("  end")
    if not any(platform == "linux" for platform, _ in assets):
        lines += ["  depends_on :macos"]
    if not any(platform == "macos" for platform, _ in assets):
        lines += ["  depends_on :linux"]
    lines += ["", "  def install"]
    for (os_name, arch), asset in sorted(assets.items()):
        ruby_os = "OS.mac?" if os_name == "macos" else "OS.linux?"
        ruby_arch = "Hardware::CPU.arm?" if arch == "arm64" else "Hardware::CPU.intel?"
        lines += [f"    if {ruby_os} && {ruby_arch}", f"      executable = {quote(asset['bin'])}"]
        if extract_dir := asset.get("extract_dir"):
            archive_path = f"{extract_dir}/{asset['bin']}"
            lines.append(f"      executable = {quote(archive_path)} unless File.file?(executable)")
        lines += [f"      bin.install executable => {quote(command)}", "      return", "    end"]
    lines += ['    odie "This platform has no published binary"', "  end", "end", ""]
    return {f"Formula/{name}.rb": "\n".join(lines)}


def macports(name, command, version, license_id, _license_url, repo, summary, assets):
    summary = " ".join(summary.split())
    summary = '"' + re.sub(r'([\\$\[\]"])', r'\\\1', summary) + '"'
    lines = ["PortSystem          1.0", "", f"name                {name}", f"version             {version}",
             "categories          devel", f"license             {license_id}", "platforms           darwin",
             "maintainers         nomaintainer", f"description         {summary}",
             "long_description    ${description}", f"homepage            {repo}",
             "supported_archs     " + " ".join(arch for _, arch in sorted(assets)),
             "use_configure       no", "build {}", ""]
    for (_, arch), asset in sorted(assets.items()):
        site, filename = asset["url"].rsplit("/", 1)
        lines += [f'if {{${{build_arch}} eq "{arch}"}} {{',
                  f"    master_sites    {site}/", f"    distfiles       {filename}",
                  f"    checksums       sha256 {asset['sha256']}",
                  f"    worksrcdir      {asset.get('extract_dir') or '.'}", "    destroot {",
                  f"        xinstall -m 755 ${{worksrcpath}}/{asset['bin']} ${{destroot}}${{prefix}}/bin/{command}",
                  "    }", "}", ""]
    return {f"devel/{name}/Portfile": "\n".join(lines)}


def scoop(name, command, version, license_id, _license_url, repo, summary, assets):
    manifest = {"version": version, "description": summary, "homepage": repo, "license": license_id,
                "architecture": {}}
    for (_, arch), asset in sorted(assets.items()):
        entry = {"url": asset["url"], "hash": asset["sha256"], "bin": [[asset["bin"].replace("/", "\\"), command]]}
        if extract_dir := asset.get("extract_dir"):
            entry["extract_dir"] = extract_dir.replace("/", "\\")
        manifest["architecture"][WINDOWS_ARCH[arch]] = entry
    return {f"bucket/{name}.json": json.dumps(manifest, indent=2) + "\n"}


def chocolatey(name, command, version, _license_id, license_url, repo, summary, assets):
    nuspec = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://schemas.microsoft.com/packaging/2015/06/nuspec.xsd">
  <metadata>
    <id>{name}</id>
    <version>{version}</version>
    <authors>{repo.split('/')[-2]}</authors>
    <description>{xml_escape(summary)}</description>
    <projectUrl>{repo}</projectUrl>
    <licenseUrl>{xml_escape(license_url)}</licenseUrl>
    <packageSourceUrl>{repo}</packageSourceUrl>
  </metadata>
  <files>
    <file src="tools/*.ps1" target="tools" />
  </files>
</package>
"""
    powershell_arch = {"arm64": "Arm64", "x86_64": "X64", "x86": "X86"}
    script = ["$ErrorActionPreference = 'Stop'", "$toolsDir = Split-Path -Parent $MyInvocation.MyCommand.Definition",
              "switch ([System.Runtime.InteropServices.RuntimeInformation]::OSArchitecture.ToString()) {"]
    for (_, arch), asset in sorted(assets.items()):
        binary = "/".join(filter(None, (asset.get("extract_dir"), asset["bin"])))
        script += [f"    '{powershell_arch[arch]}' {{", f"        $url = '{asset['url']}'",
                   f"        $checksum = '{asset['sha256']}'", f"        $binary = '{binary}'", "    }"]
    script += ["    default { throw 'Unsupported Windows architecture' }", "}",
               "$payloadDir = Join-Path $toolsDir 'payload'",
               f"Install-ChocolateyZipPackage -PackageName '{name}' -Url $url -Checksum $checksum -ChecksumType 'sha256' -UnzipLocation $payloadDir",
               "$shimTarget = Join-Path $payloadDir $binary",
               "if (-not (Test-Path -LiteralPath $shimTarget -PathType Leaf)) { throw 'Expected executable is missing' }",
               "Get-ChildItem -LiteralPath $payloadDir -Recurse -Filter '*.exe' -File | ForEach-Object {",
               "    New-Item -Path ($_.FullName + '.ignore') -ItemType File -Force | Out-Null",
               "}",
               f"Install-BinFile -Name '{command}' -Path $shimTarget", ""]
    return {f"{name}.nuspec": nuspec,
            "tools/chocolateyinstall.ps1": "\n".join(script),
            "tools/chocolateyuninstall.ps1": f"Uninstall-BinFile -Name '{command}'\n"}
