"""Checks for issue #4's key handling: env var first, then .env; the key is never shown.

Uses fake keys in a temporary folder only.
Run: python3 -m unittest discover -s tests -v
"""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import secrets_env as se  # noqa: E402


class KeyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.env = Path(self.tmp.name) / ".env"
        self.saved = os.environ.pop("FRED_API_KEY", None)

    def tearDown(self):
        if self.saved is not None:
            os.environ["FRED_API_KEY"] = self.saved
        else:
            os.environ.pop("FRED_API_KEY", None)
        self.tmp.cleanup()

    def test_reads_dotenv_formats(self):
        self.env.write_text('# comment\nOTHER=1\nexport FRED_API_KEY="fake-from-file"\n')
        self.assertEqual(se.fred_api_key(self.env), "fake-from-file")

    def test_environment_variable_wins(self):
        self.env.write_text("FRED_API_KEY=fake-from-file\n")
        os.environ["FRED_API_KEY"] = "fake-from-env"
        self.assertEqual(se.fred_api_key(self.env), "fake-from-env")

    def test_missing_key_message_has_no_value(self):
        with self.assertRaises(se.MissingKey) as cm:
            se.fred_api_key(self.env)
        self.assertIn("FRED_API_KEY", str(cm.exception))

    def test_redact(self):
        self.assertEqual(se.redact("https://x?api_key=fake123&f=json", "fake123"),
                         "https://x?api_key=<FRED_API_KEY>&f=json")

    def test_dotenv_is_ignored_by_git(self):
        root = se.REPO_ROOT
        out = subprocess.run(["git", "check-ignore", "-q", str(root / ".env")], cwd=root)
        self.assertEqual(out.returncode, 0, ".env must be ignored by git")


if __name__ == "__main__":
    unittest.main()
