# Pre-generation quality review — Greenhouse Glass

## Scope and result

This is a director's design and prompt preflight, not a generated-take review. The text-only Kling 4.5 Preview prompt was not submitted. No video was generated and no credits were consumed.

## Reference files used

- `references/fight-choreography.md` — action chain, force transfer, weapon/terrain response, geography, escalation.
- `references/camera-editing.md` — physical camera placement, shot choices, cuts, axis lock, shot/beat distinction.
- `references/prompt-engineering.md` — full-block prompt order, shot sentence contents, uninterrupted timing coverage.
- `references/anime-animation.md` — key poses, anticipation, spacing, smear, impact-frame restraint, cadence boundary.
- `references/vfx-light-audio.md` — source/path/material response, lighting continuity, event-timed audio and silence.
- `references/models-and-tools.md` — documented Kling 4.5 Preview text-to-video and duration claims; current account availability remains unverified.
- `references/diagnostics.md` — pre-generation review order and defect-to-targeted-repair method.

## Requirement review

1. **Scene design:** two distinct fighters, exact start positions, 12×7m map, east-west axis, fixed landmarks, hinged vent and crosswind rule.
2. **Choreography:** the lash, ferrule block, counter-thrust, miss/frame contact, sash evasion, loop/brace, tension hold, and release each state weight, path, contact, force, recoil, and recovery.
3. **Shot list:** nine shots with exact in/out points, framing, camera position, lens impression, path, and stop. Beat grid is separately timed inside shots.
4. **Timing:** shot boundaries join exactly from 0.00 to 10.00 seconds. Sub-second events identify anticipation, contacts, swing, hold, and release.
5. **Animation:** key poses named; one ribbon-only smear and one brief impact graphic placed at motivated events; normal rendering restored; spacing has prep, burst, and holds.
6. **Physics:** the strip, baton, ferrule, frame, hinge, pane, rubber stops, wet tile, and drain groove each have a bounded material response.
7. **VFX/lighting/audio:** effects have source and vector; lighting changes only at contact; audio is timed to contact/material events and includes a deliberate silence.
8. **Prompt:** Kling 4.5 Preview, text-only, 10 seconds, full block structure; no reference image or unsupported API fields.

## Automated prompt check

Command executed from the skill directory:

```bash
python3 scripts/validate_prompt.py tests/fixtures/greenhouse-glass-fight/PROMPT.txt --seconds 10
```

The actual output is recorded in `VALIDATION.txt`. The script checks labelled structure, parsed time ranges, duration, and a few required prompt cues. It does not assess physics, shot quality, or likely model adherence.

## Self-critique: three likely Kling risks and focused fixes

1. **Ribbon topology may melt or multiply** during the ferrule roll and sash loop. If observed, preserve the full scene and simplify only SH06 to one visible pass around the iron handle, with a brief insert and one continuous ribbon path.
2. **Kling may treat the vent as free-floating or break the pane.** If observed, strengthen only the PHYSICS/SH04 instruction: keep the north hinge and both rubber stops visible in the same wide shot; describe the pane flexing in its gasket and the stop arresting rotation.
3. **The release and sash swing may lose event order.** If observed, revise only SH08 to make a close view show the loop sliding free at 8.30s before the wind moves the sash, then cut to the wide for IVO's step and NERI's recovery.

All three are `UNVERIFIED OR UNCERTAIN` until an authorized generated take is reviewed. These are repair plans, not claims about an output.
