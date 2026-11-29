import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from evals.prepare_trials import prepare, CASES


class TrialFixtureTests(unittest.TestCase):
    def test_paired_fixtures_are_identical_and_unrun(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = prepare(Path(tmp) / 'trials')
            records = json.loads((root / 'trials.json').read_text(encoding='utf-8'))
            self.assertEqual(len(records), 5)
            self.assertEqual(set(x['case'] for x in records), set(CASES))
            for record in records:
                self.assertEqual(record['status'], 'not run')
                self.assertIsNone(record['baseline'])
                self.assertIsNone(record['skill'])
                for name, digest in record['sha256'].items():
                    baseline = (root / record['case'] / 'baseline' / name).read_bytes()
                    skill = (root / record['case'] / 'skill' / name).read_bytes()
                    self.assertEqual(baseline, skill)
                    self.assertEqual(hashlib.sha256(baseline).hexdigest(), digest)

    def test_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / 'trials'
            prepare(target)
            with self.assertRaises(FileExistsError):
                prepare(target)
