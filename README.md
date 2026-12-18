# Anime Film Director

OpenCode skill for directing anime action scenes and producing model-aware video prompts. It includes autonomous canon research, strict reference handling, physics-first choreography, Ultra-Fast Micro-Cut Sakuga, adaptive FPS timing, camera direction, VFX, sound design, validation, and Kling 4.5 Preview routing.

## Install for OpenCode

```bash
mkdir -p ~/.config/opencode/skills/anime-film-director
cp -a ./. ~/.config/opencode/skills/anime-film-director/
```

Then invoke the skill with `anime-film-director`.

## Default video target

The default target is **Kling 4.5 Preview** using its documented Keyframes workflow:

- 3–45 second video generation
- Text-to-Video or Image-to-Video
- optional First Frame
- optional Last Frame
- multi-shot storytelling
- native audio request
- no Omni Reference mode
- no intermediate keyframes

Multiple visual references should be combined into a composite First Frame or another suitable opening visual reference. The skill does not claim native output FPS unless the active model interface or measured metadata verifies it.

## Adaptive FPS

Project timeline FPS supports 24, 25, 30, 48, 50, and 60. Project timeline FPS, native generation FPS, and delivery FPS are tracked separately.

For a 45-second project:

| FPS | Frames |
|---:|---:|
| 24 | 1080 |
| 25 | 1125 |
| 30 | 1350 |
| 48 | 2160 |
| 50 | 2250 |
| 60 | 2700 |

Ultra-Fast shot limits are time-based at 0.125–0.50 seconds and are converted to integer frames for the selected project FPS.

## Validation

```bash
python3 scripts/validate_prompt.py path/to/prompt.txt --seconds 45 --fps 24 --frame-accurate --micro-cut --micro-timing --require-kling45 --adaptive-fps
python3 scripts/check_semantic.py path/to/prompt.txt
python3 -m unittest discover -s tests -v
```

Validation checks structure and timing. It cannot prove generated identity, motion, physics, camera, or audio quality.

## Contents

- `SKILL.md` — skill rules and workflow.
- `references/` — directing, animation, camera, model, FPS, reference, evidence, and export guidance.
- `scripts/` — validators and adaptive timing calculations.
- `templates/` — reusable production forms.
- `examples/` — route examples.
- `tests/` — regression and adaptive FPS tests.

## Evidence boundary

Official documentation, professional animation knowledge, direct observation, reasoned inference, and uncertainty are labelled separately. Kling account access, native FPS, API details, and generated quality remain uncertain until verified.
