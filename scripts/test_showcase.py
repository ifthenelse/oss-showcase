"""Offline smoke tests for generated artifacts and refresh state."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from xml.etree import ElementTree

from distribution import RELEASE_WORKFLOW
from showcase import FACTS, PACKAGE, PROFILES, STATE
from site_deployment import WORKFLOW
from validate import PUBLIC_MANIFEST


class CommitHeaderTest(unittest.TestCase):
    def test_conventional_headers(self):
        script = PACKAGE / "scripts/check_commit_header.py"
        cases = {
            "fix: check public files": True,
            "feat(generator)!: add a required field": True,
            "fix: document migration\n\nBREAKING CHANGE: rename the field": True,
            "feat: ": False,
            "feat(scope) : bad separator": False,
            "Update the generator": False,
        }
        for message, valid in cases.items():
            with self.subTest(message=message):
                result = subprocess.run(
                    [sys.executable, str(script)], input=message,
                    text=True, capture_output=True,
                )
                self.assertEqual(result.returncode, 0 if valid else 1, result.stderr)


class InstallerTest(unittest.TestCase):
    def test_installs_only_skill_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "source"
            home = root / "home"
            source.mkdir()
            home.mkdir()
            extra_files = (
                "agents/openai.yaml",
                "docs/install.md",
                "docs/assets/icon.png",
                "docs/assets/oss-showcase-lockup.svg",
                "docs/assets/otto-s.svg",
                "docs/assets/otto-s-favicon.svg",
            )
            for name in ("LICENSE", "README.md", "SKILL.md", *extra_files):
                destination = source / name
                destination.parent.mkdir(exist_ok=True, parents=True)
                shutil.copyfile(PACKAGE / name, destination)
            for name in ("references", "scripts", "templates"):
                shutil.copytree(PACKAGE / name, source / name)
            (source / ".git").mkdir()
            (source / ".git/config").write_text("fixture")
            (source / ".env").write_text("fixture")
            (source / "templates/.env.local").write_text("fixture")
            command = ["sh", str(source / "scripts/install.sh")]
            env = {**os.environ, "HOME": str(home)}
            installed = home / ".agents/skills/oss-showcase"

            linked = source / "references/linked.md"
            linked.symlink_to(source / ".env")
            rejected = subprocess.run(command, env=env, capture_output=True, text=True)
            self.assertNotEqual(rejected.returncode, 0)
            self.assertIn("Expected a regular skill file", rejected.stderr)
            self.assertFalse(installed.exists())
            linked.unlink()

            subprocess.run(command, env=env, check=True, capture_output=True)
            subprocess.run(command, env=env, check=True, capture_output=True)
            self.assertEqual((home / ".claude/skills/oss-showcase").resolve(), installed.resolve())
            for name in ("LICENSE", *extra_files):
                self.assertEqual((installed / name).read_bytes(), (PACKAGE / name).read_bytes())
            self.assertTrue((installed / "references/publishing.md").is_file())
            self.assertTrue((installed / "templates/profiles/skill.json").is_file())
            for name in (".git", ".env", "templates/.env.local"):
                self.assertFalse((installed / name).exists())
            subprocess.run(
                [sys.executable, str(installed / "scripts/showcase.py"), "--help"],
                check=True, capture_output=True,
            )


class ShowcaseTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.write("example.txt", "fixture")
        self.facts = {
            "profile": "cli",
            "name": "Sample",
            "summary": "Print a fixture value.",
            "repo_url": "https://github.com/sample/tool",
            "site_url": "https://sample.github.io/tool/",
            "setup": "Use the bundled fixture.",
            "example": "cat example.txt",
            "result": "Prints fixture.",
            "evidence": {key: ["example.txt"] for key in ("summary", "setup", "example", "result")},
        }

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def command(self, *args, ok=True, script=None):
        path = script or PACKAGE / "scripts/showcase.py"
        result = subprocess.run(
            [sys.executable, str(path), "--root", str(self.root), *args],
            text=True, capture_output=True, cwd=self.root,
        )
        if ok:
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def store_facts(self):
        self.write(FACTS, json.dumps(self.facts))

    def validate(self, *args, ok=True):
        return self.command(*args, ok=ok, script=self.root / ".agents/showcase/validate.py")

    def test_profiles_and_idempotence(self):
        for profile in sorted(PROFILES):
            with self.subTest(profile=profile):
                self.facts["profile"] = profile
                self.store_facts()
                self.command("apply")
                self.validate()
                index = self.root / "docs/index.html"
                stamp = index.stat().st_mtime_ns
                self.assertIn("current docs/index.html", self.command("apply"))
                self.assertEqual(index.stat().st_mtime_ns, stamp)

    def test_project_path_root_domain_and_artifact_scope(self):
        self.write("docs/assets/demo.gif", "fixture media bytes")
        self.write("docs/assets/social.png", "fixture card bytes")
        self.write("docs/assets/logo.svg", "<svg/>")
        self.write("docs/assets/favicon.svg", "<svg/>")
        self.write("docs/internal-notes.txt", "internal test fixture")
        self.facts.update({
            "assets": {
                "logo": {"path": "assets/logo.svg"},
                "favicon": {"path": "assets/favicon.svg"},
                "demo": {"path": "assets/demo.gif", "alt": "Fixture", "caption": "The sample prints."},
                "social": {"path": "assets/social.png", "alt": "Sample project"},
            },
            "llms_txt": True,
            "schema_type": "SoftwareApplication",
        })
        self.store_facts()
        self.command("apply")
        page = (self.root / "docs/index.html").read_text()
        self.assertNotIn('assets/demo.gif', page)
        self.assertIn('<img class="logo" src="assets/logo.svg" alt="">', page)
        self.assertIn('<link rel="icon" href="assets/favicon.svg">', page)
        self.assertIn('https://sample.github.io/tool/assets/social.png', page)
        self.assertNotIn('demo.gif', (self.root / "README.md").read_text())
        self.assertFalse((self.root / "docs/robots.txt").exists())
        self.validate("--stage", "preview")
        self.assertFalse((self.root / "preview/internal-notes.txt").exists())
        self.assertTrue((self.root / "preview/assets/logo.svg").is_file())
        self.assertTrue((self.root / "preview/assets/favicon.svg").is_file())
        workflow = self.root / WORKFLOW
        existing_workflow = workflow.read_bytes()
        self.facts.update(site_url="https://tool.example.org/", llms_txt=False)
        self.store_facts()
        self.command("apply")
        self.validate("--stage", "custom")
        self.assertTrue((self.root / "custom/robots.txt").exists())
        self.assertFalse((self.root / "custom/llms.txt").exists())
        self.assertEqual(workflow.read_bytes(), existing_workflow)
        self.command("preview", "candidate")
        self.assertIn("https://tool.example.org/", (self.root / "candidate" / WORKFLOW).read_text())
        self.write("docs/assets/demo.gif", "changed after review")
        self.assertIn("differs from reviewed manifest", self.validate(ok=False))

    def test_existing_content_and_read_only_plan(self):
        self.store_facts()
        self.write("README.md", "Manual documentation")
        self.assertIn("conflict README.md", self.command("apply", ok=False))
        self.assertFalse((self.root / PUBLIC_MANIFEST).exists())
        self.command("plan", "--keep-readme")
        self.assertFalse((self.root / STATE).exists())
        self.command("preview", "draft")
        self.assertTrue((self.root / "draft/README.md").exists())
        self.write(WORKFLOW, "Manual deployment workflow")
        self.assertIn(f"keep {WORKFLOW}", self.command("apply", "--keep-readme"))
        self.assertEqual((self.root / WORKFLOW).read_text(), "Manual deployment workflow")
        self.assertEqual((self.root / "README.md").read_text(), "Manual documentation")
        self.write("docs/index.html", "manual page changes")
        self.assertIn("conflict docs/index.html", self.command("apply", "--keep-readme", ok=False))

    def test_only_scaffold_missing_workflows(self):
        self.store_facts()
        pages = ".github/workflows/deploy.yaml"
        release = ".github/workflows/ship.yml"
        contents = {
            pages: "    uses: actions/deploy-pages@fixture",
            release: "    run: gh release create v1.2.3",
        }
        for path, body in contents.items():
            self.write(path, body)
        self.command("preview", "draft")
        for output in (WORKFLOW, RELEASE_WORKFLOW):
            self.assertFalse((self.root / "draft" / output).exists())
        self.command("apply")
        self.assertFalse((self.root / WORKFLOW).exists())
        self.assertFalse((self.root / RELEASE_WORKFLOW).exists())
        for path, body in contents.items():
            self.assertEqual((self.root / path).read_text(), body)
            (self.root / path).unlink()

        self.command("apply", "--keep-workflow", "--keep-release-workflow")
        self.assertFalse((self.root / WORKFLOW).exists())
        self.assertFalse((self.root / RELEASE_WORKFLOW).exists())
        self.command("apply")
        for output in (WORKFLOW, RELEASE_WORKFLOW):
            self.assertIn("workflow_dispatch:", (self.root / output).read_text())
        release_bytes = (self.root / RELEASE_WORKFLOW).read_bytes()
        self.write("scripts/build.sh", "exit 0")
        self.facts.update(release_workflow={"build_script": "scripts/build.sh"})
        self.store_facts()
        self.command("apply")
        self.assertEqual((self.root / RELEASE_WORKFLOW).read_bytes(), release_bytes)

    def test_builds_one_site_workflow_per_supported_forge(self):
        cases = (
            ("github.com/sample/tool", "sample.github.io/tool/", WORKFLOW, "deploy-pages"),
            ("gitlab.com/sample/tool", "sample.gitlab.io/tool/", ".gitlab-ci.yml", "publish: _showcase_site"),
            ("bitbucket.org/sample/tool", "sample.bitbucket.io/tool/", "bitbucket-pipelines.yml",
             "git@bitbucket.org:sample/sample.bitbucket.io.git"),
            ("codeberg.org/sample/tool", "sample.codeberg.page/tool/", ".forgejo/workflows/oss-showcase-pages.yml",
             "git-pages/action@"),
            ("dev.azure.com/sample/tools/_git/tool", "tool.azurestaticapps.net/", "azure-pipelines.yml",
             "AzureStaticWebApp@0"),
            ("git.code.sf.net/p/tool/code", "tool.sourceforge.io/", "Jenkinsfile",
             "web.sourceforge.net:/home/project-web/tool/htdocs/"),
        )
        for index, (repo, site, workflow, marker) in enumerate(cases):
            with self.subTest(repo=repo):
                target = self.root / f"forge-{index}"
                target.mkdir()
                (target / ".agents").mkdir()
                (target / "example.txt").write_text("fixture")
                facts = dict(self.facts, repo_url=f"https://{repo}", site_url=f"https://{site}",
                             site_deployment={"branch": "trunk"})
                (target / FACTS).write_text(json.dumps(facts))
                self.command("--root", str(target), "apply")
                pipeline = (target / workflow).read_text()
                self.assertIn(marker, pipeline)
                self.assertIn("validate.py --stage _showcase_site", pipeline)
                self.assertNotIn("$source_branch", pipeline)
                self.assertIn(f'https://{site}', (target / "docs/index.html").read_text())
                website = json.loads((target / PUBLIC_MANIFEST).read_text())
                self.assertEqual(website["url"], f"https://{site}")
                self.assertEqual("robots.txt" in website["files"], site.count("/") == 1)
                if workflow != WORKFLOW:
                    self.assertFalse((target / WORKFLOW).exists())
                    self.assertFalse((target / RELEASE_WORKFLOW).exists())

    def test_keeps_existing_ci_configuration_and_previews_pipeline(self):
        self.facts.update(repo_url="https://gitlab.com/sample/tool", site_url="https://sample.gitlab.io/tool/")
        self.store_facts()
        ci = "existing-job:\n  script: [echo existing]\n"
        self.write(".gitlab-ci.yml", ci)
        self.command("apply")
        self.assertEqual((self.root / ".gitlab-ci.yml").read_text(), ci)
        candidate = self.root / "candidate"
        self.command("preview", str(candidate))
        self.assertIn("oss-showcase-pages:", (candidate / ".gitlab-ci.yml").read_text())
        self.command("preview", "--keep-workflow", str(self.root / "kept"))
        self.assertFalse((self.root / "kept/.gitlab-ci.yml").exists())

    def test_keep_workflow_allows_a_site_outside_the_default_host(self):
        self.facts.update(repo_url="https://bitbucket.org/sample/tool", site_url="https://docs.example.org/tool/")
        self.store_facts()
        self.command("apply", "--keep-workflow")
        self.assertTrue((self.root / "docs/index.html").is_file())
        self.assertFalse((self.root / "bitbucket-pipelines.yml").exists())

    def test_deployment_uses_confirmed_destinations(self):
        invalid = (
            ("https://bitbucket.org/sample/tool", "https://other.bitbucket.io/tool/", {}),
            ("https://codeberg.org/sample/tool", "https://sample.codeberg.page/other/", {}),
            ("https://git.code.sf.net/p/tool/code", "https://other.sourceforge.io/", {}),
            ("https://dev.azure.com/sample/tools/_git/tool", "https://tool.azurestaticapps.net/path/", {}),
            ("https://gitlab.com/sample/tool", "https://sample.gitlab.io/tool/", {"branch": "main\nfalse"}),
        )
        for repo, site, settings in invalid:
            with self.subTest(repo=repo):
                self.facts.update(repo_url=repo, site_url=site, site_deployment=settings)
                self.store_facts()
                self.command("apply", ok=False)
                self.assertFalse((self.root / "docs/index.html").exists())

        self.facts.update(repo_url="https://code.example.org/sample/tool",
                          site_url="https://docs.example.org/tool/", site_deployment={"provider": "gitlab"})
        self.store_facts()
        self.command("apply")
        self.assertTrue((self.root / ".gitlab-ci.yml").is_file())
        self.assertFalse((self.root / WORKFLOW).exists())

    @unittest.skipUnless(shutil.which("bash") and shutil.which("sha256sum"), "Needs Bash and sha256sum")
    def test_release_preparation_accepts_only_safe_versioned_regular_assets(self):
        self.write("scripts/build.sh", 'printf sample > "$RELEASE_ASSETS/sample.zip"')
        self.facts.update(release_workflow={"build_script": "scripts/build.sh"})
        self.store_facts()
        self.command("apply")
        workflow = (self.root / RELEASE_WORKFLOW).read_text()
        self.assertIn('BUILD_SCRIPT: "scripts/build.sh"', workflow)
        self.assertIn('commits/$ref" --jq .sha', workflow)
        preparation = workflow.split("        run: |\n", 1)[1].split("      - uses:", 1)[0]
        preparation = "\n".join(line.removeprefix("          ") for line in preparation.splitlines())
        output = self.root / "output"
        scratch = self.root / "scratch"
        scratch.mkdir()

        def prepare(tag, script):
            return subprocess.run(
                ["bash", "-e", "-o", "pipefail", "-c", preparation], cwd=self.root,
                env={**os.environ, "TMPDIR": str(scratch), "RELEASE_TAG": tag,
                     "BUILD_SCRIPT": script, "GITHUB_OUTPUT": str(output)},
                text=True, capture_output=True,
            )

        self.assertNotEqual(prepare("v1.2.3\nfalse", "").returncode, 0)
        self.assertNotEqual(prepare("v01.2.3", "").returncode, 0)
        self.assertEqual(prepare("v1.2.3", "").returncode, 0)
        self.assertEqual(output.read_text(), "present=false\n")
        self.assertEqual(prepare("v1.2.3-rc.1", "scripts/build.sh").returncode, 0)
        asset_dir = Path(output.read_text().split("directory=", 1)[1].splitlines()[0])
        self.assertEqual((asset_dir / "SHA256SUMS").read_text(),
                         f'{hashlib.sha256(b"sample").hexdigest()}  sample.zip\n')
        self.write("scripts/build.sh", 'ln -s "$PWD/example.txt" "$RELEASE_ASSETS/sample.zip"')
        self.assertNotEqual(prepare("v1.2.3", "scripts/build.sh").returncode, 0)
        self.write("scripts/build.sh", "exit 0")
        self.assertNotEqual(prepare("v1.2.3", "scripts/build.sh").returncode, 0)

    def test_package_recipes_and_verified_readme_install_order(self):
        release = "https://github.com/sample/tool/releases"
        self.facts["package_distribution"] = {
            "name": "sample-cli", "command": "sample", "version": "1.2.3", "tag": "v1.2.3",
            "license": "MIT", "license_url": "https://github.com/sample/tool/blob/v1.2.3/LICENSE",
            "managers": ["homebrew", "macports", "scoop", "chocolatey"],
            "assets": [
                {"os": "macos", "arch": "arm64", "file": "mac.tar.gz", "bin": "sample",
                 "extract_dir": "mac", "sha256": "a" * 64},
                {"os": "linux", "arch": "x86_64", "file": "linux.tar.gz", "bin": "sample",
                 "sha256": "b" * 64},
                {"os": "windows", "arch": "x86_64", "file": "windows.zip", "bin": "bin/sample.exe",
                 "extract_dir": "windows", "sha256": "c" * 64},
            ],
        }
        self.facts["evidence"]["package_distribution"] = ["example.txt"]
        site_url = self.facts.pop("site_url")
        self.store_facts()
        self.assertIn("create", self.command("packages", "--dry-run"))
        self.assertFalse((self.root / STATE).exists())
        self.command("packages")
        self.assertFalse((self.root / "docs").exists())
        recipes = self.root / ".agents/showcase/launch/packages"
        formula = (recipes / "homebrew/Formula/sample-cli.rb").read_text()
        self.assertIn(f"{release}/download/v1.2.3/mac.tar.gz", formula)
        self.assertIn("on_linux", formula)
        self.assertIn('bin.install executable => "sample"', formula)
        portfile = (recipes / "macports/devel/sample-cli/Portfile").read_text()
        self.assertIn("worksrcdir      mac", portfile)
        self.assertNotIn("linux.tar.gz", portfile)
        manifest = json.loads((recipes / "scoop/bucket/sample-cli.json").read_text())
        self.assertEqual(list(manifest["architecture"]), ["64bit"])
        self.assertEqual(manifest["architecture"]["64bit"]["bin"], [[r"bin\sample.exe", "sample"]])
        self.assertEqual(manifest["architecture"]["64bit"]["extract_dir"], "windows")
        chocolatey = recipes / "chocolatey"
        ElementTree.parse(chocolatey / "sample-cli.nuspec")
        self.assertIn(f"{release}/download/v1.2.3/windows.zip",
                      (chocolatey / "tools/chocolateyinstall.ps1").read_text())
        self.assertIn("windows/bin/sample.exe", (chocolatey / "tools/chocolateyinstall.ps1").read_text())
        self.assertIn("current", self.command("packages"))

        self.facts.update(site_url=site_url, setup="Download the archive or build from source.")
        self.facts["package_installs"] = [{"label": "Homebrew (macOS and Linux)",
                                           "command": "brew install sample/tools/sample-cli"}]
        self.store_facts()
        self.assertIn("requires evidence", self.command("apply", ok=False))
        self.facts["evidence"]["package_installs"] = ["example.txt"]
        self.store_facts()
        self.command("apply")
        readme = (self.root / "README.md").read_text()
        self.assertLess(readme.index("brew install"), readme.index("Download the archive"))

        spec = self.facts["package_distribution"]
        spec["assets"][0]["bin"] = "../outside"
        self.store_facts()
        self.assertIn("executable path", self.command("packages", ok=False))
        self.assertEqual((recipes / "homebrew/Formula/sample-cli.rb").read_text(), formula)

    def test_matching_content_does_not_grant_ownership(self):
        self.store_facts()
        self.command("preview", "draft")
        readme = self.root / "README.md"
        existing = (self.root / "draft/README.md").read_bytes()
        readme.write_bytes(existing)
        self.assertIn("current README.md", self.command("apply"))
        state_path = self.root / STATE
        state = json.loads(state_path.read_text())
        self.assertNotIn("README.md", state["generated"])

        self.facts["summary"] = "A new summary."
        self.store_facts()
        self.assertIn("conflict README.md", self.command("apply", ok=False))
        self.assertEqual(readme.read_bytes(), existing)

        self.command("apply", "--keep-readme")
        self.assertIn("A new summary.", (self.root / "docs/index.html").read_text())

        state = json.loads(state_path.read_text())
        del state["ownership_version"]
        self.write(STATE, json.dumps(state))
        page = (self.root / "docs/index.html").read_bytes()
        self.facts["summary"] = "Another summary."
        self.store_facts()
        self.assertIn("conflict docs/index.html", self.command("apply", "--keep-readme", ok=False))
        self.assertEqual((self.root / "docs/index.html").read_bytes(), page)

    def test_version_service_and_installation_on_both_surfaces(self):
        self.facts.update(
            version="1.2.3",
            service={"name": "Example Cloud", "url": "https://cloud.example.com/"},
            package_installs=[{"label": "Claude Code", "command": "npx skills add sample/tool -a claude-code"}],
            install_guide="https://github.com/sample/tool/blob/main/docs/install.md",
        )
        self.store_facts()
        self.assertIn("evidence", self.command("apply", ok=False))
        for key in ("version", "service", "package_installs"):
            self.facts["evidence"][key] = ["example.txt"]
        self.store_facts()
        self.command("apply")
        for name in ("README.md", "docs/index.html"):
            text = (self.root / name).read_text()
            for expected in ("1.2.3", "https://cloud.example.com/", "-a claude-code", "docs/install.md"):
                self.assertIn(expected, text, name)

    def test_stage_fingerprints(self):
        self.write("docs/assets/demo.gif", "first recording")
        self.write("stages.json", json.dumps({
            "demo": {"inputs": ["example.txt"], "outputs": ["docs/assets/demo.gif"]},
        }))
        self.assertIn("unrecorded", self.command("status", "stages.json"))
        self.command("record", "stages.json", "demo")
        self.assertIn("current", self.command("status", "stages.json"))
        self.write("example.txt", "new fixture")
        self.assertIn("inputs changed", self.command("status", "stages.json"))
        self.write("example.txt", "fixture")
        (self.root / "docs/assets/demo.gif").unlink()
        self.assertIn("outputs changed", self.command("status", "stages.json"))
        self.command("record", "stages.json", "demo", ok=False)

    def test_symlink_asset_is_rejected(self):
        self.write("fixture.svg", "<svg/>")
        asset = self.root / "docs/assets/logo.svg"
        asset.parent.mkdir(parents=True)
        asset.symlink_to(self.root / "fixture.svg")
        self.facts["assets"] = {"logo": {"path": "assets/logo.svg"}}
        self.store_facts()
        self.assertIn("Symlink", self.command("apply", ok=False))
        self.assertFalse((self.root / PUBLIC_MANIFEST).exists())


if __name__ == "__main__":
    unittest.main()
