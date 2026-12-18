#!/usr/bin/env python3
"""Lightweight keyword preflight with per-shot structural checks.

This remains a lexical aid. It does not establish generated video quality.
"""
from pathlib import Path
import argparse
import re
import sys


REQUIRED = {
    "characters": [r"CHARACTERS|character", r"\bexactly\s+(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten)\s+(?:(?:original|named)\s+)?(?:characters|fighters)\b"],
    "geography": [r"LOCATION MAP", r"screen-left", r"screen-right"],
    "camera": [r"CAMERA LIFE|camera", r"camera|lens|fov"],
    "mechanics": [r"\bPHYSICS\b", r"\b(?:contact|non-contact|noncontact)\b", r"\b(?:recoil(?:s|ed|ing)?|recover(?:y|s|ed|ing)?|follow[- ]through)\b"],
    "effects": [r"LIGHTING", r"source|material|sparks|dust|glass|water|steam"],
    "audio": [r"AUDIO", r"silence|rain|music|sound|foley"],
    "ending": [r"last|final|aftermath|ends|ending|holds|remains"],
}

SHOT_HEADER = re.compile(
    r"^\s*(?:SH\d+\b|SHOT[- ]?\d+\b|\d+(?:\.\d+)?s?\s*[–—-]\s*\d+(?:\.\d+)?s?)",
    re.I | re.M,
)
TIMED_RANGE = re.compile(
    r"(\d+(?:\.\d+)?)\s*s?\s*[–—-]\s*(\d+(?:\.\d+)?)\s*s?\b",
    re.I,
)
CONTACT_WORDS = re.compile(
    r"\b(?:contact|non[- ]contact|noncontact|impact|strike|strikes|hits?|clips?|blocks?|miss(?:es|ed)?|touch(?:es|ed)?|lands?|plants?|footfalls?|splash(?:es|ed)?|redirect(?:s|ed)?|advance(?:s|d)?|steps?|turns?|passes?|throws?|casts?|opens?|swings?|skims?|catches?|braces?|lowers?|raises?|moves?|holds?|separat(?:ed|es)?|unchanged|no crossing)\b",
    re.I,
)
RESULT_WORDS = re.compile(
    r"\b(?:result|recoil(?:s|ed|ing)?|recover(?:y|s|ed|ing)?|follow[- ]through|remains?|holds?|persists?|ends?|settles?|cracks?|splits?|opens?|closes?|stops?|returns?|consequence|establish(?:es|ed)?|begins?|continues?|completes?|sets?|keeps?|stays?|visible|readable|clear|new distance|final wide|next state|strains?|vibrates?|sways?|rattles?|tension|pressure)\b",
    re.I,
)


def shot_blocks(text):
    matches = list(SHOT_HEADER.finditer(text))
    return [text[m.start():matches[i + 1].start() if i + 1 < len(matches) else len(text)]
            for i, m in enumerate(matches)
            if not re.match(r"^\s*SHOTS\s*$", m.group(0), re.I)]


def shot_ranges(text):
    ranges = []
    for block in shot_blocks(text):
        match = TIMED_RANGE.search(block[:240])
        if match:
            ranges.append((float(match.group(1)), float(match.group(2))))
    return ranges


def main():
    parser = argparse.ArgumentParser(description="Keyword preflight with per-shot contact/result checks")
    parser.add_argument("prompt")
    parser.add_argument("--seconds", type=float, default=None,
                        help="optional expected final shot time")
    args = parser.parse_args()
    text = Path(args.prompt).read_text(encoding="utf-8")
    low = text.lower()
    failures = []
    for label, patterns in REQUIRED.items():
        if not all(re.search(pattern, low, re.I) for pattern in patterns):
            failures.append(label)

    blocks = shot_blocks(text)
    if not blocks:
        failures.append("shots")
    else:
        for index, block in enumerate(blocks, 1):
            if not CONTACT_WORDS.search(block):
                failures.append(f"shot-{index}-contact-or-non-contact")
            if not RESULT_WORDS.search(block):
                failures.append(f"shot-{index}-result-or-recovery")

    ranges = shot_ranges(text)
    if args.seconds is not None:
        if not ranges:
            failures.append("shot-timing")
        else:
            if abs(ranges[0][0]) > 0.05:
                failures.append("shot-timeline-start")
            if abs(ranges[-1][1] - args.seconds) > 0.05:
                failures.append("shot-timeline-end")

    if failures:
        print("FAIL keyword preflight areas:", ", ".join(failures))
        print("LIMIT: this check is lexical and structural; it cannot establish a generated take")
        return 1
    print("OK keyword preflight: characters/geography/camera/mechanics/effects/audio/ending/shots")
    print("LIMIT: this check is lexical and structural; it cannot establish a generated take")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
