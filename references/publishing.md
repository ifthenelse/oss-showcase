# Publishing and discovery

Choose a code host and verified public URL using the [site hosting guide](site-hosting.md). Use the matching pipeline and publication steps.

The starter outputs one semantic page with native CSS and zero client JavaScript. Add sections or pages only when users need them and when the repository's validator and sitemap cover those routes.

| Site type | Canonical example | Asset URL strategy |
| --- | --- | --- |
| GitHub project Pages | `https://owner.github.io/repo/` | Relative `assets/…` in the site and `docs/assets/…` in README. Convert social preview URLs to absolute. |
| GitHub user or org Pages | `https://owner.github.io/` | Same strategy. Generate root `robots.txt`. |
| Custom domain with site at root | `https://tool.example.org/` | Same strategy. Configure Pages and DNS only with authorization. |
| Site under a custom-domain base path | `https://projects.example.org/tool/` | Same strategy. Confirm the actual path from the Pages configuration or hosting convention. |

Use HTTPS and one trailing slash for the homepage canonical. Keep the sitemap under the project path for project Pages and reference it from an origin-wide robots file only if that origin is under the user's control. A project-local `robots.txt` cannot govern an entire host. If the public destination is unknown, prepare local materials and leave canonical and deployment approval pending. The generator requires a real target URL.

## Discovery

Use the supported search and answer intents from the [market memo](research.md). Review the existing public URL when reachable, then check the staged candidate before channel selection. Use **copy-editing** for existing prose or **copywriting** for new copy. Lead with the user task, a verified result, and an install path.

- **SEO.** Check HTTPS, crawl directives, canonical, title and description, sitemap, headings, links and alt text. Keep title, description and social metadata consistent. Use a reviewed preview image, typically 1280 × 640, under `docs/assets/`. Check it at small sizes. Apply GitHub About, topics and social preview settings only after approval.
- **AEO and GEO.** Answer real questions in visible HTML. Name the product, who it helps, prerequisites, the exact command and an observed result. Link to source, tests or the demo for consequential claims. Use JSON-LD only when its type fits and its facts match the visible page. Treat `llms_txt` as opt-in.
- **Verification.** Record the ref, checked URLs, fixes and any unmeasured indexing or AI citations. Separate local checks from live crawl or citation data. Recheck the deployed site and use Search Console or Bing Webmaster Tools when verified access is available. Page readiness can be checked before launch without promising placement or citations.

[Google AI Search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) · [Bing AI Performance](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/)

## Verify installation instructions

