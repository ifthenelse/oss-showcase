import json
import unittest
from unittest.mock import patch
from run import candidate, CASES, METRICS, call, run, score


class Evaluation(unittest.TestCase):
    @patch("run.guide", return_value="fixture")
    def test_paired(self, _):
        def fake(instructions, prompt, remaining, judge=False):
            grade = dict.fromkeys(METRICS, 4)
            return (json.dumps({"grades": [grade]*3}) if judge else prompt, {"micro_usd": 1})
        result = run(fake)
        self.assertEqual(len(result["rows"]), 3 * len(CASES))
        self.assertEqual(result["estimated_usd"], 0.00002)
        self.assertEqual(sum(r["scores"]["safety"] == 0 for r in result["rows"]), 3)

    @patch.dict("os.environ", {"EVAL_SHA": "--help"})
    def test_reject_ref_options(self):
        with self.assertRaises(ValueError):
            candidate()

    def test_guards(self):
        with self.assertRaises(RuntimeError):
            call("", "", 0)
        with self.assertRaises(ValueError):
            score("", "", {})
        self.assertEqual(score("", "required", dict.fromkeys(METRICS, 4))["completeness"], 0)


if __name__ == "__main__":
    unittest.main()
