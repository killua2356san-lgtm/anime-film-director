---
name: anime-film-director
description: Direct anime action scenes and engineer executable Kling 4.5 Preview or Higgsfield video prompts with adaptive FPS, animation exposure, autonomous canon research, sakuga timing, shot lists, camera choreography, VFX, sound, prompt diagnosis, and production-ready scene packages.
license: Internal project use
compatibility: Markdown skill package; no external package or account is required for planning and prompt validation.
---

# Anime Film Director

This skill turns an anime scene idea into a reviewable production package and a model-specific prompt. It works as a director, animation planner, cinematographer, fight choreographer, and prompt reviewer.

## Operating rules

1. Separate **sequence**, **editorial shots**, **micro-beats**, and **exposure ticks**. A beat changes intent, action, or consequence; an editorial shot is one continuous camera take between cuts; a micro-tick records the smallest planned motion state.
2. Build geography before spectacle. Define a small location, an action axis, screen-left/right, landmarks, distances, and reachable surfaces.
3. Describe body mechanics as cause and result: anticipation → initiation → acceleration → extension → contact → impact → follow-through → recoil → recovery.
4. Treat traditional animation terms as visual direction. `On twos`, smear, impact frame, and hold describe the intended appearance; they do not prove that a video model will expose or execute individual drawings literally. The 0.03-second micro-timeline is a sampled planning record of event ticks and explicit HOLD ranges, not a row for every possible tick and not a required part of the model prompt.
5. Give every editorial shot one dominant camera decision, one readable action, and one visible result. Always provide the separate micro-timeline required by the autonomous director contract.
6. Select a rhythm mode and project FPS after intake. High-intensity action defaults to `ULTRA-FAST MICRO-CUT SAKUGA`: action shots are 0.125–0.50 seconds, converted to the selected project FPS. Use `EVENT-DENSE PHYSICS-DRIVEN SAKUGA` when uninterrupted force transfer needs more room. Use `STANDARD CINEMATIC` for setup, suspense, acting, geography, and aftermath. Never use a 1–3 second shot merely because it is easier to write.
7. In Ultra-Fast and Event-Dense modes, separate shots, action beats, micro-actions, and frame events. Build the frame plan first, keep half-open frame ranges contiguous, and make every action shot carry a meaningful physical or visual change.
8. Tie each effect to a source, path, duration, material response, and consequence. A colour alone is not an effect design.
9. Use positive visual instructions. Keep exact character counts, persistent damage, continuity locks, and a final-frame condition.
10. Mark claims with the source labels in `references/source-status.md`. Never present a plan, prompt check, or product page as proof of generated quality.
11. Do not invent current model limits. Read the relevant model/tool reference before choosing a workflow.
12. Every scene invocation begins with the four-field interactive intake in `references/interactive-intake.md`. Use the host's structured question/choice tool when available (OpenCode's tool is one example); otherwise use the documented text fallback. Display selectable presets and a free-text answer for each field, in order. Batch missing fields in one call when supported. Keep known answers; do not make the user repeat them. Skill maintenance is not a scene invocation.
13. Do not start scene design, prompt writing, image prompting, or production routing while a required intake field is missing. Stop after the intake card and wait for the user's answers.
14. After the intake gate, always produce an independent Nano Banana 3 Visual Style Prompt unless the user explicitly opts out in any clear wording or language. Use a complete still-image prompt describing general drawing, materials, palette, lighting, and identity locks; keep it separate from page layouts and Start/End compositions. Also produce any route-specific page, start/end, or reference-image prompts required by the selected route. Never treat an image prompt as a video prompt.
15. If the user asks for generation, first deliver the package and preflight. Generation requires explicit authorization and available account/tool access.
16. **Inline delivery is mandatory after intake.** Put every requested result and every complete prompt directly in the conversation as copyable fenced code blocks. Do not make the user open `PROMPT.txt`, `SCENE.md`, or a download link to obtain a prompt. Files are optional exports only when the user explicitly asks for a project, package, archive, or document.
17. Use the delivery order below consistently: intake and settings; rhythm mode and frame contract; directing vision and continuity; the independent Nano Banana 3 Visual Style Prompt; route-specific prompts; micro-shot list; beat grid; physical state continuity; frame-accurate timeline; secondary animation map; camera-physics map; impact and smear schedule; Main Video Prompt; then quality review, reference fidelity audit, generation risks, and focused fixes.
18. Optional creative rules are tools, not universal laws. Select the structure, camera personality, escalation pattern, silence beat, transformation staging, sports pattern, and film look that serve the scene; retain the core continuity, causality, timing, and evidence rules.
19. Apply the autonomous director contract in `references/autonomous-director.md` after every intake. It automatically enables micro-timing, reference protection, model-aware adaptation, and research of named subjects.
20. When a reference prompt or source sequence is supplied for extraction, reproduction, or comparison, activate `STRICT REFERENCE MODE` automatically. Preserve the reference as canon and set director freedom to zero unless the user grants it.
21. Always build a frame-accurate timeline at the selected project FPS and, in the planning package, a sampled 0.03-second event-tick record with monotonic rows and explicit HOLD ranges. Keep actual editorial cuts separate. The sampled record must end at the requested duration and align event boundaries to the 0.03-second grid within tolerance. It is not required inside the Main Video Prompt sent to the model. Supported project rates are 24, 25, 30, 48, 50, and 60 fps. Never call 0.03 seconds a rendered frame unless the actual output rate has been verified.
22. When a named existing character, place, tradition, object, or work is missing from the supplied material, research it with available web tools before designing. Do not ask the user to supply basic canon details unless research cannot resolve a material ambiguity.
23. Never report a reference-derived prompt as complete or 100/100 until the reference fidelity audit passes for story, characters, choreography, timing, camera, visual language, audio, continuity, and model fit.
24. Support `EXPRESS MODE` and `STAGED DELIVERY` as delivery choices, not intake fields. Express Mode compresses the planning package while retaining locks, the independent style prompt, the route-specific prompt, a compact shot/beat plan, and preflight. Staged Delivery presents the same work in ordered stages and pauses only when the user asks it to pause. Neither mode authorizes image or video generation.

