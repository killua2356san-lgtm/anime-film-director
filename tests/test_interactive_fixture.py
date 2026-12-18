"""Structural regression for the recorded interactive-intake package."""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "tests" / "fixtures" / "interactive-intake" / "answered-turn"


class InteractiveFixtureStructure(unittest.TestCase):
    def test_recorded_package_contains_intake_and_delivery_blocks(self):
        text = "\n".join(path.read_text(encoding="utf-8") for path in PACKAGE.rglob("*") if path.is_file())
        for required in (
            "INTAKE LOCKS",
            "Nano Banana 3",
            "VIDEO",
            "SHOT",
            "BEAT",
            "preflight",
        ):
            self.assertIn(required.lower(), text.lower(), required)

    def test_recorded_text_to_prompt_fixture_has_route_specific_shape(self):
        scene = (PACKAGE / "SCENE-DESIGN.md").read_text(encoding="utf-8")
        prompt = (PACKAGE / "PROMPT.txt").read_text(encoding="utf-8")
        self.assertIn("Duration:** 45 seconds", scene)
        self.assertIn("Production route:** Text-to-Prompt", scene)
        self.assertIn("Exactly two original fighters", prompt)
        self.assertIn("45-second", prompt)
        self.assertIn("SCENE CONTEXT", prompt)
        self.assertIn("Text-to-Video", prompt)
        self.assertNotIn("START-FRAME", prompt)
        self.assertNotIn("END-FRAME", prompt)


if __name__ == "__main__":
    unittest.main()
