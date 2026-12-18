# Interactive intake and delivery modes: four selection menus

For scene requests, collect four fields through structured menus when the host provides them. Skill editing, installation, or questions about the skill do not start scene intake. Micro-timing, reference protection, and canon research remain automatic after intake. `Express Mode` and `Staged Delivery` are output choices that can be requested in the scene brief; they are never a fifth routine intake field.

## Tool contract

- When the host exposes a structured question tool, call it with that host's actual schema. In OpenCode, the available `question` tool uses a `questions` array; each item has `header`, `question`, `multiple: false`, and `options` with short `label` and explanatory `description` values. Keep headers within 30 characters and labels within 1–5 words.
- Ask missing fields together in one call, in the order below. Do not ask a fifth routine question for a custom answer, character description, or micro-timing preference.
- OpenCode automatically adds **Type your own answer**. Do not duplicate that option or add a preset called “Type your idea” that merely postpones collecting the actual idea. The built-in custom field is where the user types their idea or another answer immediately.
- Translate labels, questions, and descriptions into the user's language. Stable route names may stay in English. The host may keep its built-in custom label in its own language.
- On other hosts, use an equivalent available structured question tool, following its actual schema. If none is available, display the same four numbered menus as text and explicitly allow “Custom: …” for each. Do not promise a native form on unsupported hosts.
- Do not ask for file uploads through the text question tool. Reference images and documents can be attached in normal chat.

## 1. Scene idea — header: Idea / الفكرة

Question: “Choose a scene category for me to develop, or type your exact idea in the custom-answer field.”

| Label | Description and meaning |
|---|---|
| Fight idea / فكرة قتال | Let the director invent an anime fight, characters, setting, and stakes, respecting existing locks. |
| Sport idea / فكرة رياضية | Let the director choose a sport and invent a dramatic competition scene. |
| Horror idea / فكرة رعب | Let the director invent a suspense or supernatural horror scene. |
| Transformation / تحوّل | Let the director invent a staged character transformation. |
| Story moment / مشهد قصصي | Let the director invent an emotional or dramatic scene. |
| Choose for me / اختر لي | Delegate the scene category and premise to the director. |

A category selection explicitly delegates the premise, so it is a complete answer. A custom answer such as “Killua vs Gon on a bridge” preserves those characters and setting. Resolve their canon automatically; do not ask the user to describe them again. A pasted prompt becomes a reference with automatic fidelity protection.

## 2. Duration — header: Duration / المدة

Question: “Choose the total video duration, or type a custom duration.”

Presets: **10 seconds**, **15 seconds**, **30 seconds**, **45 seconds**, **Choose for me**. Localize the labels and explain the numeric value in each description. “Choose for me” delegates the total duration based on the scene and supported route; state the chosen value afterward. These are requested sequence durations, not promises that every model supports them in a single render. Accept other valid positive durations through the custom field; clarify only invalid or ambiguous input in this same field.

## 3. Production route — header: Route / المسار

Question: “How should the prompt be prepared? Select a route or describe another workflow.”

| Label | Description and meaning |
|---|---|
| Text-to-Prompt | Write a video prompt from the scene idea. No image input required. |
| Manga-to-Prompt | Write manga-page image prompts and the corresponding video prompts. |
| Start + End Frames | Write independent start/end image prompts and the connecting motion prompt. |
| Reference Photos | Use supplied reference images for identity, costume, or location. |
| Choose for me / اختر لي | Select a suitable route based on the brief, available inputs, and supported model controls. |

Route selection authorizes prompt preparation only. It does not authorize image/video generation. Selecting Reference Photos without attachments does not establish that images exist: record references as pending, use available written locks, and identify any identity checks that remain unverified. Do not invent inspected images or usable upload handles. For custom routes, normalize only when the meaning is clear.

## 4. Creative direction and freedom — header: Direction / الإخراج

Question: “Choose an artistic direction and freedom level, or write your own style and constraints.”

