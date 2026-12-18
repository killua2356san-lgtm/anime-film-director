"""Regression checks for dated model/tool evidence boundaries."""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ModelProvenance(unittest.TestCase):
    def test_current_model_reference_has_date_sources_and_uncertainty(self):
        text = (ROOT / "references" / "models-and-tools.md").read_text(encoding="utf-8")
        for required in (
            "UNVERIFIED - RECHECK BEFORE USE",
            "not opened in this session",
            "VERIFIED OFFICIAL DOCUMENTATION",
            "UNVERIFIED OR UNCERTAIN",
            "https://kling.ai/feature/kling-4-5-preview",
        ):
            self.assertIn(required, text)

    def test_source_policy_requires_recheck(self):
        text = (ROOT / "references" / "source-status.md").read_text(encoding="utf-8")
        self.assertIn("Recheck claims after 90 days", text)
        self.assertIn("2027-03-18", text)
        self.assertIn("does not verify account access", text)


if __name__ == "__main__":
    unittest.main()
