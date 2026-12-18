# VFX, lighting, materials, and sound

## Effects design

For each effect state source, shape, path, colour/material, onset, duration, decay, and interaction. Keep the actor readable. Energy should follow an understandable path; sparks originate at friction/contact; dust starts at impact and settles; debris leaves the damage point and follows force plus gravity.

## Material response

- stone: crack begins at contact, chips travel outward and fall;
- metal: ringing impact, bend or spark at the hit point;
- wood/paper: split, tear, flutter, and persistent missing pieces;
- water: splash direction, droplets, delayed fall;
- dust/smoke: delayed expansion, transparency, settling;
- cloth/hair: overlap and delayed follow-through;
- chain/rope: slack, tightening, tension, body response, release.

These are `PROFESSIONAL ANIMATION KNOWLEDGE`, not a promise of physical simulation.

## Lighting continuity

Name key, fill, rim, practical sources, and the change caused by the action. Keep the palette stable until a motivated flash or power event. Restore the base light afterward and carry damage/FX through the next shot.

## Audio map

Choose one music rule: diegetic source, named tempo/genre, or no music. Then list ambience, cloth, footfalls, weapon, impact, material, power, dialogue, silence, and decay with event times.

Use a silent hold before the climax when contrast helps. A prompt can request native audio when the model documents it, but it cannot prove the mix or synchronization without listening to a generated take.
