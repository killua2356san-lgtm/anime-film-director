"""Regression cases for valid morphology and missing mechanics evidence."""
import importlib.util
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

spec = importlib.util.spec_from_file_location(
    "semantic", Path(__file__).resolve().parents[1] / "scripts/check_semantic.py"
)
semantic = importlib.util.module_from_spec(spec)
spec.loader.exec_module(semantic)


def matches(area, text):
    return all(re.search(p, text, re.I) for p in semantic.REQUIRED[area])


class SemanticRegression(unittest.TestCase):
    def test_valid_recovery_forms(self):
        for word in ("recover", "recovers", "recovered", "recovering", "recovery",
                     "recoil", "recoils", "follow-through", "follow through"):
            with self.subTest(word=word):
                self.assertTrue(matches("mechanics", f"PHYSICS contact result {word}"))

    def test_required_evidence_stays_required(self):
        for text in ("contact recover", "PHYSICS recover", "PHYSICS contact result",
                     "PHYSICS contact recoverable", "PHYSICS contact unrecovered",
                     "PHYSICS contact recoveryless", "PHYSICS contact fast motion"):
            with self.subTest(text=text):
                self.assertFalse(matches("mechanics", text))

    def test_explicit_counts_with_identity_adjectives(self):
        for count in ("Exactly two fighters", "Exactly two original fighters",
                      "Exactly two named fighters", "Exactly 2 characters"):
            self.assertTrue(matches("characters", "CHARACTERS " + count))
        for vague in ("Exactly some fighters", "Exactly many characters", "two fighters"):
            self.assertFalse(matches("characters", "CHARACTERS " + vague))

    def test_keyword_stuffed_junk_fails_without_shot_evidence(self):
        junk = """CHARACTERS Exactly two fighters. LOCATION MAP screen-left screen-right.
CAMERA LIFE camera lens. PHYSICS contact recoil follow-through. LIGHTING source material.
AUDIO music silence. FINAL ending. camera source sound last result contact recovery.
"""
        with tempfile.NamedTemporaryFile("w", encoding="utf-8") as prompt:
            prompt.write(junk)
            prompt.flush()
            result = subprocess.run(
                [sys.executable, str(Path(__file__).resolve().parents[1] / "scripts/check_semantic.py"),
                 prompt.name, "--seconds", "10"],
                capture_output=True, text=True, check=False,
            )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("keyword preflight", result.stdout)

    def test_real_shipped_sample_passes_keyword_preflight(self):
        prompt = Path(__file__).resolve().parents[1] / "examples/text-to-prompt-video.txt"
        result = subprocess.run(
            [sys.executable, str(Path(__file__).resolve().parents[1] / "scripts/check_semantic.py"),
             str(prompt), "--seconds", "10"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("OK keyword preflight", result.stdout)


if __name__ == "__main__":
    unittest.main()
