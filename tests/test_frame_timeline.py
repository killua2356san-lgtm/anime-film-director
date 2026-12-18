"""CLI regressions for frame-contiguous and Ultra-Fast micro-shot validation."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

VALIDATOR = Path(__file__).resolve().parents[1] / "scripts/validate_prompt.py"
BASE = """SCENE CONTEXT
0.00–1.00 exactly two fighters, silence, no logos, on ones
CHARACTERS
LOCATION MAP
FIRST FRAME
OPTICS
CAMERA LIFE
SHOTS
PHYSICS
LIGHTING
AUDIO
STYLE
QUALITY
POSITIVE CONSTRAINTS
RHYTHM MODE: MIXED RHYTHM with ULTRA-FAST MICRO-CUT SAKUGA
MASTER ACTION BEAT GRID
MICRO-SHOT LIST
SECONDARY ANIMATION MAP
PHYSICAL STATE CONTINUITY
CAMERA-PHYSICS MAP
IMPACT AND SMEAR SCHEDULE
FRAME-ACCURATE TIMELINE
DETAILED DIRECTOR TIMELINE
VIDEO GENERATION PROMPT
POST-PRODUCTION INSTRUCTIONS
VALIDATION REPORT
MS001 F0000–F0012 | 12 frames | MODE=ULTRA | camera / action / result / transition
MS002 F0012–F0024 | 12 frames | MODE=ULTRA | camera / action / result / transition
"""


class FrameTimelineRegression(unittest.TestCase):
    def run_check(self, text, *flags):
        with tempfile.NamedTemporaryFile("w", encoding="utf-8") as prompt:
            prompt.write(text)
            prompt.flush()
            return subprocess.run(
                [sys.executable, str(VALIDATOR), prompt.name, "--seconds", "1",
                 "--fps", "24", "--frame-accurate", *flags],
                capture_output=True, text=True, check=False,
            )

    def test_contiguous_micro_shots_pass(self):
        result = self.run_check(BASE, "--micro-cut")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("F0000 -> F0024, 2 micro-shots", result.stdout)

    def test_gap_fails(self):
        text = BASE.replace("F0012–F0024", "F0013–F0024")
        result = self.run_check(text)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("gap or overlap", result.stdout)

    def test_overlap_fails(self):
        text = BASE.replace("F0012–F0024", "F0011–F0024")
        result = self.run_check(text)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("gap or overlap", result.stdout)

    def test_missing_fps_metadata_fails_adaptive_package_check(self):
        result = self.run_check(BASE, "--adaptive-fps")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("PROJECT TIMELINE FPS", result.stdout)

    def test_ultra_shot_over_half_second_fails(self):
        text = BASE.replace("F0000–F0012 | 12 frames", "F0000–F0013 | 13 frames")
        text = text.replace("F0012–F0024 | 12 frames", "F0013–F0024 | 11 frames")
        result = self.run_check(text, "--micro-cut")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("exceeds 12 frames", result.stdout)

    def test_standard_long_shot_allowed_in_mixed_mode(self):
        text = BASE.replace(
            "MS001 F0000–F0012 | 12 frames | MODE=ULTRA",
            "MS001 F0000–F0018 | 18 frames | MODE=STANDARD",
        ).replace("MS002 F0012–F0024 | 12 frames | MODE=ULTRA",
                  "MS002 F0018–F0024 | 6 frames | MODE=ULTRA")
        result = self.run_check(text, "--micro-cut")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
