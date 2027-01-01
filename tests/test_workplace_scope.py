"""Check the published instructions as data, without simulating an agent."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "skills/workplace-app-design"
MATRIX = (PROFILE / "references/required-design-review.md").read_text(encoding="utf-8")
POLICY = (ROOT / "SKILL_POLICY.md").read_text(encoding="utf-8")
CATALOG = json.loads((ROOT / "packaging/pavurel-design/skill-catalog.json").read_bytes())
NAMES = {entry["name"] for entry in CATALOG["skills"]}


class WorkplaceScopeTests(unittest.TestCase):
    def test_every_skill_has_one_decision_with_a_reason(self):
        rows = re.findall(r"^\| `([a-z0-9-]+)` \| ([^|]+) \| ([^|]+) \|$", MATRIX, re.M)
        self.assertCountEqual([name for name, _, _ in rows], NAMES)
        self.assertEqual(len(NAMES), 29)
        self.assertTrue(all(reason.strip() for _, _, reason in rows))
        groups = {}
        for name, scope, _ in rows:
            groups.setdefault(scope, set()).add(name)
        self.assertEqual(groups, {
            "Baseline": {"workplace-app-design", "impeccable", "design-taste-frontend",
                         "emil-design-eng", "mobile-native", "break-ui", "21st-design-research"},
            "Other product": {"pavurel-app-design", "pavurel-web-design"},
            "Other surface": {"kreutzer-home-ios-design"},
            "Stack": {"ask-sonner", "write-swift", "animate-expo"},
            "Task": {"apple-design", "pick-ui-library", "prototype", "find-animation-opportunities",
                     "animate", "review-animations", "animation-performance", "improve-animations",
                     "animation-vocabulary", "ask-emil", "choreograph", "find-me-a-prompt", "fix-layout-shift", "gestures", "learn-taste", "ui-research"},
        })

    def test_workplace_brand_does_not_switch_product(self):
        self.assertIn("Use `workplace-app-design` for Workplace", POLICY)
        self.assertIn("both Home and Pavurel workspaces", POLICY)
        self.assertIn("Other product", MATRIX)
        research = (ROOT / "skills/21st-design-research/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("For Workplace, use `workplace-app-design`", research)
        self.assertIn("For Conference Manager marketing", research)

    def test_installer_and_profile_references(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertCountEqual(re.findall(r"^  --skill ([a-z0-9-]+)", readme, re.M), NAMES)
        entry = (PROFILE / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("(references/required-design-review.md)", entry)
        for ref in re.findall(r"\]\((references/[^)]+)\)", entry):
            self.assertTrue((PROFILE / ref).is_file(), ref)