Before publishing a README, project site, or release notes that advertise installation methods, check the [installation evidence for the specific release](state.md#verify-installation-for-publication). Reuse matching passing results, run uncovered checks, and leave failed or unverified combinations out of the published instructions until they pass.

## Check before dispatch

Before starting any release or site pipeline, read the release record, workflow runs, and deployment history for the exact repository, version or tag, and target. Match the commit or reviewed public manifest when the host provides it. For an unversioned site, use the approved source ref or public manifest to identify the delivery. Check each delivery independently. A published release does not confirm that the site was deployed.

If the version has already been released or deployed to that destination successfully, record its URL and reuse it. Do not repeat a release dispatch for the same version or a site dispatch for the same reviewed revision or manifest. An approved documentation fix can deploy a new reviewed site revision for an already released version. If the earlier run is queued or running, wait for that run. If it failed or its result is uncertain, inspect the current release or live deployment before retrying. Report a version that already exists with different content as a mismatch. If the history cannot be verified, keep the dispatch pending and name the missing information.

## Draft deployment

The workflow is manual dispatch from the default branch, passes only the explicit allowlist to the Pages upload action, and compares Pages configuration with the rendered canonical at release time. It uses pinned action versions, has no LLM call, and scopes write permissions to the deploy job. Verify a fresh local build with `python3 .agents/showcase/validate.py --stage <new-directory>`. Review the artifact before authorizing deployment. Excluded files in `docs/` stay excluded even when present in Git. To use the workflow after approval, Pages must use GitHub Actions as the source. Inspect the current Pages source and repository workflows before drafting. Use `--keep-workflow` when a Pages branch, a reusable or external workflow, or an alternative deployment path is already active. Local detection covers common Pages workflow names and actions. The skill cannot discover branch-based Pages settings or external delivery from local files alone.

[GitHub Pages workflow](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) · [Pages publishing source and custom domains](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## Draft an on-demand release workflow

Inspect existing release workflows and scripts, release history, reusable jobs and any external pipeline before creating a file. Reuse that path when it exists. Use `--keep-release-workflow` for a release path the local detector cannot identify. The starter is intended for GitHub repositories with no release pipeline and is generated as `.github/workflows/oss-showcase-release.yml`.

For shipped CLI, desktop, mobile, and tablet artifacts, use [the release artifact workflow](release-artifacts.md) to plan native builds, smoke tests, and signing. The starter dispatches only from the default branch. It publishes a versioned GitHub Release for the dispatched commit and lets GitHub attach its source archives. For a project with a verified Linux-runner asset build or aggregation script, set `release_workflow.build_script` in product facts to its repo-relative `.sh` path. The checked-in script must run without publication credentials and put only the explicitly intended regular files in `$RELEASE_ASSETS`. It can read `$RELEASE_TAG`. The workflow computes `SHA256SUMS` and passes the assets to a separate publishing job. Projects that need a native runner matrix can adapt a reviewed draft to their existing build commands and tests before committing it. Preserve the repository's version policy and release checks.

After merge, [check delivery history](#check-before-dispatch). With explicit authorization, dispatch the approved workflow from the default branch with the verified version. Check the tag's target and the resulting release and assets. If a tag already points to the selected commit and a release exists, reuse the published release. If the tag exists without a release, confirm recovery against the repository's rules before continuing. If the tag points to another commit, investigate and choose the correct commit or next version without moving the existing tag. Check the release state in GitHub before retrying a partially completed run.

[GitHub workflow dispatch](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch) · [GitHub release command](https://cli.github.com/manual/gh_release_create)

## Publish to GitHub Pages

Use this procedure for an approved Pages step in guided or `publish` mode. Follow the [publication rules](execution.md#publication). Resolve the exact repository and current publishing source, Pages URL, custom domain and repository homepage. Prefer the GitHub connector for supported operations. Use authenticated GitHub CLI or Settings for missing operations after confirming the account and its permission. If the Pages endpoint returns 404, also check the repository's `has_pages` or Settings before treating Pages as disabled.

1. Reuse the existing Pages workflow or branch. When setting up the generated showcase workflow, use GitHub Actions as the publishing source. For an approved prebuilt static site without a workflow, a dedicated `gh-pages` branch with the validated files and `.nojekyll` is sufficient. Preserve the active source unless the user authorizes a migration.
2. Compare the staged public files and target with the approved plan. Use the GitHub Pages hostname by default. Obtain explicit confirmation for the exact custom hostname before configuring it or using it in the repository homepage. Verify domain ownership, the Pages association and the intended DNS target. Record the hostname, record type, target and proxy setting before changing DNS. The default Pages URL needs no Cloudflare setup. If a preexisting custom domain prevents use of the default URL, preserve that configuration and ask before choosing the custom URL. Change DNS only with authorization.
3. [Check delivery history](#check-before-dispatch) before publishing. Enable Pages if it is disabled. For a branch deployment, publish the reviewed files to the approved source and check Pages settings again because a push to `gh-pages` can enable Pages automatically. When a hostname is approved, configure its Pages binding and authorized DNS before deploying the custom canonical. For Actions, dispatch the approved workflow on the default branch. Verify the deployment result, HTTPS, redirects, canonical URL, sitemap and key assets. Confirm the final hostname still matches the approved destination.
4. Set the repository's `homepage` to the verified URL and read it back. Skip the update if it already matches. If verification fails, preserve the homepage and report the blocker.

For the authenticated CLI fallback, set `repo` to the confirmed `owner/repo` and `site_url` to the verified URL. Run only the creation command appropriate for a site that is still disabled.

```sh
gh api "repos/$repo/pages"
gh api --method POST "repos/$repo/pages" -f build_type=workflow
gh api --method POST "repos/$repo/pages" -f 'source[branch]=gh-pages' -f 'source[path]=/'
gh api --method PATCH "repos/$repo" -f "homepage=$site_url"
gh api "repos/$repo" --jq .homepage
```

Record the live URL, source, deployment result and homepage value. [Pages API](https://docs.github.com/en/rest/pages/pages) · [Custom domains](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) · [Repository homepage API](https://docs.github.com/en/rest/repos/repos#update-a-repository)

## Social card starter

Copy `templates/social.html` and `templates/social.cjs` into the project demo or authoring directory. Tune the card CSS to the approved guidelines. Run the following from an environment where the script can resolve the existing Playwright dependency and browser. `social_tagline` is an optional shorter verified summary in the facts file.

```sh
node social.cjs .agents/product-facts.json social.html /path/to/review/social.png .
```

Review the PNG and move the approved version to `docs/assets/social.png`. Register it as `social` in the facts. Track the card source and brand inputs in the brand stage. An approved existing PNG can be reused if it still represents the project.
