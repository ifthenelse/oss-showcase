"""Select and render a reviewed site delivery pipeline for the repository host."""

import json
import re
from pathlib import Path
from urllib.parse import urlsplit

from distribution import PAGES_MARKERS, workflow_exists

WORKFLOW = ".github/workflows/oss-showcase-pages.yml"
CONFIGURATIONS = {
    "github": (WORKFLOW, "pages.yml"),
    "gitlab": (".gitlab-ci.yml", "gitlab-pages.yml"),
    "bitbucket": ("bitbucket-pipelines.yml", "bitbucket-pages.yml"),
    "codeberg": (".forgejo/workflows/oss-showcase-pages.yml", "codeberg-pages.yml"),
    "azure": ("azure-pipelines.yml", "azure-pages.yml"),
    "sourceforge": ("Jenkinsfile", "sourceforge-pages.Jenkinsfile"),
}
WORKFLOW_PATHS = {path for path, _ in CONFIGURATIONS.values()}
FORGES = {
    "github.com": "github",
    "gitlab.com": "gitlab",
    "bitbucket.org": "bitbucket",
    "codeberg.org": "codeberg",
    "dev.azure.com": "azure",
    "sourceforge.net": "sourceforge",
    "git.code.sf.net": "sourceforge",
}
SITE_WORKFLOW = re.compile(r"(?:^|[-_])pages?(?:$|[-_])", re.IGNORECASE)
BRANCH = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*(?:[./][A-Za-z0-9][A-Za-z0-9_-]*)*")
SLUG = r"[a-z0-9][a-z0-9-]*"


def site_workflow(facts, canonical, template):
    repo = urlsplit(facts["repo_url"])
    site = urlsplit(canonical)
    config = facts.get("site_deployment", {})
    if not isinstance(config, dict) or config.keys() - {"provider", "branch"}:
        raise ValueError("site_deployment accepts provider and branch.")
    detected = FORGES.get(repo.hostname)
    if repo.hostname and repo.hostname.endswith(".visualstudio.com"):
        detected = "azure"
    provider = config.get("provider", detected or "none")
    if provider == "none":
        return {}
    if provider not in CONFIGURATIONS:
        raise ValueError("Unknown site deployment provider.")
    if detected and detected != provider:
        raise ValueError("Choose the site deployment provider that matches the repository host.")

    branch = config.get("branch", "main")
    if not isinstance(branch, str) or not BRANCH.fullmatch(branch):
        raise ValueError("Provide a valid source branch for site deployment.")
    substitutions = {"$site_url": json.dumps(canonical), "$source_branch": json.dumps(branch)}

    parts = repo.path.strip("/").split("/")
    if provider == "bitbucket":
        if (len(parts) != 2 or not re.fullmatch(SLUG, parts[0])
                or site.netloc != parts[0] + ".bitbucket.io"):
            raise ValueError("Bitbucket Cloud hosting needs the source workspace's bitbucket.io site URL.")
        workspace = parts[0]
        if parts[1].removesuffix(".git").lower() == f"{workspace}.bitbucket.io":
            raise ValueError("Use a separate source repository for the Bitbucket website pipeline.")
        folder = site.path.strip("/")
        if folder and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", folder):
            raise ValueError("Use the Bitbucket website root or a single project folder.")
        substitutions.update({
            "$website_repo": f"git@bitbucket.org:{workspace}/{workspace}.bitbucket.io.git",
            "$website_folder": folder or ".",
        })
    elif provider == "codeberg":
        substitutions["$source_branch"] = branch
        if len(parts) != 2 or not re.fullmatch(SLUG, parts[0]):
            raise ValueError("Specify the exact Codeberg owner and repository.")
        if site.hostname.endswith(".codeberg.page"):
            site_path = "/" if parts[1] == "pages" else f"/{parts[1]}/"
            if site.netloc != parts[0] + ".codeberg.page" or site.path != site_path:
                raise ValueError("The Codeberg Pages URL must match the owner and repository.")
        elif site.path != "/" or site.port:
            raise ValueError("Use the root of an approved custom domain for Codeberg Pages.")
    elif provider == "azure" and (site.path != "/" or site.port):
        raise ValueError("Azure Static Web Apps publishes to the root of the configured domain.")
    elif provider == "sourceforge":
        match = re.fullmatch(r"/(?:p|projects)/(" + SLUG + r")(?:/[A-Za-z0-9_.-]+)*/?", repo.path)
        if not match:
            raise ValueError("Provide a SourceForge project or Git URL.")
        if site.path != "/" or site.port:
            raise ValueError("Use the root of the SourceForge Project Web site.")
        project = match[1]
        if site.hostname.endswith((".sourceforge.io", ".sourceforge.net")) and site.hostname.split(".")[0] != project:
            raise ValueError("The SourceForge website must match the repository's project.")
        substitutions.update({"$sourceforge_project": project, "$source_branch": branch})

    output, starter = CONFIGURATIONS[provider]
    # A single pass leaves provider expressions and shell variables intact.
    keys = re.compile("|".join(re.escape(key) + r"(?![A-Za-z0-9_])" for key in substitutions))
    return {output: keys.sub(lambda match: substitutions[match[0]], template(starter)).encode()}


def keep_site_workflow(root, output, previewing, safe_path):
    if output == WORKFLOW or output.startswith(".forgejo/"):
        parent = safe_path(root, str(Path(output).parent))
        markers = PAGES_MARKERS
        if output.startswith(".forgejo/"):
            markers = re.compile(r"git-pages/action@|codeberg\.page", re.IGNORECASE)
        excluded = Path(output).name if previewing else None
        if workflow_exists(parent, markers, SITE_WORKFLOW, exclude=excluded):
            return True
        return output.startswith(".forgejo/") and workflow_exists(
            safe_path(root, ".gitea/workflows"), markers, SITE_WORKFLOW
        )

    path = safe_path(root, output)
    if path.exists():
        # Existing root configuration may already deploy elsewhere. Leave the
        # candidate in preview for review and keep every live config intact.
        return not previewing
    if output == "azure-pipelines.yml":
        return any(root.glob("azure-pipelines*.y*ml"))
    return False
