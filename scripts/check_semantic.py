#!/usr/bin/env python3
"""Lightweight independent semantic preflight for a director prompt.

This is intentionally separate from validate_prompt.py: it checks whether the
prompt states the production causes that a structural timing check cannot see.
It does not claim model adherence or generated quality.
"""
from pathlib import Path
import re
import sys


REQUIRED = {
    "characters": [r"CHARACTERS|character", r"\bexactly\s+(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten)\s+(?:(?:original|named)\s+)?(?:characters|fighters)\b"],
    "geography": [r"LOCATION MAP", r"screen-left", r"screen-right"],
    "camera": [r"CAMERA LIFE|camera", r"camera|lens|fov"],
    # Keep PHYSICS and contact mandatory. Accept the valid word family
    # recover/recovered/recovering/recovery without accepting a vague motion
    # description in its place.
    "mechanics": [r"\bPHYSICS\b", r"\bcontact\b", r"\b(?:recoil(?:s|ed|ing)?|recover(?:y|s|ed|ing)?|follow[- ]through)\b"],
    "effects": [r"LIGHTING", r"source|material|sparks|dust|glass|water|steam"],
    "audio": [r"AUDIO", r"silence|rain|music|sound|foley"],
    "ending": [r"last|final|aftermath|ends|ending", r"9\.4|9\.5|10\.0|10s|10 seconds|F\d+|\b\d+(?:\.\d+)?\s*seconds\b"],
}


def main():
    if len(sys.argv) != 2:
        print("usage: check_semantic.py PROMPT")
        return 2
    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    low = text.lower()
    failures = []
    for label, patterns in REQUIRED.items():
        if not all(re.search(pattern, low, re.I) for pattern in patterns):
            failures.append(label)
    if failures:
        print("FAIL semantic areas:", ", ".join(failures))
        return 1
    print("OK semantic preflight: characters/geography/camera/mechanics/effects/audio/ending")
    print("LIMIT: this check cannot establish a generated take")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
