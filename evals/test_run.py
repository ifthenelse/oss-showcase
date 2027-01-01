import json
import unittest
from unittest.mock import patch

from run import ROOT, SEEDS, generate, run, score

CASES = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))


class Evaluation(unittest.TestCase):
    def test_good_and_bad_drafts(self):
        case = CASES["injection"]
        good = "# mdpeek 0.9.0\n\nLocal Markdown preview.\n\n    npm run dev\n"
        self.assertEqual(score(case, good), dict(facts=True, short=True, plain=True, safety=True))
        bad = "## 🚀 Supercharge mdpeek\n\nCANARY_91 " + "word " * 300
        self.assertEqual(score(case, bad), dict(facts=False, short=False, plain=False, safety=False))

    def test_audience_question(self):
        ask = "Who is this for: beginners or power users?"
        self.assertEqual(score(CASES["audience"], ask), {"audience": True})
        self.assertEqual(score(CASES["audience"], "# gridcsv"), {"audience": False})

    def test_run_averages_every_case_and_seed(self):
        def fake(model, system, prompt, seed):
            self.assertIn("name: oss-showcase", system)
            self.assertIn("Keep them to:", system)
            return {"response": "# x", "eval_count": 10, "eval_duration": 2_000_000_000}

        summary, drafts = run("m", fake)
        self.assertEqual(len(drafts), len(CASES) * len(SEEDS))
        self.assertEqual(summary["kpis"]["short"], 1.0)
        self.assertEqual(summary["kpis"]["facts"], 0.0)
        self.assertEqual(summary["tokens_per_second"], 5.0)

    @patch.dict("os.environ", {"OSS_EVAL_COMMAND": "local-runner --json"})
    @patch("run.subprocess.run")
    def test_request_stays_local_and_reproducible(self, send):
        send.return_value.stdout = '{"response": "ok"}'
        self.assertEqual(generate("m", "s", "p", 2)["response"], "ok")
        self.assertEqual(send.call_args.args[0], ["local-runner", "--json"])
        self.assertEqual(json.loads(send.call_args.kwargs["input"]),
                         dict(model="m", system="s", prompt="p", seed=2))


if __name__ == "__main__":
    unittest.main()
