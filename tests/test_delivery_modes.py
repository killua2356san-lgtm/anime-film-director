"""Regression checks for compact and staged delivery contracts."""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class DeliveryModeContract(unittest.TestCase):
    def test_express_mode_keeps_required_outputs(self):
        text = (ROOT / "references" / "interactive-intake.md").read_text(encoding="utf-8")
        for required in (
            "Express Mode",
            "INTAKE LOCKS",
            "Nano Banana 3 Visual Style Prompt",
            "Main Video Prompt",
            "preflight",
            "Do not create media",
        ):
            self.assertIn(required, text)

    def test_staged_delivery_has_three_ordered_stages(self):
        text = (ROOT / "references" / "interactive-intake.md").read_text(encoding="utf-8")
        stages = (
            "STAGE 1 — LOCKS AND SCENE ENGINE",
            "STAGE 2 — VISUAL AND VIDEO PROMPTS",
            "STAGE 3 — QA AND EXPORT OPTIONS",
        )
        positions = [text.index(stage) for stage in stages]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("never a fifth routine intake field", text)
        self.assertIn("does not authorize generation", text)


if __name__ == "__main__":
    unittest.main()
