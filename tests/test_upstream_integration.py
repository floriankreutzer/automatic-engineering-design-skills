"""Protect fork-specific entrypoints and exercise the new reviewed gesture example."""
import json
from pathlib import Path
import re
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
OLD_SKILLS = set('21st-design-research animate animate-expo animation-performance animation-vocabulary apple-design ask-sonner break-ui design-taste-frontend emil-design-eng find-animation-opportunities impeccable improve-animations mobile-native pavurel-app-design pavurel-web-design pick-ui-library prototype review-animations workplace-app-design write-swift'.split())
NEW_SKILLS = set('ask-emil choreograph find-me-a-prompt fix-layout-shift gestures learn-taste ui-research'.split())

class UpstreamIntegrationTests(unittest.TestCase):
    def test_existing_entrypoints_and_new_scoped_skills(self):
        data = json.loads((ROOT / 'packaging/pavurel-design/skill-catalog.json').read_text())
        self.assertEqual({row['name'] for row in data['skills']}, OLD_SKILLS | NEW_SKILLS | {'kreutzer-home-ios-design'})
        for name in NEW_SKILLS:
            with self.subTest(name=name):
                text = (ROOT / 'skills' / name / 'SKILL.md').read_text()
                self.assertIn('[the mandatory skill policy](references/skill-policy.md)', text)
                self.assertIn('In read-only work, report evidence and proposed changes only.', text)
                self.assertNotIn('disable-model-invocation: true', text)
    def test_untrusted_external_prompt_and_auth_sources_are_not_packaged(self):
        self.assertFalse(any((ROOT / '.claude-plugin').glob('*.json')))
        self.assertFalse((ROOT / 'skills/find-me-a-prompt/PROMPTS.md').exists())
        self.assertIn('Do not fetch or run one unless independently relevant and authorized', (ROOT / 'skills/find-me-a-prompt/SKILL.md').read_text())
        self.assertIn('Do not install tools, save authentication state, access live records or submit forms', (ROOT / 'skills/fix-layout-shift/SKILL.md').read_text())
        self.assertIn('Do not read private transcript directories', (ROOT / 'skills/learn-taste/SKILL.md').read_text())
    def test_directional_release_example_on_synthetic_values(self):
        text = (ROOT / 'skills/animate-expo/RECIPES.md').read_text()
        code = re.search(r'```js\n(const side = Math.sign\(x.get\(\)\);.*?const dismiss = .*?;)\n```', text, re.S).group(1)
        js = '''const assert = require('node:assert/strict');
        function run(position, velocityX) { const x = {get: () => position};
        const e = {velocityX}; const project = v => v / 2; const SWIPE_THRESHOLD = 100;
        '''+code+'''\nreturn dismiss; }
        assert.equal(run(120, 0), true);
        assert.equal(run(-120, 0), true);
        assert.equal(run(120, -500), false);
        assert.equal(run(-120, 500), false);
        assert.equal(run(10, 300), true);
        assert.equal(run(-10, -300), true);
        assert.equal(run(20, 0), false);
        assert.equal(run(0, 0), false);'''
        subprocess.run(['node', '-e', js], check=True)
