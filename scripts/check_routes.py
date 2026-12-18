#!/usr/bin/env python3
"""Run structural and lexical semantic checks over all four route examples."""
from pathlib import Path
import subprocess
import sys


ROUTES = {
    "text-to-prompt-video.txt": 10,
    "manga-three-panel-video.txt": 10,
    "manga-five-panel-video.txt": 10,
    "start-end-frames-video.txt": 10,
    "reference-photos-video.txt": 10,
}


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    validator = root / "scripts" / "validate_prompt.py"
    semantic = root / "scripts" / "check_semantic.py"
    errors = 0
    for filename, seconds in ROUTES.items():
        prompt = root / "examples" / filename
        if not prompt.exists():
            print(f"ERROR missing {prompt.relative_to(root)}")
            errors += 1
            continue
        result = subprocess.run(
            [sys.executable, str(validator), str(prompt), "--main-prompt", "--seconds", str(seconds)],
            text=True,
            capture_output=True,
        )
        print(f"== {filename} ==")
        print(result.stdout, end="")
        if result.returncode:
            if result.stderr:
                print(result.stderr, end="")
            errors += 1
        result = subprocess.run(
            [sys.executable, str(semantic), str(prompt), "--seconds", str(seconds)],
            text=True,
            capture_output=True,
        )
        print(result.stdout, end="")
        if result.returncode:
            print(result.stderr, end="")
            errors += 1
    print(f"route checks: {errors} failure(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