| Label | Description and meaning |
|---|---|
| Follow reference / التزم بالمرجع | Preserve the supplied source's story, designs, timing, and style; no changes to canon. |
| Sakuga action / أكشن ساكوغا | Expressive hand-drawn action, strong poses, smears, dynamic camera; director designs unspecified details. |
| Dark cinematic / سينمائي مظلم | Atmospheric lighting, restrained tension, weighty movement; director designs unspecified details. |
| Retro cel / أنمي كلاسيكي | Ink contours, flat cel fills, limited palette, drawn backgrounds; director designs unspecified details. |
| Full freedom / حرية إخراجية | Director chooses style, camera, choreography, and sound while respecting explicit user locks. |

This field combines style and freedom without adding a fifth question. Full freedom never erases explicit constraints or silently changes source canon. If a reference already locks the style, retain that answer instead of requesting an incompatible preset. “Follow reference” without any source leaves this field unresolved: explain that it needs a source, and let the user supply one in chat or select another option; do not pretend the gate is complete.

## Context and response handling

1. Scan the active scene brief for answers before opening menus. Briefly state retained answers and ask only missing or explicitly changed fields. Never reopen four menus if all four answers are already supplied.
2. When the user explicitly starts a new scene, clear the previous scene's answers. Do not carry the old supermarket story into a new project automatically.
3. Use single selection per field. Custom text overrides a preset for that field; latest explicit user instructions override older context. Preserve user prose instead of forcing it into a category.
4. If the user cancels or skips, do not treat that as “choose for me.” Keep only the unresolved fields pending.
5. After valid answers, proceed directly to production. Do not request a second confirmation or make the user type activation phrases.
6. If interactive controls are unavailable, use the text-menu template in `references/templates.md`. The fallback has identical semantics.

## Normalization after answers

```text
INTAKE LOCKS
- Scene idea: selected preset and resolved premise, or exact custom idea
- Duration: selected/custom value, or director choice explicitly delegated
- Production route: normalized route and actual available inputs
- Creative direction: chosen preset or custom style
- Director freedom: preserved source locks and delegated choices
- Retained context: active-scene answers reused
- Assumptions: research/version or execution choices, visibly labeled
```

Carry these locks into design, image prompts, video prompt, and review. Deliver the independent Nano Banana 3 Visual Style Prompt unless explicitly opted out, keeping it separate from route-specific stills. Micro-timing and canon research run automatically. No media is generated merely because a prompt or menu option requires it.

## Delivery mode contract

The user can request a mode in the scene brief or after intake:

### Express Mode

Deliver one compact inline response containing:

1. `INTAKE LOCKS`, assumptions, selected model, and route;
2. the scene engine and continuity locks that affect the prompt;
3. the independent Nano Banana 3 Visual Style Prompt;
4. route-specific image or reference instructions;
5. a compact editorial shot list and beat grid covering the requested duration;
6. the Main Video Prompt;
7. structural/semantic preflight and unresolved model or account uncertainty.

Keep exact user constraints and route compatibility checks. Do not silently omit a required start/end pair, manga panel mapping, reference manifest, or model limitation. Do not create media.

### Staged Delivery

Use three labelled stages:

- `STAGE 1 — LOCKS AND SCENE ENGINE`: intake normalization, assumptions, research status, geography, characters, style, continuity, rhythm, and FPS contract;
- `STAGE 2 — VISUAL AND VIDEO PROMPTS`: independent Visual Style Prompt, route-specific still/reference prompts, shot list, beat grid, sampled timing, and Main Video Prompt;
- `STAGE 3 — QA AND EXPORT OPTIONS`: validator results, semantic preflight, fidelity audit, uncertainty, one-change repairs, and optional file/export instructions.

Show stages inline in order. Continue automatically unless the user asks to pause between stages. A stage boundary does not authorize generation, and a prompt does not prove a generated take.
