# Example: Start Frame + End Frame

## Settings
```text
Model: Kling 4.5 Preview | input: start frame + end frame | duration: 10 s | aspect: 16:9 | draft: 480p first
```

## Endpoint image prompts
```text
IMAGE ID: START-FRAME / TOOL: Nano Banana 3
PURPOSE: lock the exact opening composition for a short continuous move
ASPECT / COMPOSITION: 16:9; low camera 20 cm above wet stone, 35mm-like perspective, fighter NAMI on the left third facing right, fighter TORU on the right third facing left, a red paper lantern large in the foreground, both bodies frozen during the first step of a charge
CHARACTER AND STYLE LOCKS: exactly two fighters; NAMI has short silver hair, a yellow rain jacket, black trousers, and a red wrist cord; TORU has long dark hair, a green coat, grey trousers, and a brass ear cuff; hand-drawn 2D ink, flat cel shadows, painted rain, animated on twos with contact accents on ones
LOCATION AND PROPS: narrow shrine walkway, six stone steps, wet lantern post, moss wall, bamboo rail
POSE / ACTION FROZEN: NAMI's right foot plants and right hand draws a short wooden staff; TORU lowers his left shoulder and begins a leftward sidestep; rain trails freeze diagonally
LIGHT / MATERIAL / PALETTE: amber lantern against blue rain, wet stone reflections, paper and wood textures
CONTINUITY STATE: opening; no damage; NAMI remains screen-left and TORU screen-right

IMAGE ID: END-FRAME / TOOL: Nano Banana 3 with START-FRAME attached
PURPOSE: lock the final pose after one continuous lateral move
ASPECT / COMPOSITION: same 16:9 walkway, camera now at knee height three metres farther along the axis, NAMI remains on the left third with staff lowered, TORU remains on the right third kneeling beside the moss wall, lantern still visible behind them
CHARACTER AND STYLE LOCKS: same faces, hair, garments, accessories, line, palette, and rain treatment as START-FRAME
LOCATION AND PROPS: same steps, lantern post, moss wall, bamboo rail; one cracked step and fallen lantern paper persist
POSE / ACTION FROZEN: NAMI completes a staff sweep that stops beside TORU's shoulder; TORU's left palm braces on stone and his coat continues moving
LIGHT / MATERIAL / PALETTE: same amber lantern and blue rain, with a thin white impact glint on the staff
CONTINUITY STATE: one cracked step, no blood, both characters readable

```

## Main Video Prompt
```text
SCENE CONTEXT
10-second hand-drawn 2D action scene on a rain-soaked shrine walkway. Exactly two characters: NAMI and TORU. The gimmick is a lantern swinging across the action axis and briefly hiding the camera transition. Tone: tense, precise, wet.

CHARACTERS
NAMI: young woman, lean, short silver hair, yellow rain jacket, black trousers, red wrist cord, right hand holds a short wooden staff.
TORU: young man, wiry, long dark hair, green coat, grey trousers, brass ear cuff, left hand leads his blocks.

LOCATION MAP
A six-step shrine walkway with a lantern post at centre, moss wall on the far side, bamboo rail on the near side, and a cracked step at the end. NAMI begins screen-left facing right; TORU begins screen-right facing left; the camera stays on the near side of the axis until the lantern hides the transition.

FIRST FRAME
Matches START-FRAME: low camera 20 cm above wet stone, NAMI left and TORU right, lantern large in foreground, both already loading their first step.

OPTICS
35mm-like neutral perspective for the opening, 63-degree wide view during the lateral move, brief 47-degree macro on the staff and lantern cord.

CAMERA LIFE
Locked graphic camera with one continuous lateral track; the lantern motivates the only hidden transition; the impact hold is perfectly still.

SHOTS
0–1.5s: low camera tracks right beside the wet stones. NAMI plants her right foot and raises the staff; TORU lowers his left shoulder. Rain splashes from both footfalls.
1.5–3.0s: medium-wide camera at waist height, same near side. NAMI advances rightward; TORU blocks with his left forearm and slides one step toward the moss wall. Contact is readable at 2.4s, followed by recoil.
3.0–4.5s: close camera beside the lantern post. The lantern swings across the lens, hiding the transition; its cord stretches and the paper shade twists.
4.5–6.0s: profile view after the lantern passes. TORU pivots leftward around the post without crossing the axis; NAMI follows and her staff clips the bamboo rail, splitting one slat.
6.0–7.2s: ground-level camera on the cracked step. NAMI sweeps low; TORU hops over the sweep, lands with both feet planted, and cracks the step at 6.9s.
7.2–8.1s: camera holds at knee height. Total silence except rain for this reset; both faces and hand positions are clear, NAMI right and TORU left.
8.1–9.4s: short push toward the staff. NAMI completes one controlled sweep beside TORU's shoulder; TORU braces his left palm on the moss wall and recoils one step. One ivory-black impact drawing at 8.8s, then clean colour returns.
9.4–10.0s: locked wide from the end of the steps. NAMI stands on the left with staff lowered; TORU kneels on the right; the lantern paper lies on the cracked step and rain continues.

PHYSICS
Weight transfers through planted feet. The staff contacts wood and stone beside the body, not through it. The rail slat breaks at the contact point; the step cracks under TORU's landing; the lantern cord stretches and returns. Coats lag behind torso turns and settle after recovery.

LIGHTING
Amber lantern is the key light against blue overcast rain. The lantern dims while crossing the lens and returns after the hidden transition.

AUDIO
Diegetic rain and a single wooden clack rhythm. Staff, rail, and step impacts land at 2.4s, 5.4s, and 6.9s. Total silence except rain at 7.2–8.1s. Final sound is the lantern cord creaking under the rain.

STYLE
Clean hand-drawn 2D ink, two-tone cel shadows, painted wet stone and glassy rain highlights, animated on twos at 12 drawings per second with contact accents on ones, short smears only at the staff sweep.

QUALITY
Stable faces, hands, garments, red wrist cord, brass ear cuff, screen direction, planted feet, broken rail, cracked step, and final spacing.

POSITIVE CONSTRAINTS
Exactly two characters throughout. NAMI stays screen-left until the lantern transition and TORU stays screen-right; the final wide shows their stated displaced positions. All signage is abstract colour blocks and simple pictograms. No text, no subtitles, no logos.

```

## Nano Banana 3 Visual Style Prompt
```text
Hand-drawn 2D rain action style: confident ink contours, two-tone cel shadows, painted wet stone, amber paper lantern light against blue rain, short clean smears only at contact, animated on twos with contact accents on ones. Preserve the red wrist cord, brass ear cuff, shrine walkway axis, and paper lantern material.
```

Endpoint stills constrain the opening and ending; they do not prove the intermediate motion. No generation was performed.
