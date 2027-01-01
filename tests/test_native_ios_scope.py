"""Verify native routing, catalog coverage, and the external-specialist boundary."""
import json
from pathlib import Path
import re
import unittest
ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / 'skills/kreutzer-home-ios-design'
NATIVE_BASELINE = {'kreutzer-home-ios-design', 'apple-design', 'write-swift', '21st-design-research', 'impeccable', 'design-taste-frontend', 'break-ui'}
OTHER = {'workplace-app-design', 'pavurel-app-design', 'pavurel-web-design', 'animate', 'review-animations', 'animation-performance', 'mobile-native', 'pick-ui-library', 'ask-sonner', 'animate-expo', 'fix-layout-shift'}

class NativeIOSScopeTests(unittest.TestCase):
    def test_native_scope_exactly_once_and_web_not_required(self):
        catalog = json.loads((ROOT/'packaging/pavurel-design/skill-catalog.json').read_text())
        names = {s['name'] for s in catalog['skills']}
        matrix = (PROFILE/'references/required-design-review.md').read_text()
        rows = re.findall(r'^\| `([a-z0-9-]+)` \| ([^|]+) \| ([^|]+) \|$', matrix, re.M)
        self.assertCountEqual([n for n,_,_ in rows], names)
        self.assertEqual(len(names), 29)
        self.assertEqual({n for n,scope,_ in rows if scope=='Baseline'}, NATIVE_BASELINE)
        self.assertEqual({n for n,scope,_ in rows if scope.startswith('Other')}, OTHER)
        self.assertTrue(all(reason.strip() for _,_,reason in rows))
        self.assertNotIn('swiftui-expert-skill',names)
        self.assertIn('swiftui-expert:swiftui-expert-skill',matrix)
        self.assertIn('not a bundled 30th skill',matrix)
    def test_native_contract_and_policy_are_reviewed(self):
        body = (PROFILE/'SKILL.md').read_text()
        for text in ['iOS 18','Swift language mode 6','DE/EN/RU','VoiceOver','no silent network fallback','not a second backend or second AI runtime','signed device','private account boundaries']:
            self.assertIn(text,body)
        self.assertIn('missing source is blocked',(ROOT/'SKILL_POLICY.md').read_text())
        self.assertIn('Native research uses Apple HIG',(ROOT/'SKILL_POLICY.md').read_text())
        self.assertIn('For native iOS, use 21st for visual patterns only',(ROOT/'skills/21st-design-research/SKILL.md').read_text())
    def test_manifest_and_native_policy_copy(self):
        m=json.loads((ROOT/'packaging/pavurel-design/plugin.json').read_text())
        self.assertEqual(m['version'],'1.4.0')
        self.assertIn('29 design skills',m['description'])
        self.assertEqual((PROFILE/'references/skill-policy.md').read_bytes(),(ROOT/'SKILL_POLICY.md').read_bytes())
