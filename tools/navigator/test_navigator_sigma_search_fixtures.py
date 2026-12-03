"""Inert title/path fixtures for the finite lower-plus-sigma search policy."""
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import navigator

CASES = [
    *[('ΟΣ notes', 'a.md', query, True) for query in ('Σ', 'σ', 'ς')],
    *[('Guide', 'notes/ΟΣ/a.md', query, True) for query in ('Σ', 'σ', 'ς')],
    ('CAFÉ guide', 'a.md', 'café', True),
    ('Οδηγός', 'a.md', 'οΔΗΓΌΣ', True),
    ('Guide', 'a.md', 'unrelated', False),
    ('Guide', 'a.md', '', True),
    ('Guide', 'a.md', '   ', True),
    ('ΟΣ notes', 'a.md', '  Σ  ', True),
]

class NavigatorSigmaSearchFixtures(unittest.TestCase):
    def test_python_title_and_path_matching(self):
        for title, path, query, expected in CASES:
            with self.subTest(title=title, path=path, query=query):
                entry = {'title': title, 'path': path}
                self.assertEqual(bool(navigator.filter_notes([entry], query)), expected)

    @unittest.skipUnless(shutil.which('node'), 'Node is not installed')
    def test_actual_browser_search_function_matches_the_same_cases(self):
        start = navigator.APP_SCRIPT.index('  function noteMatches(')
        end = navigator.APP_SCRIPT.index('  function nodeByPath(', start)
        function = navigator.APP_SCRIPT[start:end]
        script = (function + '\nconst cases = ' + json.dumps(CASES) + ';\n'
                  'process.stdout.write(JSON.stringify(cases.map(c => noteMatches(c[0], c[1], c[2]))));')
        result = subprocess.run([shutil.which('node'), '-'], input=script, text=True, encoding="utf-8",
                                capture_output=True, check=True)
        self.assertEqual(json.loads(result.stdout), [case[3] for case in CASES])

if __name__ == '__main__':
    unittest.main()
