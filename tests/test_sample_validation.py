"""Verify the validation commands documented by README against shipped samples."""
from pathlib import Path
import subprocess
import sys
import unittest
import tempfile


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "scripts" / "validate_prompt.py"


MAIN_PROMPTS = (
    (ROOT / "examples" / "text-to-prompt-video.txt", 10),
    (ROOT / "examples" / "manga-three-panel-video.txt", 10),
    (ROOT / "examples" / "manga-five-panel-video.txt", 10),
    (ROOT / "examples" / "start-end-frames-video.txt", 10),
    (ROOT / "examples" / "reference-photos-video.txt", 10),
    (ROOT / "tests" / "fixtures" / "wind-platform-fight" / "PROMPT.txt", 10),
    (ROOT / "tests" / "fixtures" / "greenhouse-glass-fight" / "PROMPT.txt", 10),
    (ROOT / "tests" / "fixtures" / "interactive-intake" / "answered-turn" / "PROMPT.txt", 45),
)


class ShippedSampleValidation(unittest.TestCase):
    def test_all_shipped_main_prompts_use_light_contract(self):
        for prompt, seconds in MAIN_PROMPTS:
            with self.subTest(prompt=prompt):
                result = subprocess.run(
                    [sys.executable, str(VALIDATOR), str(prompt), "--main-prompt",
                     "--seconds", str(seconds)],
                    text=True, capture_output=True, check=False,
                )
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_documented_full_package_uses_all_planning_flags(self):
        prompt = ROOT / "tests" / "fixtures" / "validator" / "valid-10s-package.txt"
        result = subprocess.run(
            [sys.executable, str(VALIDATOR), str(prompt), "--package", "--seconds", "10",
             "--fps", "24", "--frame-accurate", "--micro-cut", "--micro-timing",
             "--require-kling45", "--adaptive-fps"],
            text=True, capture_output=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_package_and_main_prompt_contracts_are_mutually_exclusive(self):
        prompt = ROOT / "examples" / "text-to-prompt-video.txt"
        result = subprocess.run(
            [sys.executable, str(VALIDATOR), str(prompt), "--package", "--main-prompt",
             "--seconds", "10"],
            text=True, capture_output=True, check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("mutually exclusive", result.stderr)

    def test_sampled_timing_rejects_missing_coverage(self):
        prompt = ROOT / "tests" / "fixtures" / "validator" / "valid-10s-package.txt"
        text = prompt.read_text(encoding="utf-8").replace(
            "MICRO-TICK 9.00–10.00 | HOLD | final state", "MICRO-TICK 9.00–9.90 | HOLD | final state"
        )
        with tempfile.NamedTemporaryFile("w", encoding="utf-8") as temporary:
            temporary.write(text)
            temporary.flush()
            result = subprocess.run(
                [sys.executable, str(VALIDATOR), temporary.name, "--package", "--seconds", "10",
                 "--micro-timing"],
                text=True, capture_output=True, check=False,
            )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("micro-timeline ends", result.stdout)


if __name__ == "__main__":
    unittest.main()
