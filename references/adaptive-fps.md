# Adaptive FPS and animation exposure system

## Three separate rates

Every project records:

```text
PROJECT TIMELINE FPS: the reference rate used to calculate frame boundaries.
NATIVE GENERATION FPS: the rate emitted by the video model, if documented or measured.
DELIVERY FPS: the rate of the final edited/exported video.
```

Supported project rates are `24`, `25`, `30`, `48`, `50`, and `60` fps. The default is 24 only when the user has not specified another rate; it is not a permanent skill limit.

Writing a project rate into a prompt does not prove the model generates at that rate. The reviewed Kling 4.5 Preview documentation does not specify a selectable native output FPS. Mark it `UNVERIFIED OR UNCERTAIN` until the active UI, API schema, or measured metadata confirms it.

## Timeline calculation

```text
total_frames = exact_duration_seconds × PROJECT TIMELINE FPS
```

| Project FPS | 45-second total |
|---:|---:|
| 24 | 1080 |
| 25 | 1125 |
| 30 | 1350 |
| 48 | 2160 |
| 50 | 2250 |
| 60 | 2700 |

Use half-open ranges. `F0000–F0012` contains 12 frames and ends where the next range begins. Recalculate every frame boundary, impact, smear, shot duration, segment seam, and total when FPS changes. Never reuse 24fps frame numbers at another rate.

## Animation exposure

Exposure is calculated in milliseconds before conversion:

- On ones: one drawing is exposed for one project frame.
- On twos: one drawing is held for two project frames.
- On threes: one drawing is held for three project frames.
- Motion hold: hold a pose for its time duration, then convert that duration.
- Impact and smear: frame events inside a shot, not automatically editorial shots.
- Slow-motion exposure: preserve intended action time before converting frames.

At 24fps, one/two/three-frame exposures are approximately 41.67/83.33/125ms. Preserve those durations at another rate by converting milliseconds to the nearest positive integer output frames. Use cumulative time boundaries in long sequences so rounding does not drift the ending.

This is timeline and animation direction. It does not claim that a video model draws individual hand-drawn images or honors exposure holds literally.

## Post-production states

Record whether the result uses `NATIVE GENERATED FRAMES`, `FRAME DUPLICATION`, `FRAME INTERPOLATION`, or `FRAME-RATE CONFORMING`. A 24fps generated clip conformed to 60fps is not native 60fps. Higher delivery FPS does not prove smoother or better animation.
