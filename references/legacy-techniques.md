# Integrated techniques from the legacy Kling skill

This reference preserves useful techniques found in `kling45-anime-prompts` while adapting them to the director workflow. It is a menu of choices. Apply a technique when the scene benefits from it and explain the choice briefly.

## Materials plus motion style library

Describe the drawing style through what it is made of and how it moves: line material, fills, shadows, background treatment, effects material, cadence, and deformation. Examples:

- **Clean action drawing:** confident ink, two-tone cel shadows, painted depth, bold smears, afterimages, hand-drawn debris, strong silhouettes; mostly on twos with impacts on ones.
- **Loose sakuga:** uneven pencil-ink line, flat fills, one hard shadow tone, deliberately off-model motion, rubbery perspective, hair moving as one mass; on twos with contact accents on ones.
- **Cel on film:** painted cel layers, soft line, warm halation, grain and restrained gate movement; grounded poses with short smear bridges.
- **Graphic ink:** dry brush contours, paper grain, limited palette, hard cutout shadows, effects as ink bursts and cutting lines; holds and sudden pose changes.

Never use a studio, artist, show, or franchise name as the style definition. A named frame cadence describes an intended visible result, not guaranteed model-level drawing control.

## Camera language

Choose one camera personality per clip, then vary shot position and framing:

- **Living operator:** handheld shake, impact jolts, whip pans that overshoot and recover, crash zooms, late focus pulls, dust and water on the lens; hold perfectly still only at the selected impact frame.
- **Weightless flying eye:** low skims, dives under bodies, overhead rises, orbits, and a controlled slow motion at contact before snapping back to speed.
- **Locked graphic camera:** stable compositions, deliberate cuts, readable poses, and graphic symmetry used as punctuation.
- **Unstable rider:** camera inherits the vehicle, roof, bridge, or rotating ground tilt; use it when the environment is a third fighter.

Every shot still needs a physical camera position, height, angle, lens impression, path, and stop. Words such as “drone” or “cinematic” do not replace those decisions.

## Prompt structures

Select one structure rather than forcing full blocks on every scene:

1. **Full Blocks:** long story fights, transformations, and set pieces with many locks.
2. **Numbered editorial-shot prose:** continuous camera takes with explicit boundaries; the duration follows the cut and action, not a fixed 1–3 second rule.
3. **Sampled micro-timeline:** automatic planning-package event boundaries and `HOLD` ranges on the 0.03-second grid inside editorial shots; the user does not need to request them separately.
3. **Compact timeline:** acting, comedy, or a tight 10–25 second scene.
4. **Compact three-part sports:** serve/start, rally, point for a 30–45 second sports scene.
5. **POV:** the camera is the viewer and the viewer has a body, lens damage, and a final resting state.
6. **Manga route:** one image prompt per page and one video prompt per page, with explicit panel-to-shot-to-beat mapping.

The new skill's labelled full-block contract remains the safest default for long scenes. Shorter structures are valid when their timing, geography, and continuity are equally explicit.

## Fight escalation and environmental choreography

Build the fight from a small place, one gimmick, and one physical rule. Start with action already moving. Use 2–4 readable moves per exchange, then expose each move through the requested micro-timeline rather than hiding it inside a broad 1–3 second shot. Add a hold or silence before the climax when the scene benefits from contrast. Escalate by reach, speed, distance, danger, or environmental consequence. Make the location answer every major contact: a rail dents, glass fractures from a named impact, dust follows a foot path, or a cable changes tension.

For unstable ground, specify stance, weight transfer, tilt schedule, obstacles at head height, and the advantage that changes hands. Name the hand holding each weapon and preserve it. Describe anticipation, initiation, acceleration, extension, contact, impact, follow-through, recoil, and recovery. Bloodless disarms, broken props, scrapes, and torn fabric are safer than graphic injury.

## Sound and silence

Choose the score source once: diegetic instrument, named tempo, or no music. Tie foley and musical hits to time ranges. A silence beat is optional, but when selected it appears in both `SHOTS` and `AUDIO` and has a purpose such as resetting geography or making the final contact readable. Do not claim that native audio is present in a take until a take has actually been generated and reviewed.

## Transformations and sports

For a transformation, stage three to five visible changes, preserve one anchor detail through every stage, give each stage a sound, and show mass through cloth, steam, particles, ground response, or named seams. For sports, treat the object trajectory as the spine: establish field geometry, use equipment deformation and player footwork, reserve the strongest slow motion for the decisive contact, and give the last point a readable aftermath. These patterns are optional route tools.

## Draft diagnosis and repair

Draft review is a future plan until a real take exists. If a take exists, review the first second, side lock, named contacts, silence, climax, final frame, sound at cuts, hands, faces, and extra characters. Change one primary prompt cause at a time. Typical repairs are: move the first contact into the opening frame for a slow start; repeat the axis lock for side swaps; add planted foot/contact/recoil for floating hits; isolate a hand contact for melted hands; limit smears and restore a clean pose; add source/path/onset/decay for random effects; state persistent prop damage; or remove an end frame when a large action morphs.
