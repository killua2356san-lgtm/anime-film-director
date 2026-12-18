# Production route routing

Every route includes a complete independent Nano Banana 3 Visual Style Prompt after the four-field intake, unless the user explicitly opts out. This general style prompt describes drawing, materials, palette, lighting and identity locks. Page layouts and Start/End compositions belong in additional, separately labelled prompts. All prompts are delivered in full inline fenced blocks; files are optional exports. Writing these prompts does not authorize image generation.

## Text-to-Prompt

Use when the user wants the model to create the scene from text only.

Outputs:

1. scene design and continuity locks;
2. mandatory independent Nano Banana 3 Visual Style Prompt, unless the user explicitly opts out;
3. an optional separate key-image prompt if a start still would help;
4. one independent video prompt for the selected video model;
5. preflight and risks.

Do not invent a reference image that the user did not provide.

## Manga-to-Prompt

Use when the input is one or more manga pages, panels, or a requested manga storyboard route.

For every requested page, create:

- `IMG-PAGE-01`, `IMG-PANEL-01A`, etc.: a Nano Banana 3 prompt describing the page or panel image, layout, character identity, staging, line, tones, and readable action;
- `SHOT-01`, etc.: the video shot that animates the panel's action;
- `BEAT-01`, etc.: the timed action inside the shot.

Maintain a mapping table `image ID → shot ID → beat ID`. One page can produce one video prompt if the selected video workflow follows the page route, but panels remain image composition units and do not become separate video prompts by default. State page count and prompt count explicitly.

### Select a page layout

Choose one layout per page and state the choice before writing the image prompt:

| Layout | Image composition | Use it when | Typical conversion |
|---|---|---|---|
| `A — Three-panel cinematic` | Landscape 16:9; three tall panels with generous gutters | A short cinematic beat needs scale, confrontation, and payoff; the page must remain close to a video frame | `IMG-PAGE-01` contains `PANEL-01A/B/C`; each panel becomes one dominant `SHOT`, with one or more timed `BEAT`s inside it |
| `B — Five-panel sequential` | Portrait page; five ordered panels with varied sizes and clear reading direction | A longer page needs setup, reaction, mechanics, reversal, and aftermath; panel rhythm matters more than a single wide composition | `IMG-PAGE-01` contains `PANEL-01A…E`; panels may map one-to-one to shots or combine into one shot when they show one continuous action |

The page is an image composition unit. A `PANEL` is a designed still inside that page. A `SHOT` is a continuous video take between cuts. A `BEAT` is a change of intent, action, or consequence inside a shot. Never call a panel a shot merely because it is numbered.

For either layout, use the mandatory independent Nano Banana 3 Visual Style Prompt plus one independent Nano Banana 3 image prompt for the complete page, then one separate video prompt for that page. Repeat the character bible and continuity locks across pages. Do not create a separate Kling prompt for every panel unless the user explicitly requests a different production plan.

## Start Frame + End Frame

In addition to the general Visual Style Prompt (unless explicitly waived), create two independent Nano Banana 3 prompts:

- `START-FRAME`: exact opening composition, character identity, location, light, pose, lens impression, and visible motion frozen;
- `END-FRAME`: exact final composition, persistent damage/prop state, character identity, light, and final pose.

Then create one video prompt whose timeline travels between those endpoints. Explain which intermediate states are planned and that endpoint images do not prove the intermediate motion.

## Reference Photos

For the default Kling 4.5 Preview route, do not present Reference Photos as an Omni Reference workflow. Kling 4.5 uses Keyframes mode with text, an optional First Frame, and an optional Last Frame; it has no Omni Reference mode or intermediate keyframes in the reviewed official documentation. When multiple references are supplied, create a composite First Frame or a separate visual reference still that combines the character, creature, and location locks. Record which details are visible in that composite and which remain unverified.

Create a reference manifest before prompting:

| ID | File/image | Function | Allowed use | Continuity lock |
|---|---|---|---|---|
| REF-01 | supplied image | character identity | face, hair, costume silhouette | repeat in every relevant shot |
| REF-02 | supplied image | location or prop | architecture/material only | do not transfer identity |

Each reference receives one primary function. Do not call an image a character reference and a camera reference simultaneously unless the target tool documents that combined role. State which selected model/tool accepts the reference. If the selected route or account does not document the reference type, mark it `UNVERIFIED OR UNCERTAIN` and do not promise support.

Outputs:

1. reference manifest;
2. mandatory independent Nano Banana 3 Visual Style Prompt, unless the user explicitly opts out;
3. optional separate Nano Banana 3 image prompt for a unified keyframe or correction;
4. independent video prompt with named reference roles;
5. identity, style, and continuity review.

## Nano Banana 3 boundary

Nano Banana 3 is used here as the image-prompt route named by the project skill. The prompt describes a still image or page. It does not prove video motion, audio, shot timing, or tool availability in a specific account.
