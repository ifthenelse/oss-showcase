"""Enforce release policy for the pinned Snyk Agent Scan JSON format."""

import json
from pathlib import Path
import sys


def check(report, expected_skill):
    paths = report["scan_path_responses"]
    if not isinstance(paths, list) or len(paths) != 2:
        raise ValueError("Expected results for the root and packaged skill.")

    for path in paths:
        if path.get("error") is not None or path["server_risks"] != []:
            raise ValueError("Unexpected server result or path error.")
        skill, = path["skill_risks"]
        if skill["name"] != expected_skill or skill.get("error") is not None:
            raise ValueError("Missing or unsuccessful analysis of the expected skill.")
        if not any(item["name"] == "SKILL.md" for item in skill["files"]):
            raise ValueError("Analysis did not include SKILL.md.")

    blocked = False
    for path in paths:
        skill, = path["skill_risks"]
        for name, risk in sorted(skill["risk_indexes"].items()):
            score = risk["score"]
            if type(score) is not int or not 0 <= score <= 1000:
                raise ValueError("Invalid risk score.")
            print(f"Snyk finding {json.dumps(name)}: {score}/1000")
            blocked = blocked or score >= 600
    return blocked


if __name__ == "__main__":
    try:
        report = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        if check(report, sys.argv[2]):
            sys.exit("Snyk reported a high or critical risk. Release blocked.")
    except (OSError, KeyError, TypeError, ValueError, AttributeError):
        sys.exit("Snyk scan results are incomplete or invalid. Release blocked.")
    print("Snyk release policy passed.")
