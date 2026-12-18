# Reusable templates

## Interactive intake menus

Use the host's `question` tool and the presets in `interactive-intake.md`. OpenCode supplies the free-text option automatically; do not add a duplicate. The following is a text-only fallback for hosts without interactive questions, not a substitute for the available tool. Translate it into the user's language and omit fields already answered for the active scene.

```text
INTAKE — choose a preset or write a custom answer for each missing field

1. Idea: Fight idea / Sport idea / Horror idea / Transformation / Story moment / Choose for me / Custom: ...
   Category presets let the director invent the premise; Custom preserves your exact idea.
2. Duration: 10 seconds / 15 seconds / 30 seconds / 45 seconds / Choose for me / Custom: ...
3. Route: Text-to-Prompt / Manga-to-Prompt / Start + End Frames / Reference Photos / Choose for me / Custom: ...
4. Direction: Follow reference / Sakuga action / Dark cinematic / Retro cel / Full freedom / Custom: ...
   Existing reference and user locks remain binding under every preset.

Reply with the missing choices or your own text. Selecting a route prepares prompts; it does not generate media.
```

## Delivery mode selector

```text
DELIVERY MODE: FULL PACKAGE / EXPRESS MODE / STAGED DELIVERY
```

`EXPRESS MODE` is a compact single response. `STAGED DELIVERY` uses the three headings `STAGE 1 — LOCKS AND SCENE ENGINE`, `STAGE 2 — VISUAL AND VIDEO PROMPTS`, and `STAGE 3 — QA AND EXPORT OPTIONS`. Neither mode adds a fifth intake question or authorizes generation.

## Intake locks

```text
INTAKE LOCKS
- Scene idea:
- Duration:
- Production route:
- Creative direction:
- Director freedom:
- Retained context:
- New decisions:
```

## Scene brief

```text
TITLE / DURATION / ASPECT / MODEL / INPUT:
DRAMATIC CHANGE:
SCENE ENGINE: place / gimmick / physical rule:
CHARACTERS: count / identity / movement signature / limitation:
LOCATION MAP: dimensions / landmarks / start positions / action axis:
STYLE LOCK: line / colour / shade / background / FX / motion cadence:
ESCALATION: test / complication / reversal / hold / climax / result:
CONTINUITY: sides / hands / damage / props / light / sound:
OPEN QUESTIONS:
```

## Shot card

```text
SHOT ID / IN–OUT / DURATION:
PURPOSE:
CAMERA POSITION / HEIGHT / ANGLE / LENS IMPRESSION:
CAMERA PATH: start → movement → stop:
BLOCKING: screen-left / screen-right / coordinates / landmark:
ACTION: anticipation → initiation → contact → result → recovery:
IMPACT / SMEAR / HOLD: exact time and return state:
FX / MATERIAL RESPONSE:
AUDIO / SILENCE:
CONTINUITY ENTERING → LEAVING:
RISK / QA CHECK:
```

## Prompt review record

## Frame-accurate action delivery

```text
RHYTHM MODE: ultra-fast / event-dense / standard / mixed
TARGET VIDEO MODEL: Kling 4.5 Preview
PROJECT TIMELINE FPS: 24 / 25 / 30 / 48 / 50 / 60
NATIVE GENERATION FPS: documented value / unverified
DELIVERY FPS: final edited rate / unverified
TOTAL FRAMES: exact duration × PROJECT TIMELINE FPS
RANGE CONVENTION: half-open; F0000–F0008 contains 8 displayed frames
EXPOSURE BASE: milliseconds; convert On Ones / On Twos / On Threes cumulatively
MASTER ACTION BEAT GRID:
FRAME-ACCURATE TIMELINE / MICRO-SHOT LIST:
MS001 F0000–F0008 | 8 frames | camera=position,height,distance,perspective,path,speed,start/stop,purpose; action=causal movement; secondary=visible overlap; result=contact/non-contact and material response; fx=source/light; sound=cue; state=inherited → next; transition=next view and reason
PHYSICAL STATE CONTINUITY:
SECONDARY ANIMATION MAP:
IMPACT AND SMEAR SCHEDULE: frame range / source contact or acceleration / clean return frame
CAMERA-PHYSICS MAP:
PRODUCTION SEGMENTS: global frames / local frames / entering state / leaving state / seam
MAIN VIDEO PROMPT: repeat locks and write a separate complete prompt per production segment
```

Shots above 12 frames need an uninterrupted-physics or acting reason in Event-Dense mode; they are errors in strict Ultra-Fast mode. State changes and frame events belong inside shots; never inflate the cut count with one-frame accents.

```text
PROMPT VERSION:
FORMAT CHECK:
TIMELINE COVERAGE:
CHARACTER / GEOGRAPHY:
BODY MECHANICS:
CAMERA:
FX / LIGHT / AUDIO:
MODEL FIT:
WARNINGS:
ONE TARGETED REPAIR:
VERIFICATION CRITERION:
```

## Independent image prompt

```text
IMAGE ID / TOOL: Nano Banana 3
PURPOSE:
PAGE OR PANEL ID, IF MANGA:
MAPPED SHOT ID / BEAT ID:
ASPECT / COMPOSITION:
CHARACTER AND STYLE LOCKS:
LOCATION AND PROPS:
POSE / ACTION FROZEN:
LIGHT / MATERIAL / PALETTE:
CONTINUITY STATE:
```

## Reference manifest

```text
REFERENCE MANIFEST
| ID | Source image | Primary function | Model/tool role | Continuity lock |
| REF-01 | | | | |
```