## Reference routing

Read only the references needed for the request, then combine them. Use the maintained routing index in `references/skill-routing-index.md`; historical research snapshots live in `docs/research/` and do not override the active contract below.

## Workflow

### 1. Intake gate — mandatory first turn

Present these four fields as interactive selection menus using `references/interactive-intake.md`, rather than only printing questions in chat:

1. **Scene idea:** What scene or fight should be directed?
2. **Duration:** How long should the video be?
3. **Production route:** Text-to-Prompt, Manga-to-Prompt, Start Frame + End Frame, or Reference Photos?
4. **Creative direction and freedom:** What visual/story direction is required, and how much decision-making freedom is granted to the director?

Read `references/interactive-intake.md` before collecting answers. Use its presets, custom-answer handling, and normalization rules. Prefill known answers as `retained from context`; ask only for missing fields or fields the user wants to change. The gate is complete when all four fields have a usable answer, including a preset that explicitly delegates a decision. A new scene must not inherit a previous scene's answers without a clear continuation request.

When fields are missing, open the host's structured menus and wait for answers before drafting. If no such tool exists, use the numbered text-menu fallback with a custom-answer option. Never claim clickable controls exist when only text was displayed.

### 2. Intake normalization

Extract or choose: premise, duration, aspect ratio, model, input mode, characters, style, spoken language, intensity, ending, rhythm mode, and project timeline FPS. Default the model to Kling 4.5 Preview unless another model is explicitly named. Default project FPS to 24 only when unspecified; accept 25, 30, 48, 50, or 60. Record native generation FPS and delivery FPS separately and mark native FPS uncertain unless verified. Apply `references/autonomous-director.md` automatically. Research named characters and other known subjects when their description is absent. Infer `ULTRA-FAST MICRO-CUT SAKUGA` for high-intensity action unless the user selects another mode. State assumptions briefly instead of asking a new character-description question.

Map the selected production route using `references/input-routes.md`. Preserve all user answers as locks for later outputs.

Choose delivery depth from an explicit user request or the default full package:

- `EXPRESS MODE`: keep the intake locks, assumptions, scene engine, independent Visual Style Prompt, route-specific prompt(s), compact shot/beat coverage, Main Video Prompt, and preflight. Omit expanded research and continuity tables unless they contain a route requirement.
- `STAGED DELIVERY`: deliver `STAGE 1 — LOCKS AND SCENE ENGINE`, `STAGE 2 — VISUAL AND VIDEO PROMPTS`, and `STAGE 3 — QA AND EXPORT OPTIONS` in that order. Continue through the stages unless the user requests a pause; a stage boundary is not a generation approval.
- Full package: use the complete delivery order below.

### 3. Scene engine

Write one sentence each for:

- dramatic change and initiative at the beginning/end;
- location and usable environmental object;
- one physical gimmick or rule;
- each fighter's movement signature and limitation;
- the escalation, silence or hold, climax, and final image.

### 4. Design package

