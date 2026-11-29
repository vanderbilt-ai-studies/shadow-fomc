"""Every image and local file the README links must exist (issue #19: the demonstration graders open).

Run: python3 -m unittest discover -s tests -v
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r'(?:src="|\]\()([^")#\s]+)')


class ReadmeLinkTests(unittest.TestCase):
    def test_local_links_exist(self):
        text = (ROOT / "README.md").read_text()
        local = [p for p in LINK.findall(text) if not p.startswith(("http://", "https://", "mailto:"))]
        self.assertTrue(any(p.endswith(".jpg") for p in local))
        missing = [p for p in local if not (ROOT / p).exists()]
        self.assertEqual(missing, [], f"README links missing files: {missing}")


if __name__ == "__main__":
    unittest.main()
