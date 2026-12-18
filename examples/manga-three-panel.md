# Manga-to-Prompt — three-panel aqueduct

Complete companion example for layout A. One page, three panels, five video shots and one video prompt. The video hold is a separate shot, not an additional panel. These are planning prompts; no page or clip was generated.

## Settings

```text
MODEL: Kling 4.5 Preview
ROUTE: Manga-to-Prompt
DURATION: 10 seconds
VIDEO ASPECT: 16:9
PAGE: A — Three-panel cinematic, landscape 16:9
INTAKE: Aqueduct gate duel; 10 seconds; Manga-to-Prompt; hand-drawn ink, with director freedom over staging.
```

## Independent Nano Banana 3 Visual Style Prompt

```text
Create a single unpanelled visual style study of a moonlit aqueduct duel. Hand-drawn ink, grey screentone, wet stone, silver water highlights, clear silhouettes and restrained cel shadows. RIN has short white hair, rust-red scarf and dark blue coat; YU has braided black hair, pale armour, yellow cord and a right-hand spear. Preserve scarf and cord silhouettes in monochrome and their colors in color adaptations. Show stable anatomy and distinct material textures. This is a general style reference separate from the three-panel page layout. No lettering, logos or watermark.
```

## Three-panel page image prompt

```text
IMAGE ID: IMG-PAGE-01 / TOOL: Nano Banana 3
PAGE LAYOUT: A — Three-panel cinematic layout, landscape 16:9, three tall vertical panels with clean white gutters.
PANEL-01A — SCALE: A moonlit aqueduct, RIN on the left third and YU on the right third, a broken water gate between them.
PANEL-01B — CONFRONTATION: close three-quarter view, RIN's left hand on the gate wheel and YU's spear held low, both faces readable before the release.
PANEL-01C — PAYOFF: the gate bursts open, a sheet of water separates them, RIN remains left and YU remains right on opposite stone ledges.
CHARACTER LOCKS: RIN has short white hair, a rust-red scarf, dark blue coat, and left-hand grip; YU has braided black hair, pale armour, a yellow cord, and a spear in the right hand. Preserve these locks across the page and video.
BLACK-AND-WHITE INK, grey screentone, hand-drawn speed lines only around the water release, no text, no logos, no watermark.
```

## Main Video Prompt

```text
SCENE CONTEXT
10-second hand-drawn 2D manga-to-anime aqueduct duel. Exactly two characters: RIN and YU. The broken water gate is the physical rule: releasing it changes the distance between the fighters.

CHARACTERS
RIN: short white hair, rust-red scarf, dark blue coat, left hand on the wheel.
YU: braided black hair, pale armour, yellow cord, right hand holds a spear.

LOCATION MAP
Moonlit stone aqueduct, gate wheel at centre, two ledges left and right, water channel below. RIN begins screen-left facing right; YU begins screen-right facing left.

FIRST FRAME
Matches PANEL-01A: wide scale view, gate between the two fighters, moonlight on wet stone.

OPTICS
Wide 63-degree geography view, 47-degree close view for the wheel and faces, low 84-degree view for the water release.

CAMERA LIFE
Locked graphic camera; each panel becomes a deliberate cut and each action completes before the next cut.

SHOTS
0–2.0s — SHOT-01 maps PANEL-01A. BEAT-01A establishes the aqueduct and the separated ledges; BEAT-01B both fighters advance one step toward the gate.
2.0–5.0s — SHOT-02 maps PANEL-01B. RIN turns the wheel with the left hand; YU lowers the spear in the right hand; the gate strains and the stone vibrates.
5.0–7.5s — SHOT-03 begins the PANEL-01C release. The gate opens, water bursts through the centre, and both fighters plant their feet against the pressure.
7.5–8.2s — SHOT-04 holds on the water sheet and both readable silhouettes; near-silence with only the rushing water audible.
8.2–10.0s — SHOT-05 completes PANEL-01C. The fighters remain on opposite ledges, the rust-red scarf and yellow cord stay visible, and the final wide holds on the new distance.

PHYSICS
RIN's palm maintains contact with the wheel as the planted rear foot loads, the shoulder initiates the turn and the hand recovers its grip. The wheel resists before release. Water follows the channel, pushes cloth and loose debris downstream, and changes the usable crossing distance without moving either fighter through the gate. The spear stays in YU's right hand; there is no weapon-to-body hit.

LIGHTING
Cool moonlight, silver water highlights, warm rust-red scarf accent, pale gate spray.

AUDIO
Stone strain, wheel clicks, one low water rumble, rushing water at 5.0s, near-silence with only water at 7.5–8.2s, final distant echo.

STYLE
Black-and-white manga ink translated into hand-drawn 2D animation, grey screentone as restrained cel shadow, animated on twos with water highlights on ones. The scarf and cord retain their distinctive silhouettes; their named colours guide colour adaptations only.

QUALITY
Preserve the left-right map, both hands, scarf, cord, gate damage, readable silhouettes, and final separation.

POSITIVE CONSTRAINTS
Exactly two characters. No extra crowd, no text, no subtitles, no logos.
```