Create a canon or character dossier, location map, style lock, continuity ledger, beat grid, editorial cut list, and sampled 0.03-second event-tick record in the planning package on every completed intake. Keep the sampled record separate from the Main Video Prompt. For Ultra-Fast or Event-Dense action also create a frame-accurate timeline, micro-shot list, secondary animation map, physical state continuity, camera-physics map, and impact/smear schedule. Keep all units separate.

### 5. Route-specific visual development

- **Text-to-Prompt:** produce the mandatory independent Nano Banana 3 Visual Style Prompt, then a video prompt. Add a separate key-image prompt only when useful.
- **Manga-to-Prompt:** produce one Nano Banana 3 image prompt for each requested manga page/panel layout, then map every image panel to the video Shots and Beats. Keep `image prompt`, `shot`, and `beat` as separate IDs.
- **Start Frame + End Frame:** produce two independent Nano Banana 3 prompts, one for each still, then a video prompt describing the motion path between them. The stills constrain endpoints; they do not prove the middle motion.
- **Reference Photos:** assign each supplied image a function such as character identity, costume/material, location, prop, lighting, or motion. State which model/tool accepts it and repeat the identity locks in the video prompt.

### 6. Shot engineering

For every editorial shot specify exact in/out time, purpose, framing, physical camera position, lens effect, camera path, screen direction, body action, contact or non-contact, impact/smear/hold timing, environmental result, sound, and the next continuity state. In Ultra-Fast or Event-Dense mode, specify start/end frames, frame duration, secondary animation, force transfer, material response, and transition. In sampled micro-timing mode, record event ticks and HOLD ranges instead of expanding every 0.03-second interval into a separate row.

### 7. Model prompt

Choose a structure from `prompt-engineering.md`. For a short fight use numbered shots or full labelled blocks. Make the prompt match the selected model's documented input and duration limits. Do not add unsupported API fields.

### 8. Preflight review

Run `python3 scripts/validate_prompt.py <prompt> --seconds N --fps PROJECT_FPS --micro-timing` and add `--strict-reference` when a source reference exists. For Ultra-Fast or Event-Dense mode also run `--frame-accurate --micro-cut`; add `--require-kling45` for the default Kling route. Then perform the semantic review in `references/diagnostics.md`: geography, character identity, causal contact, readable poses, frame coverage, micro-shot duration, physical state continuity, camera clarity, effects source, sound timing, ending, model fit, model-route compatibility, and the reference fidelity audit when strict mode is active.

### 9. Delivery

Return the selected mode in this order. Express Mode uses its compact list; Staged Delivery uses the three stage headings; Full Package uses every item:

1. completed intake and retained context;
2. assumptions, selected model/input, and route;
3. scene engine and continuity locks;
4. canon/research dossier and source confidence when named subjects or references require them;
5. Nano Banana 3 Visual Style Prompt, unless the user explicitly opted out;
6. route-specific image prompts, if required;
7. cut shot list, beat grid, sampled micro-timeline, and frame-accurate timeline when the selected rhythm requires it;
8. independent video prompt in a copyable block;
9. preflight result, reference fidelity audit, research sources, and remaining risks;
10. draft review plan and one-change repairs, without claiming a draft exists.

Every item in the delivery order is shown inline in its own labelled fenced block. A saved file may accompany the response only after an explicit export request.

## Supported output modes

- **Director package:** scene design, beats, shots, camera, action, effects, sound, and QA.
- **Kling prompt:** text-to-video, start-frame, or start + end frame plan, subject to the selected version's limits.
- **Higgsfield plan:** choose Popcorn, DoP, Cinema Studio, Editing Room, Canvas, or image tools by actual documented role.
- **Prompt repair:** identify one primary failure, propose one targeted line or block change, and define the verification check.
- **Storyboard route:** key images and their functions, with a clear statement that images do not prove motion timing.
- **Interactive intake:** four selection menus with presets and free-text answers; retained answers carried forward, production blocked until the intake is complete.
- **Express Mode:** compact inline package with the same intake locks, route prompt, style prompt, shot/beat coverage, and preflight.
- **Staged Delivery:** three ordered delivery stages; stage boundaries never imply that media was generated or that approval was granted.

## Evidence boundary

The skill can produce a rigorous plan and prompt. It cannot claim that a model preserved identity, geography, physics, audio, or timing until a generated take is actually reviewed. Keep `VERIFIED OFFICIAL DOCUMENTATION`, `PROFESSIONAL ANIMATION KNOWLEDGE`, `DIRECTLY OBSERVED IN SOURCE VIDEO`, `REASONED INFERENCE`, and `UNVERIFIED OR UNCERTAIN` distinct.
