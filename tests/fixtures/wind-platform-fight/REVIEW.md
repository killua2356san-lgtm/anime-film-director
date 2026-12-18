# Preflight review — Crosswind at the Slate Platform

## Scope

This is a pre-generation review of the scene package and prompt. It is not a generated-take review. No video request was sent and no credits were consumed.

## Automated verification

Command:

```bash
python3 scripts/validate_prompt.py tests/fixtures/wind-platform-fight/PROMPT.txt --seconds 10
```

Result: `OK format: full blocks`, timeline `0s -> 10s`, `0 error(s), 0 warning(s)`. The package structure check found all 18 expected skill/test files. The validator confirms structure and timing only; it does not prove model output.

## Skill capabilities demonstrated

1. **Idea to scene:** the premise becomes a contest over reach, anchoring, and crosswind leverage, with a changed initiative and final state.
2. **Spatial and physical coherence:** the platform has dimensions, positions, an action axis, a fixed drain ring, a reachable edge, and a wind direction. The chain's slack → tension → release sequence gives the main mechanic a cause and result.
3. **Shot boundaries:** nine actual shots cover 0.0–10.0 seconds; the beat grid is kept separately and contains sub-shot events.
4. **Camera:** every shot names a physical position, framing, movement, and stop. The overhead explicitly preserves the map.
5. **Impact and smear:** the hook travel has one short smear; metal contact has one ivory/black impact frame at 2.72s; the release has a short burst at 8.35s; normal rendering returns afterward.
6. **Effects and environment:** wind starts at the roof gap, moves slate south, deforms the parasol canopy, pulls the chain, and leaves the sign at the edge. Metal contact and wet slate responses are tied to events.
7. **Model prompt:** the prompt uses documented Kling 4.5 Preview assumptions: ten seconds, timed multi-shot text prompt, native audio request, and a Draft-first plan. No unsupported API field is used.
8. **Problem diagnosis:** risks are named for chain duplication, generic wind, release order, and overhead axis confusion, with targeted checks.

## Semantic checks

| Check | Result | Evidence |
|---|---|---|
| Exact character count | PASS | `Exactly two fighters`; only NARA and JIN are named |
| Geography | PASS | west/east start positions, south-side camera, fixed ring, overhead map |
| Body mechanics | PASS | load, throw, catch, tension transfer, thrust, pivot, loop, release, roll, recovery |
| Shot/beat separation | PASS | nine shot ranges and a separate beat grid |
| Continuity | PASS | right-hand chain lock, hook release at 8.35s, torn parasol rib, sign at edge |
| Camera readability | PASS | physical camera position and dominant movement in every shot |
| FX source | PASS | roof gap, ring contact, canopy wind, chain release |
| Audio | PASS | event times and total silence 7.5–7.95s |
| Model fit | PASS WITH LIMIT | official capability statements are documented; account availability and output quality are untested |
| Generated result | UNVERIFIED | no generation occurred by instruction |

## Known risks before a real draft

- Hand/chain/shaft topology during SH06 may fail; shorten or isolate that action if the take produces duplicate links or hands.
- The wind rule may be rendered as decorative lines instead of directional force; the first draft must be checked for canopy deformation, sign travel, and chain pull.
- The exact release order is essential: hook free at 8.35s, then roll. A take that pulls NARA over the edge fails the causal test.
- `on twos`, smear, and impact-frame language are visual intent, not guaranteed internal drawing control.
