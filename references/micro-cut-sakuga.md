# Ultra-fast micro-cut sakuga system

## Purpose

Use this system for high-intensity anime action when the brief asks for rapid cuts, dense sakuga, frame-accurate choreography, or event-dense physics. It changes the editorial unit without changing the story.

## Rhythm modes

Select one mode after intake. Do not add a routine intake question; infer it from the brief unless the user specifies a mode.

| Mode | Use | Shot rule |
|---|---|---|
| `ULTRA-FAST MICRO-CUT SAKUGA` | High-intensity fights, chase bursts, transformations, impact chains | Action shots are 0.125–0.50 s maximum; convert the limit to the selected project FPS. |
| `EVENT-DENSE PHYSICS-DRIVEN SAKUGA` | Dense action where a continuous camera move or force transfer needs more room | Prefer 0.125–0.50 s shots; permit a longer continuous shot only when its uninterrupted physics is clearer and record the reason. |
| `STANDARD CINEMATIC` | Dialogue, suspense, setup, aftermath, geography, or restrained acting | Use the duration justified by the action. The old 1–3 s default is never automatic. |

For a mixed scene, assign the mode by sequence block. A quiet entrance or final reflection may use `STANDARD CINEMATIC`; the battle uses `ULTRA-FAST MICRO-CUT SAKUGA` or `EVENT-DENSE PHYSICS-DRIVEN SAKUGA`.

## Frame contract

At the selected project FPS:

`frame_duration_ms = 1000 / project_fps`.

At 24 fps, 1/3/6/9/12 frames are approximately 41.67/125/250/375/500ms. At another supported rate, convert the same intended milliseconds to the nearest positive integer frame count.

Use half-open frame ranges: `F0000–F0010` means frames 0000 through 0009, a duration of 10 frames. The first range starts at F0000; every next range starts at the previous range's end; the final range ends at `duration_seconds × fps`.

The 0.03-second grid remains descriptive metadata. It is never treated as a visible frame by assumption. Map each event to the nearest displayable frame and record both the planned event time and the actual frame time when they differ.

## Shot, beat, and frame hierarchy

- **SHOT:** a continuous camera take between cuts. It has one dominant camera decision and a clear visual purpose.
- **ACTION BEAT:** a change of intent, force, contact, consequence, or recovery. Several beats may exist inside a shot when they remain readable.
- **MICRO-ACTION:** secondary movement inside the shot: eyes, fingers, hair, cloth, weapon vibration, debris, light, or background response.
- **FRAME EVENT:** an identifiable drawing state such as anticipation, contact, smear, impact frame, flash, or recovery pose.

Do not cut for every micro-action. Cut when a new viewpoint reveals useful information, a force event changes the staging, or a match-on-action improves readability.

## Micro-shot card

Every Ultra-Fast or Event-Dense shot records:

```text
MS ID / START FRAME–END FRAME / DURATION:
PURPOSE:
CAMERA POSITION / HEIGHT / ANGLE / LENS IMPRESSION:
CAMERA PATH AND STOP:
BLOCKING / ACTION AXIS / LANDMARK:
PRIMARY ACTION: anticipation → initiation → path → contact or non-contact → result → recovery:
SECONDARY ANIMATION: eyes / fingers / head / torso / feet / hair / cloth / weapon / debris / background:
FRAME EVENTS: key pose / smear / impact / hold / clean return:
PHYSICS: centre of mass / planted foot / force path / material response:
VFX / LIGHT:
AUDIO:
CONTINUITY ENTERING → LEAVING:
TRANSITION:
```

## Event density and physics

Every 0.50-second action interval must contain a meaningful change: movement, attack, dodge, counter, reaction, camera change, environmental response, or consequence. This does not mean every shot must contain a new attack.

For every major action, track:

`starting state → centre of mass → planted support → force direction → acceleration → path → contact → momentum transfer → deformation/material response → recoil → recovery → next state`.

Secondary animation is selected by visibility and physical relevance. Do not paste every possible detail into every shot. Hair follows the head, cloth follows the torso, fingers articulate before contact, eyes can lead the head, debris begins at the impact point, and lighting follows the effect source.

## Sakuga accents

Use strong key poses, fast acceleration, short smears, deliberate off-model distortion, clean contact drawings, one- or two-frame impact accents, overlapping action, and rapid recovery. Restore a readable identity pose immediately after every smear or impact. An impact frame is a frame event, not an editorial shot.

## Camera and edit rules

Use extreme close inserts, ground-level attacks, geography flashes, whip-pan cuts, crash-zoom cuts, POV fragments, reverse angles, low tracking, static impact inserts, and brief overhead resets when each reveals a specific physical fact. One camera move dominates each shot. Do not combine orbit, zoom, shake, and tracking without a causal reason.

Use match-on-action when the force direction is already understood. Use impact cuts when the cut clarifies contact. Use a short locked composition when the viewer must read the result. Keep the action axis and re-establish geography after major displacement.

## Model adaptation

Keep the complete frame-accurate plan even when a video model cannot reliably execute dozens of cuts in one generation. Divide the plan into production segments at motivated boundaries, repeat identity and continuity locks, and state the expected loss of exact cut control. Never claim model adherence until a take is reviewed.
