#!/usr/bin/env python3
"""Structural preflight for a timed anime video prompt.

This checks format and timing only. It cannot prove generation quality.
"""
import argparse
import re
import sys

try:
    from adaptive_timing import SUPPORTED_FPS, total_frames, ultra_max_frames, ultra_min_frames
except ImportError:  # pragma: no cover - supports importing this file from another cwd
    from scripts.adaptive_timing import SUPPORTED_FPS, total_frames, ultra_max_frames, ultra_min_frames


FRAME_ROW = re.compile(
    r"^\s*MS\d+\s+F(\d+)\s*[–—-]\s*F(\d+)\s*\|\s*(\d+)\s*frames\s*\|\s*MODE=(STANDARD|ULTRA|EVENT)\b",
    re.M,
)
MICRO_ROW = re.compile(
    r"^\s*(?:MICRO-TICK|TICK)\s+(\d+(?:\.\d+)?)\s*(?:s)?\s*[–—-]\s*"
    r"(\d+(?:\.\d+)?)\s*(?:s)?\s*\|\s*(HOLD|EVENT)\b",
    re.M | re.I,
)

FULL = ["SCENE CONTEXT", "CHARACTERS", "LOCATION MAP", "FIRST FRAME", "OPTICS",
        "CAMERA LIFE", "SHOTS", "PHYSICS", "LIGHTING", "AUDIO", "STYLE",
        "QUALITY", "POSITIVE CONSTRAINTS"]
IP = ["lightsaber", "jedi", "sith", "naruto", "goku", "one piece", "ghibli",
      "mappa", "ufotable", "marvel", "disney", "pixar", "nike", "adidas",
      "studio "]


