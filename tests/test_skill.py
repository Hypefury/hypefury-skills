import csv
import json
import re
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from scripts.evaluate import GUIDE, generate, scenarios
from scripts.package_content_manager import NAME, PLUGIN

SKILL = PLUGIN / 'skills' / NAME
REFERENCES = SKILL / 'references'


def example(path):
    [payload] = re.findall(r'```json\n(.*?)\n```', path.read_text(encoding='utf8'), re.S)
    return json.loads(payload)


class SkillTests(unittest.TestCase):
    def test_entry_and_platform_examples(self):
        entry = (SKILL / 'SKILL.md').read_text(encoding='utf8')
        self.assertRegex(entry, rf'^---\nname: {NAME}\ndescription: .+\n---\n')
        # Standard X account and the TikTok video caption limit.
        limits = {'x': 280, 'threads': 500, 'bluesky': 300, 'linkedin': 3000,
                  'instagram': 2200, 'facebook': 63206, 'tiktok': 2200}
        for network, limit in limits.items():
            with self.subTest(network=network):
                path = f'references/platforms/{network}.md'
                self.assertIn(f']({path})', entry)
                text = (SKILL / path).read_text(encoding='utf8')
                items = re.findall(r'```text\n(.*?)\n```', text, re.S)
                self.assertTrue(items)
                for item in items:
                    self.assertTrue(item.strip())
                    self.assertLessEqual(len(item), limit)

    def test_voice_edit_preserves_existing_rules_and_omits_unrelated_fields(self):
        voice = example(REFERENCES / 'voice-analysis.md')
        self.assertEqual(set(voice), {'tones', 'expertise_field', 'target_audience',
                                      'topics', 'voice_notes'})
        self.assertEqual(voice['tones'], ['educational_howto'])
        for key, limit in [('expertise_field', 255), ('target_audience', 500), ('voice_notes', 5000)]:
            self.assertTrue(0 < len(voice[key].strip()) <= limit)
        self.assertTrue(1 <= len(voice['topics']) <= 10)
        self.assertEqual(len(set(voice['topics'])), len(voice['topics']))
        self.assertTrue(all(0 < len(topic.strip()) <= 100 for topic in voice['topics']))
        self.assertIn('acronyms', voice['voice_notes'])

    def test_review_only_has_no_schedule_or_publish_flags(self):
        plan = example(REFERENCES / 'content-planning.md')
        self.assertEqual(len(plan['posts']), 2)
        for post, network in zip(plan['posts'], ['threads', 'linkedin']):
            self.assertEqual(set(post), {'content'})
            self.assertEqual(list(post['content']), [network])
            self.assertTrue(post['content'][network][0]['text'].strip())

    def test_mixed_batch_keeps_image_on_draft_only(self):
        batch = example(REFERENCES / 'scheduling.md')
        draft, automatic, timed = batch['posts']
        self.assertEqual(set(draft), {'is_draft', 'content'})
        self.assertIs(draft['is_draft'], True)
        self.assertEqual(draft['content']['instagram'][0]['media'], [{'fileIndex': 0}])
        self.assertTrue(batch['files'][0]['download_url'].startswith('https://files.example/'))
        self.assertEqual(set(automatic), {'content'})
        self.assertEqual(set(timed), {'content', 'schedule_time'})
        for post, network in [(automatic, 'threads'), (timed, 'linkedin')]:
            [item] = post['content'][network]
            self.assertEqual(set(item), {'text'})
            self.assertTrue(item['text'].strip())
        self.assertEqual(datetime.fromisoformat(timed['schedule_time']),
                         datetime(2030, 4, 2, 4, tzinfo=timezone.utc))

    def test_approved_week_after_clock_change(self):
        posts = example(GUIDE)['posts']
        self.assertEqual(len(posts), 3)
        for post, day in zip(posts, [4, 7, 8]):
            self.assertEqual(set(post), {'content', 'schedule_time'})
            self.assertIn('“' + post['content']['threads'][0]['text'] + '”', scenarios()['approved'])
            self.assertEqual(datetime.fromisoformat(post['schedule_time']),
                             datetime(2030, 11, day, 14, tzinfo=timezone.utc))

    def test_pairs_keep_identical_requests_and_separate_answer_key(self):
        cases = scenarios()
        self.assertEqual(len(cases), 17)
        key = GUIDE.read_text(encoding='utf8').split('## Answer key')[1]
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp)
            generate(output, 'Sample server instructions')
            for name, request in cases.items():
                self.assertIn(f'| {name} |', key)
                baseline, skill = [(output / variant / f'{name}.md').read_text(encoding='utf8')
                                   for variant in ('baseline', 'skill')]
                self.assertNotIn('## Answer key', skill)
                self.assertIn('Sample server instructions', baseline)
                self.assertIn('## SKILL.md', skill)
                self.assertEqual(re.sub(r'# Skill and references.*?(?=# Simulation and user request)',
                                        '', skill, flags=re.S), baseline)
                self.assertTrue(baseline.endswith(request + '\n'))
            with (output / 'scores.csv').open(encoding='utf8') as f:
                rows = list(csv.reader(f))
            self.assertEqual(len(rows), 69)
            self.assertEqual(len({tuple(row[:3]) for row in rows[1:]}), 68)
            self.assertTrue(all(row[3:] == [''] * 11 for row in rows[1:]))
