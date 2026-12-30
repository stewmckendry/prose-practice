import subprocess, sys, unittest
from pathlib import Path
from unittest.mock import patch
from slopometer.core import Finding
from writing import apply, check, rules

class TestWriting(unittest.TestCase):
    def test_short_passage(self): self.assertIn('verb_banned', check('The delay impacted sales.'))

    def test_vocabulary(self): self.assertRegex(rules('banned'), r'(?m)^leverage[ \t]+use$')

    def test_output_streams(self):
        cmd = [Path(sys.executable).with_name('writing'), 'apply']
        result = subprocess.run(cmd, input='We leverage data.', text=True, capture_output=True, check=True)
        self.assertEqual(result.stdout, 'We use data.')
        self.assertIn('[APPLIED]', result.stderr)

class TestApply(unittest.TestCase):
    def test_markdown(self):
        draft, report = apply('- We **leverage** data to enhance reports. Keep `leverage` in code.')
        self.assertEqual(draft, '- We **use** data to improve reports. Keep `leverage` in code.')
        self.assertEqual([(f.text,s) for f,s in report], [
            ('leverage','APPLIED'), ('enhance','APPLIED'), ('**leverage**','SKIPPED')])

    @patch('writing.core.score.score_text')
    def test_conflicts(self, score):
        text = 'abcdefghij'
        def edit(start, end, weight): return Finding('example', None, start, end, text[start:end], weight, 'X')
        findings = [edit(0,3,10), edit(7,9,10), edit(2,5,3), edit(1,2,1), edit(4,6,1), edit(6,7,1)]
        score.return_value.findings = findings
        draft, report = apply(text)
        self.assertEqual(draft, 'abcdefXXj')
        expected = ['CONFLICT','APPLIED','CONFLICT','CONFLICT','CONFLICT','APPLIED']
        self.assertEqual(report, list(zip(findings, expected)))
