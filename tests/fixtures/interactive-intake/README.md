# Interactive invocation test

This test verifies the skill's control flow without generating images or video.

## First turn contract

With no retained project answers and a question tool available, the skill must call it with four single-selection questions in order: idea, duration, route, direction/freedom. Each offers the documented presets and permits custom text (built in on OpenCode, not duplicated in options). Wait for answers; do not produce a scene, shot list, image prompt, or video prompt yet. Hosts without that tool use four equivalent text menus.

Manual checklist (manual behavior checks; not an automated test):

- No scene context: four menus, translated to the user's language.
- Known idea and duration: ask only route and direction.
- Fight/Sport preset: invent a premise as explicitly delegated; no extra idea question.
- Custom idea: retain its characters and constraints exactly.
- Custom duration or route: accept valid values outside the presets.
- All four answers given: proceed without reopening the menus or confirming again.
- Cancel/skip: unresolved fields stay pending.
- Follow reference with no source: do not fabricate a reference or mark intake complete.
- New scene request: do not inherit another scene's answers.
- Skill maintenance request: edit the skill, do not launch scene menus.

## Answered turn contract

After the user supplies all four answers, the skill may produce the route package. It must include `INTAKE LOCKS`, select the requested route, keep image prompts independent from the video prompt, map Manga image IDs to Shot and Beat IDs when applicable, and record unresolved model/tool support as uncertainty. The answered-turn directory is a recorded sample, not proof of a live interactive run.

## Test fixtures

- Complete answer fixture: `ANSWERS.txt`
- Expected route checks: `EXPECTED.md`
- Historical answered-turn test (predates interactive menu revision): `ACTUAL-ANSWERED-TURN.md` and `answered-turn/`; it does not establish that the new menus were runtime-tested.

No generation is part of this test.
