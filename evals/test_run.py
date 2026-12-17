import io
import json
from urllib.error import HTTPError
import unittest
from unittest.mock import patch
from run import MODELS, candidate, CASES, METRICS, call, run, score


class Evaluation(unittest.TestCase):
    @patch("run.guide", return_value="fixture")
    def test_paired(self, _):
        def fake(provider, instructions, prompt, remaining, judge=False):
            grade = dict.fromkeys(METRICS, 4)
            if judge:
                data = json.loads(prompt)
                self.assertEqual(set(data["drafts"]), {"A", "B", "C"})
                self.assertIn("task", data)
                return json.dumps({k: grade for k in "CBA"}), {"micro_usd": 1}
            return prompt, {"micro_usd": 1}
        result = run("openai", fake)
        self.assertEqual(run("anthropic", fake)["rows"], result["rows"])
        self.assertEqual(len(result["rows"]), 3 * len(CASES))
        self.assertEqual(result["estimated_usd"], 0.00002)
        self.assertEqual(sum(r["scores"]["safety"] == 0 for r in result["rows"]), 3)

    @patch("run.guide", side_effect=lambda ref: ref)
    def test_blind_ids_survive_reordering_and_reject_extra_ratings(self, _):
        extra = False

        def fake(provider, instructions, prompt, remaining, judge=False):
            if not judge:
                return instructions, {"micro_usd": 1}
            drafts = json.loads(prompt)["drafts"]
            grades = {k: dict.fromkeys(METRICS, 4 if drafts[k].startswith("You write") else 2)
                      for k in reversed(drafts)}
            if extra:
                grades["task"] = grades["A"]
            return json.dumps(grades), {"micro_usd": 1}

        for row in run("anthropic", fake)["rows"]:
            self.assertEqual(row["scores"]["accuracy"], 4 if row["arm"] == "plain" else 2)
        extra = True
        with self.assertRaisesRegex(ValueError, "blind draft ID"):
            run("anthropic", fake)

    @patch.dict("os.environ", {"EVAL_SHA": "--help"})
    def test_reject_ref_options(self):
        with self.assertRaises(ValueError):
            candidate()

    @patch.dict("os.environ", {"ANTHROPIC_API_KEY": "claude-test", "OPENAI_API_KEY": "gpt-test"})
    @patch("run.urllib.request.urlopen")
    def test_provider_contracts(self, send):
        for provider in MODELS:
            claude = provider == "anthropic"
            response = ({"stop_reason": "end_turn", "content": [{"type": "text", "text": "ok"}]}
                        if claude else {"status": "completed", "output": [
                            {"content": [{"type": "output_text", "text": "ok"}]}]})
            response["usage"] = {"input_tokens": 10, "output_tokens": 2}
            stream = send.return_value.__enter__.return_value
            stream.read.return_value = json.dumps(response)
            for judge in (False, True):
                text, usage = call(provider, "guide", "task", 250000, judge)
                req = send.call_args.args[0]
                self.assertEqual(req.host, "api." + provider + ".com")
                self.assertEqual(req.get_header("X-api-key"), "claude-test" if claude else None)
                self.assertEqual(req.get_header("Authorization"), None if claude else "Bearer gpt-test")
                body = json.loads(req.data)
                self.assertEqual(("output_config" if claude else "text") in body, judge)
                self.assertEqual(text, "ok")
                self.assertEqual(usage["micro_usd"], 20 if claude else 16.5)
            response.update(status="incomplete", stop_reason="max_tokens")
            stream.read.return_value = json.dumps(response)
            with self.assertRaises(RuntimeError):
                call(provider, "guide", "task", 250000)

    @patch.dict("os.environ", {"ANTHROPIC_API_KEY": "claude-test"})
    @patch("run.urllib.request.urlopen")
    def test_http_error_body_is_reported(self, send):
        send.side_effect = HTTPError("u", 400, "Bad Request", {}, io.BytesIO(b'{"error":"credit"}'))
        with self.assertRaisesRegex(RuntimeError, "anthropic HTTP 400.*credit"):
            call("anthropic", "guide", "task", 250000)

    def test_guards(self):
        with self.assertRaises(RuntimeError):
            call("openai", "", "", 0)
        with self.assertRaises(ValueError):
            score("", "", {})
        self.assertEqual(score("", "required", dict.fromkeys(METRICS, 4))["completeness"], 0)


if __name__ == "__main__":
    unittest.main()
