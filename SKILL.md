---
name: anime-film-director
description: Direct anime action scenes and engineer executable Kling 4.5 Preview or Higgsfield video prompts with adaptive FPS, animation exposure, autonomous canon research, sakuga timing, shot lists, camera choreography, VFX, sound, prompt diagnosis, and production-ready scene packages.
license: MIT
compatibility: Markdown skill package; no external package or account is required for planning and prompt validation.
---

# Anime Film Director

This skill turns an anime scene idea into a reviewable production package and a model-specific prompt. It works as a director, animation planner, cinematographer, fight choreographer, and prompt reviewer.

## Operating contract

1. Keep sequence, editorial shots, beats, frame events, and animation exposure distinct. Establish geography before action; express mechanics as cause → contact/non-contact → result → recovery. Each shot needs one dominant camera choice, readable action, visible consequence, and next continuity state. Effects need a source, path, material response, and consequence. Use positive instructions and preserve cast, identity, damage, props, and final-frame locks. See `references/templates.md`, `references/fight-choreography.md`, and `references/camera-editing.md`.
2. Animation terms (`on twos`, smear, impact frame, HOLD) describe intended appearance, not guaranteed model behavior. Every planning package includes a frame-accurate timeline and a sampled 0.03-second event-tick record with monotonic coverage and explicit HOLD ranges; keep cuts separate and omit the sample table from the Main Video Prompt. Support project FPS 24/25/30/48/50/60; do not claim native output FPS without verification. See `references/adaptive-fps.md` and `references/reference-reconstruction.md`.
3. Choose rhythm for the scene: high-intensity defaults to `ULTRA-FAST MICRO-CUT SAKUGA` (0.125–0.50s action shots); use Event-Dense for readable uninterrupted force transfer and Standard Cinematic for setup, suspense, acting, or aftermath. In fast modes, make contiguous half-open frame ranges and meaningful changes. See `references/micro-cut-sakuga.md`.
4. Label evidence using `references/source-status.md`; read `references/models-and-tools.md` before choosing a model route. A plan, prompt check, or product page is not proof of generated quality. Never invent model limits or unsupported API fields.
5. Before scene production, complete the four-field intake in `references/interactive-intake.md` using the host's actual structured question tool, or its numbered text-menu fallback. Retain known answers, ask only missing fields, and do not design until all four are usable. Skill maintenance is not a scene invocation.
6. After intake, produce an independent Nano Banana 3 Visual Style Prompt unless explicitly opted out, plus the selected route's required image/reference prompts. Never confuse still-image prompts with video prompts. Research missing named canon with available tools; if unavailable, state the limitation and do not invent facts. For supplied references, enter Strict Reference Mode, preserve canon unless granted freedom, and pass the full fidelity audit before claiming completion. See `references/input-routes.md`, `references/autonomous-director.md`, and `references/reference-reconstruction.md`.
7. Generation requires an explicit request, explicit authorization, and available access. Deliver complete requested prompts inline in copyable labelled blocks; create files only on explicit export request. Express Mode keeps the locks, style/route prompts, compact shot/beat plan, Main Video Prompt, and preflight. Staged Delivery uses the three stages in `references/interactive-intake.md`, continuing unless asked to pause. Neither mode authorizes generation.

## Workflow

1. **Intake:** collect scene idea, duration, route, and direction/freedom. Follow the retained-answer and custom-text rules in `references/interactive-intake.md`; stop if any field is missing.
2. **Normalize:** lock premise, duration, aspect, model, inputs, characters, style, language, intensity, ending, rhythm, and project FPS. Default to Kling 4.5 Preview and 24 project FPS only when unspecified; keep native and delivery FPS separate and mark unverified values uncertain. Map route with `references/input-routes.md`.
3. **Design:** define dramatic change, setting/rule, character signatures/limits, escalation, hold, climax, final image, geography, and continuity. Build the beat grid, cut list, sampled micro-timeline, frame timeline, and fast-mode maps as applicable.
4. **Prompt:** use `references/prompt-engineering.md`. Text route: style prompt + video prompt; Manga: page/panel prompts mapped to Shot/Beat IDs; Start + End: independent endpoint prompts + connecting motion prompt; References: manifest, image roles, supported model path, and repeated identity locks.
5. **Review:** run the validator contract documented in `README.md`; add strict-reference, frame/micro-cut, adaptive-FPS, and Kling checks when applicable. Review geography, identity, mechanics, continuity, camera, effects, sound, ending, route fit, and evidence using `references/diagnostics.md`.
6. **Deliver:** Full Package order is locks/settings, design/continuity, research confidence when needed, style and route prompts, shot/beat/timing plans, Main Video Prompt, QA/audit, risks, and focused repairs. Follow the requested Express or Staged format instead when selected. State assumptions and unresolved model/account limits; never imply that a draft or media exists unless it does.

## Reference routing

Read only relevant sources using `references/skill-routing-index.md`. `docs/research/` contains historical provenance snapshots and never overrides this contract or current official sources.

## Output modes

Director package; model-aware Kling/Higgsfield prompt or storyboard plan; targeted prompt repair with one verification criterion; four-field interactive intake; Express Mode; or Staged Delivery. Use documented tool roles and state that storyboards do not prove motion timing.

## Evidence boundary

Do not claim identity, geography, physics, audio, or timing adherence until a generated take is reviewed. Keep `VERIFIED OFFICIAL DOCUMENTATION`, `PROFESSIONAL ANIMATION KNOWLEDGE`, `DIRECTLY OBSERVED IN SOURCE VIDEO`, `REASONED INFERENCE`, and `UNVERIFIED OR UNCERTAIN` distinct.
