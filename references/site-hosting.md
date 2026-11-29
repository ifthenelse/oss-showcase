# Publish a project site from your code host

The skill builds the same static documentation page for every host. Give it the HTTPS repository URL and the exact HTTPS address where the site will be published. The generated links, sitemap, and metadata use that address. All pipelines stage only the files listed in the reviewed public manifest.

| Code host | Site destination | Generated pipeline |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) | GitHub Pages | `.github/workflows/oss-showcase-pages.yml` |
| [GitLab](https://docs.gitlab.com/user/project/pages/) | GitLab Pages | `.gitlab-ci.yml` |
| [Bitbucket Cloud](https://support.atlassian.com/bitbucket-cloud/docs/publishing-a-website-on-bitbucket-cloud/) | The workspace's `bitbucket.io` site | `bitbucket-pipelines.yml` |
| [Codeberg](https://docs.codeberg.org/codeberg-pages/forgejo-actions/) | Codeberg Pages | `.forgejo/workflows/oss-showcase-pages.yml` |
| [Azure Repos](https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/azure-static-web-app-v0?view=azure-pipelines) | Azure Static Web Apps | `azure-pipelines.yml` |
| [SourceForge](https://sourceforge.net/p/forge/documentation/Project%20Web%20Services/) | SourceForge Project Web, with [Jenkins](https://www.jenkins.io/doc/book/pipeline/) running the pipeline | `Jenkinsfile` |

## Try it from your repository

Ask your assistant to use OSS Showcase to prepare the documentation site and show you the pipeline before publishing. Include your repository URL and the public site URL you confirmed in the host's settings. For example:

> Use OSS Showcase to prepare a documentation site for my GitLab project. The site address from GitLab Pages is https://example.gitlab.io/my-project/. Show me the site and the GitLab pipeline for review.

The skill drafts the site locally. Read the table above for the pipeline file to look for and the host instructions below for what to set up before running it.

## Generate and review

The generator selects the provider from a known repository hostname. For a self-hosted GitLab instance, set `"site_deployment": {"provider": "gitlab"}` in the project facts. The accepted provider names are `github`, `gitlab`, `bitbucket`, `codeberg`, `azure`, `sourceforge`, and `none`. Use `none` to generate just the site. Unknown hosts also generate just the site until a provider is chosen.

Set `"site_deployment": {"branch": "trunk"}` if your approved source branch is named something other than `main`. GitHub and GitLab use the default branch reported by their CI services. Set up the hosting service and confirm the public URL and access before dispatching anything.

Use `showcase.py plan` to see what would be created. Existing pipeline files stay in place. When a root configuration already exists, use `showcase.py preview <new-directory>` to review the generated candidate and integrate only the needed job yourself. Use `--keep-workflow` when another deployment already serves the site or when no pipeline is wanted. See [rendering commands](state.md#render-and-review).

## Configure the selected host

### GitLab

Use GitLab 17.10 or later and a runner that can run the Python container. Get the exact site URL from Deploy → Pages, including any unique domain or project path. From the default branch, start a pipeline in the GitLab UI and play the manual Pages job. For an existing CI file, integrate the generated job into an available deploy stage. [GitLab CI Pages syntax](https://docs.gitlab.com/ci/yaml/#pages)

### Bitbucket Cloud

Create or identify the website repository called `<workspace>.bitbucket.io` in the same workspace. Run the pipeline from a separate source repository. Use the root for a dedicated site or a single project subdirectory such as `https://<workspace>.bitbucket.io/my-project/` for a shared site. Put an initial commit on the website repository's selected main branch. The pipeline clones that branch and adds the staged files only to the selected destination. Existing files outside that directory stay in place. Review obsolete files in the site path separately.

Enable Pipelines in the source repository. Configure a pipeline SSH key with write access to the website repository and add Atlassian's verified Bitbucket host key. Run the custom `oss-showcase-pages` pipeline on the configured source branch. [Static site setup](https://support.atlassian.com/bitbucket-cloud/docs/publishing-a-website-on-bitbucket-cloud/) · [Pipelines SSH keys](https://support.atlassian.com/bitbucket-cloud/docs/set-up-pipelines-ssh-keys-on-linux/)

### Codeberg

Enable Forgejo Actions and use a Docker-capable runner labelled `docker` with Git, Node.js for checkout, and Python 3.10 or later. Run the workflow on the configured source branch. The git-pages action uses the workflow token. Choose `https://<owner>.codeberg.page/<repo>/`, or the root if the repository is named `pages`. For a custom domain, verify the Codeberg Pages and DNS settings first. [Runner setup](https://docs.codeberg.org/ci/actions/) · [Pages deployment](https://docs.codeberg.org/codeberg-pages/forgejo-actions/)

### Azure Repos

Create or identify an Azure Static Web App and use its verified hostname or configured custom domain. Create an Azure Pipeline pointing to the generated YAML and add the app's deployment token as the secret pipeline variable `OSS_SHOWCASE_AZURE_DEPLOYMENT_TOKEN`. Use a Linux agent with Docker and Python. Run the pipeline manually on the configured source branch. [Azure deployment task](https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/azure-static-web-app-v0?view=azure-pipelines)

### SourceForge

Enable Project Web and confirm the public project URL. Configure an external Jenkins Pipeline from SCM against the SourceForge repository and the approved branch using the remote name `origin`. Use a dedicated Linux build agent with Git, Python, rsync and SSH. Install the Jenkins SSH Agent plugin, add the project's authorized deploy key as the credential `oss-showcase-sourceforge-ssh`, set the account name in `OSS_SHOWCASE_SOURCEFORGE_USER`, and use SourceForge's verified host key. Trigger a build and approve the publication step in Jenkins. The job copies the reviewed files to the project's `htdocs` directory. Review obsolete files separately. [Project Web uploads](https://sourceforge.net/p/forge/documentation/File%20Management/) · [Jenkins SSH Agent](https://www.jenkins.io/doc/pipeline/steps/ssh-agent/)

## Verify after approved publication

[Check the version and existing deployment](publishing.md#check-before-dispatch) before starting the host pipeline.

Check the pipeline result, the HTTPS page, its canonical address and sitemap, and an asset or demo. Check repository pages under a subpath at their full URL. Record the live address and publish status.
