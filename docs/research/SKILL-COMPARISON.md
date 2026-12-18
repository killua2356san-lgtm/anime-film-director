# Documented comparison — `kling45-anime-prompts` and `anime-film-director`

**Date:** 2026-12-18  
**Method:** Read the actual files in both skill directories, the old companion DOCX, the current new references/examples, and the current official OpenCode and Claude skill documentation. The earlier comparison used saved outputs; the corrected record now includes `COMPARATIVE-RUNTIME-TEST.md`, two fresh separate `opencode run --standalone` sessions, raw JSONL logs, session IDs, and verbatim text-event outputs. The old skill directory was not edited.

## Scope and identity

| Skill | Actual location and role |
|---|---|
| `kling45-anime-prompts` | Focused Kling 4.5/Higgsfield prompt writer with ten reference files, six finished prompt examples, a validator, and a DOCX guide. |
| `anime-film-director` | Broader directing and production skill with mandatory intake, scene/beat/shot design, route separation, evidence labels, model routing, templates, examples, and inline delivery. |

## Capability comparison

| Area | Legacy skill strength | New skill behavior after integration |
|---|---|---|
| Prompt architecture | Full Blocks, Compact Parts, Manga two-step, Numbered-shot prose, Compact Timeline, POV; precise block skeleton and length budgets. | Keeps all six as selectable structures, with Full Blocks as the robust default and route-specific contracts. Delivers prompts inline. |
| Intake and interaction | Short intake; chooses defaults when only an idea is given. | Four-field gate is mandatory: scene, duration, route, creative direction/freedom. Retains known answers and blocks production when required fields are missing. |
| Shot direction | Every timed range has physical camera location, action, and result. | Adds explicit shot card fields, separate beat grid, continuity entering/leaving, causal mechanics, and semantic review. |
| Cinematography | Camera personalities, physical camera placement, FOV shorthand, varied height/distance, impact-frame stillness. | Retains these in `camera-editing.md` and `legacy-techniques.md`, plus axis, cut, lens-effect, and final-state checks. |
| Fight choreography | Place + gimmick + physical rule; environmental third fighter; escalation map; weapon-hand lock; readable impact and recoil. | Retains and generalizes it into scene engine, location map, physics, action chain, environmental response, and optional escalation patterns. |
| Physics and continuity | Weight, unstable ground, prop reaction, persistent damage, cloth/hair lag, contact timing. | Makes cause/result and continuity ledger mandatory design checks while keeping optional scene-specific gimmicks. |
| Art direction and style library | Strong Materials + Motion library with clean action, loose sakuga, cel-on-film, sports, graphic and handmade variants. | Integrated into `legacy-techniques.md`; the skill selects a style by scene need and never turns optional style rules into universal constraints. |
| Manga-to-anime | One page = one image prompt + one Kling prompt; old default is landscape three tall panels. | Keeps one-page/one-video-prompt rule and adds selectable A three-panel cinematic landscape or B five-panel sequential portrait. Explicitly separates Panel, Shot, and Beat and supplies mapping IDs. |
| Start and End Frames | Start frame and edited end frame templates; warns against end frames for large physical actions. | Keeps independent still prompts, matching video endpoint locks, middle-path disclosure, and the morphing risk. |
| Nano Banana 3 workflows | Frame creation/editing and manga page route. | Separate image layer in every applicable route; includes keyframe, page, start/end, style-lock, and correction roles. Image prompts never prove video behavior. |
| Reference image handling | Legacy Kling 4.5 description says no reference images, while Kling 4.0 Omni is separate. | New route uses a role-scoped manifest, names the selected model/tool, and marks account or route support uncertain when not documented. |
| Transformation | Three to five stages, persistent anchor detail, sound per stage, mass and material response. | Integrated as an optional transformation recipe, with continuity and staged beat requirements. |
| Sports | Three-part 45-second structure, object trajectory, fisheye, equipment deformation, silence before point. | Integrated as an optional compact sports structure; the director chooses it only when the scene is a sports scene. |
| Prompt validation | `check_prompt.py` detects formats, timed gaps, IP words, vague language, silence, text rules, cadence, and token-length risk. | New `validate_prompt.py` is portable and focused on full-block structure/timing; legacy validator remains unchanged. Semantic checks are documented separately. Route examples have standalone prompts for automated validation. |
| Draft diagnosis and repair | 480p Draft → 1080p, review order, one-change repair table, frame repair via Nano Banana 3. | Integrated into diagnostics and legacy techniques, with explicit distinction between a planned review and a real take review. |
| Examples and templates | Six concrete prompt examples and a detailed DOCX guide. | Four complete route examples, reusable scene/shot/review/route templates, portable README, platform guide, and a new DOCX prompt pack. |
| Cross-platform compatibility | Primarily OpenCode/Claude-oriented old package; path references are local to that distribution. | Portable relative links, Agent Skills frontmatter, OpenCode global/project guidance, Claude Code personal/project guidance, and Claude.ai ZIP guidance. |

## Decisions

1. Preserve the old directory byte-for-byte at the time of the audit. Its structure, reference names, examples, validator, and DOCX remain available as a regression baseline.
2. Add legacy knowledge selectively rather than copying the old skill over the new one. The new skill keeps its evidence boundary, route contracts, intake gate, and director workflow.
3. Keep creative laws such as a silence beat, asymmetric composition, one camera personality, and a particular film look selectable. Continuity, physical causality, explicit timing, and honest evidence labels remain core quality rules.
4. Treat the legacy statement that Kling 4.5 accepts no reference images as a model-specific route claim, and route multiple references to a documented separate mode such as Kling 4.0 Omni only when the active account supports it.

## Regression checks

- Old skill file inventory and SHA-256 snapshot: `ASSET-AUDIT-ADDITIONAL.json`.
- Old companion DOCX and project copy have identical SHA-256: `32b5513c1d371d314320e652cbaf31f12771786860cf2f964725298a7ac82915`.
- Old `check_prompt.py` and all old references remain in their original directory.
- New route examples and comparisons use only relative links inside the portable skill.

