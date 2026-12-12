"""Verify the offline editorial bundle against the reviewed project dependency."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
source = root / ".agents/skills/humanizer"
pin = json.loads((root / "skills-lock.json").read_text())["skills"]["humanizer"]
assert pin["source"] == "blader/humanizer"
assert pin["commit"] == "a32f24407364c74c812b43c15926d638bee1e072"
guide = (source / "SKILL.md").read_bytes()
assert hashlib.sha256(guide).hexdigest() == "3013910ef5433dab12f0d2b86d9cf9e3421a253ef986518a68ef07aa29629bdc"
license_text = (source / "LICENSE").read_bytes()
assert b"Copyright (c) 2025 Siqi Chen" in license_text
assert (root / "references/humanizer.md").read_bytes() == guide + license_text
assert "references/humanizer.md" in (root / "SKILL.md").read_text()