def seconds(value):
    value = value.strip().lower().replace("s", "")
    if ":" in value:
        minute, second = value.split(":", 1)
        return int(minute) * 60 + float(second)
    return float(value)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("prompt")
    parser.add_argument("--seconds", type=float, required=True)
    parser.add_argument("--package", action="store_true",
                        help="validate a full planning package plus its model prompt")
    parser.add_argument("--main-prompt", action="store_true",
                        help="validate only the Main Video Prompt sent to the model")
    parser.add_argument("--micro-timing", action="store_true",
                        help="validate sampled event ticks and HOLD ranges in package mode")
    parser.add_argument("--fps", type=float, default=24.0,
                        help="target display frame rate for frame-accurate checks")
    parser.add_argument("--require-kling45", action="store_true",
                        help="require the Kling 4.5 Preview Keyframes route")
    parser.add_argument("--adaptive-fps", action="store_true",
                        help="require explicit project/native/delivery FPS and exposure blocks")
    parser.add_argument("--frame-accurate", action="store_true",
                        help="require a contiguous integer-frame timeline")
    parser.add_argument("--micro-cut", action="store_true",
                        help="require Ultra-Fast micro-shot structure and 0.50s maximum shots")
    parser.add_argument("--strict-reference", action="store_true",
                        help="require the reference reconstruction and fidelity audit contract")
    args = parser.parse_args()
    if args.package and args.main_prompt:
        parser.error("--package and --main-prompt are mutually exclusive")
    text = open(args.prompt, encoding="utf-8").read()
    low = text.lower()
    errors, warnings = [], []
    package_mode = args.package or (not args.main_prompt and (args.frame_accurate or args.micro_cut))
    if args.main_prompt and (args.frame_accurate or args.micro_cut or args.adaptive_fps):
        errors.append("--main-prompt cannot request package-only frame, micro-cut, or adaptive FPS checks")

    if args.fps not in SUPPORTED_FPS:
        errors.append(f"unsupported project FPS {args.fps:g}; choose one of {SUPPORTED_FPS}")

    project_match = re.search(r"^\s*PROJECT TIMELINE FPS\s*:\s*(\d+)\b", text, re.M | re.I)
    if project_match and int(project_match.group(1)) != int(args.fps):
        errors.append(f"prompt project FPS is {project_match.group(1)}, CLI FPS is {args.fps:g}")
    total_match = re.search(r"^\s*(?:TOTAL PROJECT FRAMES|TOTAL FRAMES)\s*:\s*(\d+)\b", text, re.M | re.I)
    if total_match:
        expected_total = int(round(args.seconds * args.fps))
        if int(total_match.group(1)) != expected_total:
            errors.append(f"prompt total frames are {total_match.group(1)}, expected {expected_total}")

    if args.require_kling45:
        if "kling 4.5 preview" not in low:
            errors.append("Kling 4.5 mode requires KLING 4.5 PREVIEW")
        if "keyframes" not in low:
            errors.append("Kling 4.5 mode requires the KEYFRAMES workflow")
        if "omni reference" not in low or "no omni reference" not in low:
            errors.append("Kling 4.5 mode must explicitly state that Omni Reference is unavailable")
        if "intermediate keyframe" not in low or "no intermediate keyframe" not in low:
            errors.append("Kling 4.5 mode must explicitly state that intermediate keyframes are unavailable")
        if "first frame" not in low:
            errors.append("Kling 4.5 mode requires First Frame routing")

    if args.adaptive_fps and package_mode:
        for required in ("project timeline fps", "native generation fps", "delivery fps",
                         "on ones", "on twos", "on threes"):
            if required not in low:
                errors.append(f"adaptive FPS mode requires {required.upper()}")

    if all(re.search(r"^\s*" + re.escape(block) + r"\b", text, re.M) for block in FULL):
        print("OK format: full blocks")
    else:
        missing = [b for b in FULL if not re.search(r"^\s*" + re.escape(b) + r"\b", text, re.M)]
        errors.append("missing blocks: " + ", ".join(missing))

    ranges = []
    pattern = r"(\d+(?:\.\d+)?)(?:s)?\s*[–—-]\s*(\d+(?:\.\d+)?)(?:s)?"
    for start, end in re.findall(pattern, text):
        start, end = float(start), float(end)
        if end > start:
            ranges.append((start, end))
    if not ranges:
        errors.append("no timed ranges")
    else:
        ranges.sort()
        if ranges[0][0] > 0.01:
            errors.append(f"timeline starts at {ranges[0][0]}s")
        coverage_end = ranges[0][1]
        gaps = []
        for start, end in ranges[1:]:
            if start - coverage_end > 0.05:
                gaps.append((coverage_end, start))
            coverage_end = max(coverage_end, end)
        if gaps:
            warnings.append("timeline gaps: " + ", ".join(f"{a:g}-{b:g}s" for a, b in gaps))
        if abs(coverage_end - args.seconds) > 0.05:
            errors.append(f"timeline ends at {coverage_end:g}s, expected {args.seconds:g}s")
        print(f"OK timeline {ranges[0][0]:g}s -> {coverage_end:g}s, {len(ranges)} ranges")

    for word in IP:
        if word in low:
            errors.append(f"possible IP/brand/studio reference: {word.strip()!r}")
    if "exactly" not in low:
        warnings.append("no exact character count")
    if "silence" not in low:
        warnings.append("no named silence or hold")
    if not re.search(r"no text|no logos|abstract colour blocks|abstract color blocks", low):
        warnings.append("no text/logo rule")
    if not re.search(r"on twos|on ones|on threes|drawings per second", low):
        warnings.append("no animation cadence instruction")

    if args.micro_timing and package_mode:
        if "micro-timeline" not in low or "0.03" not in low:
            errors.append("package micro-timing requires a sampled 0.03-second micro-timeline")
        if "hold" not in low:
            warnings.append("micro-timing has no HOLD instruction for unchanged states")
        micro_rows = []
        for start, end, kind in MICRO_ROW.findall(text):
            micro_rows.append((float(start), float(end), kind.upper()))
        if not micro_rows:
            errors.append("package micro-timing requires MICRO-TICK sampled rows")
        else:
            cursor = 0.0
            tolerance = 0.006
            for index, (start, end, kind) in enumerate(micro_rows, 1):
                if end <= start:
                    errors.append(f"micro-tick row {index} has non-positive time range")
                if abs(start - cursor) > tolerance:
                    errors.append(f"micro-tick gap or overlap before row {index}: {cursor:g}s -> {start:g}s")
                for value, label in ((start, "start"), (end, "end")):
                    nearest = round(value / 0.03) * 0.03
                    is_final = abs(value - args.seconds) <= tolerance
                    if abs(value - nearest) > tolerance and not is_final:
                        errors.append(f"micro-tick row {index} {label} {value:g}s is off the 0.03s grid")
                cursor = end
            if abs(cursor - args.seconds) > tolerance:
                errors.append(f"micro-timeline ends at {cursor:g}s, expected {args.seconds:g}s")
            if not any(kind == "HOLD" for _, _, kind in micro_rows):
                warnings.append("sampled micro-timeline has no explicit HOLD range")
    elif args.micro_timing and not package_mode:
        warnings.append("micro-timing is planning-package metadata; skipped for Main Video Prompt mode")

    if args.frame_accurate or args.micro_cut:
        if "frame-accurate timeline" not in low:
            errors.append("frame-accurate mode requires a FRAME-ACCURATE TIMELINE")
        if args.fps <= 0 or abs(args.fps - round(args.fps)) > 1e-9:
            errors.append("frame-accurate mode requires a positive integer fps")
        rows = []
        for start, end, declared, mode in FRAME_ROW.findall(text):
            start, end, declared = int(start), int(end), int(declared)
            rows.append((start, end, declared, mode))
        if not rows:
            errors.append("frame-accurate mode found no MS frame rows")
        else:
            if not re.search(r"^\s*MICRO-SHOT LIST\s*$", text, re.M | re.I):
                errors.append("frame-accurate mode requires a MICRO-SHOT LIST")
            if not re.search(r"^\s*MASTER ACTION BEAT GRID\s*$", text, re.M | re.I):
                errors.append("frame-accurate mode requires a MASTER ACTION BEAT GRID")
            if not re.search(r"^\s*PHYSICAL STATE CONTINUITY\s*$", text, re.M | re.I):
                errors.append("frame-accurate mode requires PHYSICAL STATE CONTINUITY")
            if not re.search(r"^\s*SECONDARY ANIMATION MAP\s*$", text, re.M | re.I):
                errors.append("frame-accurate mode requires a SECONDARY ANIMATION MAP")
            if not re.search(r"^\s*CAMERA-PHYSICS MAP\s*$", text, re.M | re.I):
                errors.append("frame-accurate mode requires a CAMERA-PHYSICS MAP")
            if not re.search(r"^\s*IMPACT AND SMEAR SCHEDULE\s*$", text, re.M | re.I):
                errors.append("frame-accurate mode requires an IMPACT AND SMEAR SCHEDULE")
            cursor = 0
            max_frames = ultra_max_frames(args.fps)
            min_frames = ultra_min_frames(args.fps)
            ultra_rows = 0
            for index, (start, end, declared, mode) in enumerate(rows, 1):
                if end <= start:
                    errors.append(f"MS row {index} has non-positive frame range")
                if start != cursor:
                    errors.append(f"frame gap or overlap before MS row {index}: F{cursor:04d} -> F{start:04d}")
                if declared != end - start:
                    errors.append(f"MS row {index} declares {declared} frames but spans {end-start}")
                if args.micro_cut and mode == "ULTRA":
                    ultra_rows += 1
                if args.micro_cut and mode == "ULTRA" and end - start > max_frames:
                    errors.append(f"MS row {index} exceeds {max_frames} frames in micro-cut mode")
                if args.micro_cut and mode == "ULTRA" and end - start < min_frames:
                    errors.append(f"MS row {index} is shorter than {min_frames} frames in micro-cut mode")
                cursor = end
            expected = total_frames(args.seconds, args.fps)
            if cursor != expected:
                errors.append(f"frame timeline ends at F{cursor:04d}, expected F{expected:04d}")
            else:
                print(f"OK frame timeline F0000 -> F{cursor:04d}, {len(rows)} micro-shots at {args.fps:g} fps")
            if args.micro_cut:
                if "ultra-fast micro-cut sakuga" not in low and "mixed rhythm" not in low:
                    errors.append("micro-cut mode requires explicit ULTRA-FAST MICRO-CUT SAKUGA mode")
                if ultra_rows == 0:
                    errors.append("micro-cut mode found no MODE=ULTRA micro-shots")
                if "secondary animation" not in low:
                    errors.append("micro-cut mode requires secondary animation direction")
                if "transition" not in low:
                    errors.append("micro-cut mode requires shot transition direction")

    if package_mode:
        for required in ("detailed director timeline", "video generation prompt",
                         "post-production instructions", "validation report"):
            if required not in low:
                errors.append(f"package mode requires {required.upper()}")
    elif not args.main_prompt:
        print("INFO mode: auto-selected Main Video Prompt; use --package for planning-package checks")

    estimated_tokens = len(text) / 4
    print(f"ESTIMATE prompt tokens (chars/4): {estimated_tokens:.0f} / 16000")
    if estimated_tokens > 16000:
        warnings.append("ESTIMATE exceeds the documented 16,000-token prompt limit; shorten the model prompt")

    if args.strict_reference:
        if "reference fidelity audit" not in low:
            errors.append("strict reference mode requires a REFERENCE FIDELITY AUDIT")
        if "canon" not in low:
            warnings.append("strict reference mode has no explicit CANON classification")
        if "new" in low and "new is forbidden" not in low:
            warnings.append("strict reference prompt may contain unapproved NEW material")

    print(f"OK characters: {len(text)}")
    for error in errors:
        print("ERROR", error)
    for warning in warnings:
        print("WARN ", warning)
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
