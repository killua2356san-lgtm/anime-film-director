"""Checks the Claude installation guide's portable package contract."""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ClaudeInstallDoc(unittest.TestCase):
    def test_doc_matches_skill_name_and_excludes_repository_only_dirs(self):
        doc = (ROOT / "CLAUDE-SKILL-INSTALL.md").read_text(encoding="utf-8")
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        name = re.search(r"^name:\s*([^\s]+)\s*$", skill, re.M).group(1)
        folder = re.search(r"root folder is exactly `([^`]+/)`", doc, re.I).group(1).rstrip("/")
        self.assertEqual(folder, name)
        self.assertIn("tests/", doc)
        self.assertIn("docs/", doc)
        self.assertIn("'anime-film-director/tests/*'", doc)
        self.assertIn("'anime-film-director/docs/*'", doc)


if __name__ == "__main__":
    unittest.main()
