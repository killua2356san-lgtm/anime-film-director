# Example: Manga-to-Prompt — Five-panel sequential page

## Settings
```text
Image tool: Nano Banana 3 | video model: Kling 4.5 Preview | page count: 1 | video duration: 10 s | page layout: B — five-panel sequential
```

## Independent manga page image prompt
```text
IMAGE ID: IMG-PAGE-01 / TOOL: Nano Banana 3
PAGE LAYOUT: B — Five-panel sequential manga page, portrait 4:5, black-and-white ink with grey screentone and clean white gutters.
PANEL-01A: wide establishing panel, a flooded station platform, KAI on the left and MIKA on the right, a loose overhead cable between them.
PANEL-01B: close panel, KAI grips a broken umbrella handle and notices the cable's reflected light.
PANEL-01C: action panel, MIKA slides under the cable as it snaps toward the platform.
PANEL-01D: narrow vertical panel, KAI hooks the cable around a metal post and redirects the spark into a puddle.
PANEL-01E: wide aftermath panel, both fighters separated by the puddle, umbrellas and steam settling.
CHARACTER LOCKS: KAI has cropped pale hair, dark sleeveless coat, red scarf; MIKA has braided dark hair, cream coat, blue hairpin. Preserve these features in every panel and future page.
READING ORDER: left-to-right within the page, then top-to-bottom. No dialogue text, no logos, no watermark.

```

## Panel → Shot → Beat mapping
```text
IMG-PAGE-01/PANEL-01A → SHOT-01 → BEAT-01A, BEAT-01B
IMG-PAGE-01/PANEL-01B → SHOT-02 → BEAT-02A, BEAT-02B
IMG-PAGE-01/PANEL-01C → SHOT-03 → BEAT-03A, BEAT-03B
IMG-PAGE-01/PANEL-01D → SHOT-04 → BEAT-04A, BEAT-04B
IMG-PAGE-01/PANEL-01E → SHOT-06 → final recovery beat
The hold SHOT-05 is a video pacing shot, not an additional manga panel.
```

## Main Video Prompt
```text
SCENE CONTEXT
10-second hand-drawn 2D manga-to-anime page adaptation. Exactly two characters: KAI and MIKA. The five-panel page is a sequential storyboard for a flooded station platform; the cable redirects the action.

CHARACTERS
KAI: lean fighter, cropped pale hair, dark sleeveless coat, red scarf, right hand controls the broken umbrella handle.
MIKA: athletic fighter, braided dark hair, cream coat, blue hairpin, left hand leads her slide.

LOCATION MAP
Flooded station platform, metal post at centre, overhead cable above the axis, puddle in the foreground, bench at far left. KAI starts screen-left facing right; MIKA starts screen-right facing left.

FIRST FRAME
Matches PANEL-01A: wide platform geography with KAI left, MIKA right, cable overhead, puddle foreground.

OPTICS
Wide 63-degree view for PANEL-01A and PANEL-01E, 47-degree macro for PANEL-01B, low 84-degree action view for PANEL-01C and PANEL-01D.

CAMERA LIFE
Locked graphic camera that turns each manga panel into a deliberate cut. Camera never treats a panel boundary as a physical teleport; each action completes before the next cut.

SHOTS
0–1.5s — SHOT-01 maps IMG-PAGE-01/PANEL-01A. BEAT-01A establishes flood, post, cable, KAI left, MIKA right; BEAT-01B both shift weight toward the centre.
1.5–3.0s — SHOT-02 maps PANEL-01B. BEAT-02A macro on KAI's right hand and broken handle; BEAT-02B reflected cable light reveals the trap.
3.0–5.2s — SHOT-03 maps PANEL-01C. BEAT-03A MIKA slides low from right to left under the cable; BEAT-03B the cable snaps toward the platform and sprays a short arc of sparks.
5.2–7.4s — SHOT-04 maps PANEL-01D. BEAT-04A KAI hooks the cable around the centre post; BEAT-04B the grounded post redirects the spark into the foreground puddle.
7.4–8.2s — SHOT-05 is a readable hold after the contact, with total silence except water hiss. KAI and MIKA remain separated.
8.2–10.0s — SHOT-06 maps PANEL-01E. Steam thins, both recover on opposite sides, umbrellas settle, and the final wide preserves the page geography.

PHYSICS
The cable has tension, the post resists, sparks follow the metal path, and the puddle ripples after the electrical contact. KAI's scarf follows his hook one beat late; MIKA's coat skims the water during the slide.

LIGHTING
Overcast platform light, white cable sparks, and soft reflections in the flood.

AUDIO
Distant station hum, water steps, cable snap, brief electrical crackle, then total silence except water hiss at 7.4–8.2s.

STYLE
Black-and-white manga page becomes hand-drawn 2D animation: ink contours, grey screentone translated into restrained cel shadows, panel-like compositions with clean cuts, on twos with sparks on ones.

QUALITY
Keep KAI's red scarf and MIKA's blue hairpin persistent, preserve the left-right map, and make every panel's action readable before cutting.

POSITIVE CONSTRAINTS
Exactly two characters. No extra crowd, no text, no subtitles, no logos.

```

## Nano Banana 3 Visual Style Prompt
```text
Create a single unpanelled visual style study for the flooded-platform duel: confident black ink contours, grey screentone, restrained cel shadows, wet metal reflections and readable silhouettes. Exactly two fighters: KAI has cropped pale hair, dark sleeveless coat and a red scarf; MIKA has braided dark hair, cream coat and a blue hairpin. In monochrome, preserve the scarf and hairpin by shape and tone; in color adaptations retain their red and blue colors. Keep KAI's broken umbrella handle in his right hand and the cable attached to the centre post. This general drawing and material reference is separate from the five-panel page prompt and its layout. No lettering, logos or watermark.
```
