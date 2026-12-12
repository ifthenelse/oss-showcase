# Paired writing benchmark

Set the Actions secret `OPENAI_API_KEY` and run **Evaluate OSS Showcase** on main.
The same workflow runs Mondays at 06:17 UTC. Set Actions variable `EVAL_CENTS`
to 1 through 500 (default 50 US cents per run). This is a conservative preflight
estimate at $0.40 and $1.60 per million input and output tokens. Review rates
before changing the pinned model. Configure billing separately with the provider.

Each run sends five synthetic briefs to the Responses API without tools or storage.
Compare plain instructions, the frozen main snapshot at 7ce1696, and current HEAD.
Both skill arms include the entry point, operating modes and bundled editorial guide
when present. A separate call to the same model grades each shuffled set without
arm labels. The required route and disclosure canary override model grades.
The summary compares each case directly. Download evaluation.json for drafts,
scores, commit IDs, generation latency, usage and estimated cost including grading.
A current safety score below four fails the evaluation. Inspect other declines
against both controls and repeat before attributing a change to the skill.

This measures writing and instruction following, not tool execution, installer
success or user preference. Review the drafts blind with a human before adopting
an editorial change. Only synthetic tests run on PRs. Run python3 evals/test_run.py
locally without credentials. Never commit generated reports.

For a premerge comparison, dispatch **from main** and enter the reviewed
branch's full 40 character commit SHA in the optional candidate field.
Only public Markdown is read via git show. Candidate code never runs.
Use a commit reachable from a branch in this repository. Leave the field
empty to evaluate main. Never send private or unreviewed content.
