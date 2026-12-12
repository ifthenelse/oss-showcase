# Updating the bundled editor

Humanizer is disabled by default. The maintainer can request it for a draft
at review time. Show the revised draft for approval before publication.

Install locally in a clean checkout with
`npx skills add blader/humanizer --skill humanizer --agent codex --yes`.
Review the diff, licensing and new lock entry before updating. Keep only the
reviewed SKILL.md and LICENSE in .agents/skills/humanizer. Exclude upstream
workflows, installer metadata and development scripts. Update the reviewed
commit and digest in scripts/test_editorial.py. Rebuild the portable copy:

```sh
cat .agents/skills/humanizer/SKILL.md .agents/skills/humanizer/LICENSE > references/humanizer.md
scripts/verify
```

The reference travels with the shell installer and plugin without requiring
a second global installation. Review the paired benchmark before merging a
change in editorial policy. Reject unsupported claims even if style scores rise.
