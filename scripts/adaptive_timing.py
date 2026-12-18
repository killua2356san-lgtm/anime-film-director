#!/usr/bin/env python3
"""Frame and exposure calculations for the anime-film-director skill."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP

SUPPORTED_FPS = (24, 25, 30, 48, 50, 60)


def validate_fps(fps: int | float) -> int:
    value = int(fps)
    if float(fps) != value or value not in SUPPORTED_FPS:
        raise ValueError(f"unsupported FPS {fps!r}; choose one of {SUPPORTED_FPS}")
    return value


def total_frames(seconds: int | float | Decimal, fps: int | float) -> int:
    fps_value = validate_fps(fps)
    value = Decimal(str(seconds)) * fps_value
    if value != value.to_integral_value():
        raise ValueError(f"duration {seconds!r}s does not resolve to an integer frame count at {fps_value} fps")
    return int(value)


def frame_time_ms(fps: int | float) -> Decimal:
    return Decimal(1000) / validate_fps(fps)


def frames_for_milliseconds(milliseconds: int | float | Decimal, fps: int | float) -> int:
    value = Decimal(str(milliseconds)) * validate_fps(fps) / Decimal(1000)
    return max(1, int(value.quantize(Decimal("1"), rounding=ROUND_HALF_UP)))


def exposure_ms(frames: int, fps: int | float) -> Decimal:
    if frames <= 0:
        raise ValueError("frames must be positive")
    return Decimal(frames) * frame_time_ms(fps)


def convert_time_to_frame(seconds: int | float | Decimal, fps: int | float) -> int:
    value = Decimal(str(seconds)) * validate_fps(fps)
    return int(value.quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def ultra_max_frames(fps: int | float) -> int:
    # Floor keeps the actual shot duration at or below the 0.50s cap when
    # 0.50s does not map to an integer frame count, such as 25 or 30 fps.
    value = Decimal("0.5") * validate_fps(fps)
    return max(1, int(value))


def ultra_min_frames(fps: int | float) -> int:
    value = Decimal("0.125") * validate_fps(fps)
    rounded = int(value.quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    return max(1, rounded)
