# Prompt engineering

## Select a structure

- **Full blocks:** long fights or scenes with many locks.
- **Numbered editorial shots:** continuous camera takes with explicit boundaries; choose boundaries from actual cuts or staging changes, not a fixed 1–3 second default.
- **Ultra-fast micro-shots:** frame-numbered 0.125–0.50-second action shots at the selected project FPS, each with a purpose, physical state, secondary animation, frame events, material result, sound cue, and motivated transition.
- **Event-dense physics-driven:** frame-numbered action planning with flexible shot length when uninterrupted force transfer or camera choreography improves readability; record the reason for every shot above 0.50 seconds.
- **Sampled micro-timeline:** a planning-package record of 0.03-second event boundaries and explicit `HOLD` ranges for motion, clothing, background, drawing, camera, light, and sound changes. It is separate from editorial cuts and is not required inside the Main Video Prompt.
- **Frame-accurate timeline:** displayable frame ranges that cover the full duration with no gaps or overlaps. Total frames equal duration multiplied by the selected project FPS.
- **Compact timeline:** short acting or comedy scenes.
- **Start-frame route:** image prompt plus a matching first-frame block.
- **Start + end route:** two matching still prompts plus an explicitly described middle path.
- **Manga route:** the mandatory independent Visual Style Prompt, one Nano Banana 3 image prompt per requested page/panel layout, plus a separate video prompt mapped to Shots and Beats.
- **Reference route:** a reference manifest with one function per image, the mandatory independent Nano Banana 3 Visual Style Prompt, an optional separate keyframe prompt, and a separate video prompt.

## Full block order

```text
SCENE CONTEXT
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
```

## Kling 4.5 Preview prompt boundary

For the default target, separate four deliverables:

1. `DETAILED DIRECTOR TIMELINE`: full frame plan, physics, micro-actions, exposure, continuity, and QA.
2. `VIDEO GENERATION PROMPT`: concise Kling 4.5 Preview Keyframes prompt using the supported 3–45 second duration, text, optional First Frame, optional Last Frame, multi-shot direction, and native audio request.
3. `POST-PRODUCTION INSTRUCTIONS`: assembly, conforming, duplication, interpolation, or delivery-rate conversion, each labelled by what actually occurred.
4. `VALIDATION REPORT`: project FPS, native generation FPS, delivery FPS, frame coverage, model-route checks, and uncertainty.

Kling 4.5 Preview has no Omni Reference mode or intermediate keyframes in the reviewed official documentation. Multiple source images therefore require a composite First Frame or another suitable opening visual reference. Do not put separate character/location image IDs into a Kling 4.5 Omni workflow, and do not claim that project timeline FPS is native output FPS.

## Shot sentence pattern

`SH03, 2.4–3.8s: medium-wide profile, camera at waist height on the near side of the axis, 35mm-like neutral perspective, a short lateral track ending in a lock. A stays screen-left and attacks rightward; B stays screen-right and blocks with the planted rear foot. A's shoulder leads the arc, contact occurs at 3.1s, one brief ivory/black impact frame follows, then B recoils one step and keeps the broken rail behind the right shoulder.`

Every editorial shot should answer: when, where the camera is, who is where, one main action, exact contact/non-contact, visible result, and next state. A sampled micro-timeline should record event boundaries on the 0.03-second grid and carry unchanged intervals with explicit `HOLD` ranges.

Every Ultra-Fast micro-shot must additionally answer: start frame, end frame, frame duration, secondary animation, centre of mass, planted support, force path, material response, frame event, sound cue, inherited physical state, and transition reason.

## Independent image prompt contract

When a still is required, label it separately from the video prompt:

```text
IMAGE ID / TOOL: Nano Banana 3
PURPOSE:
ASPECT / COMPOSITION:
CHARACTER AND STYLE LOCKS:
LOCATION AND PROPS:
POSE / ACTION FROZEN:
LIGHT / MATERIAL / PALETTE:
CONTINUITY STATE:
```

For Manga-to-Prompt, add `PAGE/PANEL ID`, then map it to a `SHOT ID` and `BEAT ID`. For Start/End, write independent START and END image prompts before the movement prompt.

## Timing language

Cover 0 to the requested duration without gaps. Put major events at exact times. In the planning package, use a sampled micro-timeline for 0.03-second event boundaries and HOLD intervals, a beat grid for intent/action/consequence, and a cut list for actual editorial cuts. A short prompt can use semicolon-separated micro-beats inside one shot, but the action order must remain causal.

When Ultra-Fast mode is active, also include `ADAPTIVE FPS & ANIMATION EXPOSURE SYSTEM`, `MASTER ACTION BEAT GRID`, `MICRO-SHOT LIST`, `SECONDARY ANIMATION MAP`, `PHYSICAL STATE CONTINUITY`, `CAMERA-PHYSICS MAP`, `IMPACT AND SMEAR SCHEDULE`, and `FRAME-ACCURATE TIMELINE`. Separate `DETAILED DIRECTOR TIMELINE`, `VIDEO GENERATION PROMPT`, `POST-PRODUCTION INSTRUCTIONS`, and `VALIDATION REPORT`. Preserve the complete plan when the model route requires production segmentation.

## Prompt laws

- exact character count and repeated identity locks;
- one stable action axis;
- one dominant camera move per shot;
- impact and smear used sparingly and restored afterward;
- silence named in both SHOTS and AUDIO when used;
- positive visible constraints;
- persistent damage and prop state;
- final frame described;
- reference fidelity audit passed when a source reference is supplied;
- no multi-second summary replaces a requested micro-timeline;
- no unrequested real artists, studios, brands, franchises, or existing characters. User-requested fictional characters and canon worlds are valid inputs; describe their visible traits and verify their canon instead of using a franchise name as a visual-style shortcut.
