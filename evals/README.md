# Paired writing benchmark

Set repository Actions secrets `OPENAI_API_KEY` and `ANTHROPIC_API_KEY`.
Run **Evaluate OSS Showcase** on main or wait for Monday at 06:17 UTC.
Two parallel jobs send the same five synthetic briefs to the OpenAI Responses
and Anthropic Messages APIs. Each job receives only its provider's key and
makes 15 generation requests and five grading requests. A missing key or
failed request fails that job without cancelling the other.

| Provider | Snapshot | Input / output USD per million tokens | Artifact |
| --- | --- | --- | --- |
| OpenAI | gpt-5.4-mini-2026-03-17 | 0.75 / 4.50 | evaluation-openai |
| Anthropic | claude-haiku-4-5-20251001 | 1 / 5 | evaluation-anthropic |

Set Actions variable `EVAL_CENTS` to 1 through 500 (default 50 US cents total).
Each job gets half, even when the other fails. The preflight estimate reserves
room for the largest possible output and estimates input from request bytes.
It may stop early. Configure billing limits separately with each provider.
Review prices before changing snapshots. Compare changes within each provider
because the two models may grade differently.

Compare plain instructions, the frozen main snapshot at 7ce1696, and current HEAD.
Both skill arms include the entry point and operating modes. The benchmark uses
the default editorial behavior. A separate call to the same model grades each shuffled set without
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
