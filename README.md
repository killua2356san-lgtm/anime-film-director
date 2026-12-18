# Anime Film Director for OpenCode, Claude Code, and Claude.ai

OpenCode skill for directing anime action scenes and producing model-aware video prompts. It includes autonomous canon research, strict reference handling, physics-first choreography, Ultra-Fast Micro-Cut Sakuga, adaptive FPS timing, camera direction, VFX, sound design, validation, and Kling 4.5 Preview routing.

## Install for OpenCode, Claude Code, and Claude.ai

The skill is a portable directory package for OpenCode, Claude Code, and Claude.ai. Follow the platform-specific instructions in [`references/platform-installation.md`](references/platform-installation.md). The Claude upload ZIP is documented in [`CLAUDE-SKILL-INSTALL.md`](CLAUDE-SKILL-INSTALL.md).

### OpenCode

```bash
mkdir -p ~/.config/opencode/skills/anime-film-director
cp -a ./. ~/.config/opencode/skills/anime-film-director/
```

Then invoke the skill with `anime-film-director`.

### Claude Code

Copy the project to `~/.claude/skills/anime-film-director/` or `.claude/skills/anime-film-director/`, then invoke `/anime-film-director`.

### Claude.ai

Build the root-folder ZIP described in [`CLAUDE-SKILL-INSTALL.md`](CLAUDE-SKILL-INSTALL.md), then upload it through Claude's custom skill flow. Account and workspace availability are platform-dependent.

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

The repository uses two explicit validation contracts:

- `--main-prompt` checks only the `Main Video Prompt` sent to a model. Planning tables and sampled micro-timing remain outside that prompt.
- `--package` checks a complete planning package containing the director timeline, frame timeline, sampled micro-timeline, continuity maps, generation prompt, post-production instructions, and validation report.

Validate a complete 10-second package with every planning check:

```bash
python3 scripts/validate_prompt.py tests/fixtures/validator/valid-10s-package.txt --package --seconds 10 --fps 24 --frame-accurate --micro-cut --micro-timing --require-kling45 --adaptive-fps
```

Validate a model prompt with the lighter contract:

```bash
python3 scripts/validate_prompt.py examples/text-to-prompt-video.txt --main-prompt --seconds 10
python3 scripts/check_semantic.py examples/text-to-prompt-video.txt --seconds 10
python3 -m unittest discover -s tests -v
```

Validation checks structure and timing. It cannot prove generated identity, motion, physics, camera, or audio quality.

## Contents

- `SKILL.md` — skill rules and workflow.
- `references/` — directing, animation, camera, model, FPS, reference, evidence, and export guidance.
- `docs/research/` — unedited historical research snapshots and provenance records; current workflow rules live in `SKILL.md`.
- `scripts/` — validators and adaptive timing calculations.
- `templates/` — reusable production forms.
- `examples/` — route examples.
- `tests/` — regression tests; reusable fight and intake samples live in `tests/fixtures/`.

## Evidence boundary

Official documentation, professional animation knowledge, direct observation, reasoned inference, and uncertainty are labelled separately. Kling account access, native FPS, API details, and generated quality remain uncertain until verified.
