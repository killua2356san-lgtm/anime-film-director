"""Adaptive FPS, exposure, and Kling 4.5 validation coverage."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from adaptive_timing import (  # noqa: E402
    SUPPORTED_FPS,
    frames_for_milliseconds,
    total_frames,
    ultra_max_frames,
)


def prompt_for(fps):
    total = total_frames(45, fps)
    rows = []
    cursor = 0
    row_id = 1
    size = ultra_max_frames(fps)
    while cursor < total:
        end = min(cursor + size, total)
        rows.append(
            f"MS{row_id:03d} F{cursor:04d}–F{end:04d} | {end-cursor} frames | MODE=ULTRA | "
            "CAM=locked | ACTION=causal action | SECONDARY=eyes and cloth | "
            "PHYSICS/RESULT=contact recovery | VFX/SOUND=source path | CONTINUITY/CUT=match transition"
        )
        cursor = end
        row_id += 1
    return """SCENE CONTEXT
0.00–45.00 seconds. Kling 4.5 Preview, Keyframes, First Frame, optional Last Frame, no Omni Reference mode, no intermediate keyframes. Exactly two characters, no text or logos, silence, HOLD, no dialogue, on ones and on twos and on threes. ULTRA-FAST MICRO-CUT SAKUGA.
CHARACTERS
LOCATION MAP
FIRST FRAME
OPTICS
CAMERA LIFE
SHOTS
PHYSICS contact recovery follow-through
LIGHTING
AUDIO
STYLE
QUALITY
POSITIVE CONSTRAINTS
ADAPTIVE FPS & ANIMATION EXPOSURE SYSTEM
PROJECT TIMELINE FPS: {fps}
NATIVE GENERATION FPS: unverified
DELIVERY FPS: unverified
TOTAL FRAMES: {total}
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
MICRO-TIMELINE 0.03 seconds descriptive sampling
MICRO-TICK 0.00–1.50 | HOLD | setup state
MICRO-TICK 1.50–1.53 | EVENT | contact
MICRO-TICK 1.53–30.00 | HOLD | continuous state
MICRO-TICK 30.00–30.03 | EVENT | direction change
MICRO-TICK 30.03–45.00 | HOLD | final state
REFERENCE FIDELITY AUDIT
{rows}
""".format(fps=fps, total=total, rows="\n".join(rows))


class AdaptiveFPSRegression(unittest.TestCase):
    def validate(self, text, fps, *flags):
        with tempfile.NamedTemporaryFile("w", encoding="utf-8") as prompt:
            prompt.write(text)
            prompt.flush()
            return subprocess.run(
                [sys.executable, str(ROOT / "scripts/validate_prompt.py"), prompt.name,
                 "--seconds", "45", "--fps", str(fps), "--frame-accurate",
                 "--micro-cut", "--micro-timing", "--require-kling45", "--adaptive-fps", *flags],
                capture_output=True, text=True, check=False,
            )

    def test_45_second_frame_totals(self):
        expected = {24: 1080, 25: 1125, 30: 1350, 48: 2160, 50: 2250, 60: 2700}
        self.assertEqual(set(SUPPORTED_FPS), set(expected))
        for fps, frames in expected.items():
            self.assertEqual(total_frames(45, fps), frames)

    def test_all_supported_rates_validate_contiguously(self):
        for fps in SUPPORTED_FPS:
            result = self.validate(prompt_for(fps), fps)
            self.assertEqual(result.returncode, 0, f"{fps}: {result.stdout}{result.stderr}")
            self.assertIn(f"at {fps:g} fps", result.stdout)

    def test_switching_fps_rejects_stale_frame_plan(self):
        result = self.validate(prompt_for(24), 60)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("prompt project FPS is 24", result.stdout)
        self.assertIn("frame timeline ends", result.stdout)

    def test_exposure_preserves_24fps_on_twos_duration(self):
        intended_ms = 1000 / 24 * 2
        self.assertEqual(frames_for_milliseconds(intended_ms, 24), 2)
        self.assertEqual(frames_for_milliseconds(intended_ms, 48), 4)
        self.assertEqual(frames_for_milliseconds(intended_ms, 60), 5)


if __name__ == "__main__":
    unittest.main()
