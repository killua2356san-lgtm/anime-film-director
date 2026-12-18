# Reference reconstruction and micro-timing mode

Use this mode automatically whenever the user supplies an existing video prompt, source video, shot list, storyboard, or other reference. It also activates when the user asks to extract, reproduce, benchmark, or improve a known scene.

## Activation

Activate **STRICT REFERENCE MODE** when the user asks to extract the story from a prompt, use it as a gold standard, compare outputs against it, preserve the original scene, or reproduce the same sequence with another skill or model. The skill performs this activation automatically; the user does not need to type the mode name.

In this mode, director freedom is `0` unless the user explicitly grants creative freedom. The reference is the canon. Model limitations may require a route change or a split render, but they do not authorize rewriting the story, timing, characters, props, named techniques, camera events, sound events, or ending.

## Canon ledger

Before drafting, extract one row for every reference item:

| ID | Source time | Canon item | Type | Required output location | Status |
|---|---:|---|---|---|---|
| C-001 | 0.00–0.03 | first visible action | action | sampled micro-timeline and prompt | pending |

At minimum, inventory the story intent and ending; every named character and exact identity detail; exact character count; location landmarks and geography; named techniques, props, transformations, and reveals; actions, reactions, contacts, non-contacts, and consequences; camera position, lens effect, movement, transition, and cut; lighting and colour changes; audio source, sound event, silence, and spatial cue; persistent damage, clothing, hair, debris, and prop state; and negative constraints.

Each output instruction is classified as `CANON`, `MODEL ADAPTATION`, or `NEW`. In strict mode, `NEW` is forbidden unless the user approves it. A model adaptation may change route syntax, but must preserve the canonical event and its time relationship.

## Shot hierarchy

Do not use one word for four different units:

1. **Sequence:** the complete scene.
2. **Editorial shot:** one continuous camera take between actual cuts.
3. **Micro-beat:** one change of intent, pose, force, camera state, cloth state, background state, or effect state.
4. **Exposure tick:** the planning interval used to inspect motion and drawing detail.

The user's request for a `0.03 s` shot means **frame-granular preparation**, unless the user explicitly asks for visible cuts every 0.03 seconds. Do not turn every exposure tick into a destructive editorial cut by default. Label the planning table `MICRO-TIMELINE / SAMPLED EVENT TICKS` and keep actual cuts in a separate `CUT SHOT LIST`. The sampled table is not required inside the Main Video Prompt sent to a model.

## Sampled 0.03-second timing contract

Micro-timing mode is active by default on every completed intake. When it is active:

- sample event boundaries at `0.00, 0.03, 0.06, 0.09...` when an event, contact, impact, direction change, audio onset, or continuity change occurs;
- record unchanged intervals as explicit `HOLD` ranges rather than writing every possible tick;
- preserve anticipation, initiation, acceleration, contact, impact, follow-through, recoil, and recovery across consecutive sampled rows;
- place every reference event at its original time, map it to the nearest sampled boundary, and record the original time beside it when it differs;
- require monotonic, contiguous rows from 0 to the requested duration. Each non-final boundary aligns to the 0.03-second grid within the validator tolerance; the final boundary equals the requested duration;
- never replace a reference action with a broad 1–3 second summary such as “they fight” or “the camera tracks them.”

At 24 fps, one rendered frame is approximately `0.041667 s`; at 30 fps it is approximately `0.033333 s`. Therefore `0.03 s` is a planning resolution, not a claim that a 24 fps model can expose a new rendered frame at that interval. Keep display-frame timing in the frame-accurate timeline and keep sampled 0.03-second rows in the planning package. Do not put the sampled table into the model prompt unless the selected model route explicitly benefits from it.

## Editorial cut rules

- An editorial shot may be longer than one micro-tick when the camera remains continuous.
- Do not choose 1–3 second shots as a default. Choose boundaries from the reference's actual cuts, camera changes, or meaningful staging changes.
- A 3-second reference interval must be represented by its event ticks and explicit HOLD ranges; it must not become one undifferentiated shot card.
- If the reference has no visible cut, keep one editorial shot and subdivide its internal motion into micro-beats/ticks.
- If the reference has a cut, preserve the cut time even when the model route needs separate renders.

## Fidelity gate and scoring

Before delivery, produce a `REFERENCE FIDELITY AUDIT`:

| Area | Required check |
|---|---|
| Story | beginning, escalation, reversal, climax, ending preserved |
| Characters | count, identity, costume, anatomy, movement signature preserved |
| Choreography | every named action, contact, reaction, and consequence present |
| Timing | original timecodes and order preserved at micro-tick resolution |
| Camera | original framing, movement, transition, and cut logic preserved |
| Visual language | drawing cadence, deformation, lighting, and effects preserved |
| Audio | music, foley, voice, silence, and spatial changes preserved |
| Continuity | props, damage, clothing, landmarks, and effects persist |
| Model fit | adaptations are documented and do not change canon |

Use the user's 100-point rubric when one is supplied. Do not claim `100/100` unless every required canon row passes and there are no unresolved contradictions. If no take was generated, call the result `prompt fidelity`, not generated-video quality.

## Reference protection rules

- Never invent costume pieces, accessories, body colours, landmarks, dimensions, hand assignments, techniques, or model capabilities.
- Never replace a named technique with a generic beam, circle, rune, or “energy attack.”
- Never move a reveal, transformation, prop fall, impact, or ending to make the timeline easier to write.
- Never describe a reference-first prompt as an improvement when it omitted canonical events.
- When a route cannot support a reference feature, report the loss explicitly and preserve the original in the source-aligned master prompt.
