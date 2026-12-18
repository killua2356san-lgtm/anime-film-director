# Kling and Higgsfield tool routing

The official URLs below were **not opened in this session**. Verification status: **UNVERIFIED - RECHECK BEFORE USE**. `VERIFIED OFFICIAL DOCUMENTATION` is retained only as a historical source label from an earlier review; do not rely on those claims until the listed pages are reopened. Treat account availability, output quality, pricing, native FPS, and undocumented API details as `UNVERIFIED OR UNCERTAIN` until checked in the active account.

## Kling

### Default target: Kling 4.5 Preview

Unless the user explicitly names another model, use `Kling 4.5 Preview` as the target video model. Its documented route is Keyframes mode: text-to-video with empty frame slots, or image-to-video with a First Frame and optional Last Frame. It does not provide Omni Reference mode or intermediate keyframes. Do not instruct the user to upload separate character, creature, and location images as Omni References for this model.

When several visual references are available, create a composite opening keyframe or another suitable visual reference still that combines the required identity and location information. Treat that still as a visual guide, not proof that every reference detail will persist. Native output FPS is not documented on the reviewed official page; keep it `UNVERIFIED OR UNCERTAIN` and separate it from project timeline FPS and delivery FPS.

### Kling VIDEO 3.0 and 3.0 Omni

`VERIFIED OFFICIAL DOCUMENTATION`: Kling's official VIDEO 3.0 guide describes text-to-video, image-to-video, start and end frames, native audio, multi-shot, start-frame element reference, enhanced subject consistency, and 3–15 second generation. The guide describes Custom Multi-Shot as a place to specify shot content, duration, framing, perspective, and camera movement. It also describes 3.0 Omni as the reference-oriented successor path. Product availability, account access, and current UI controls remain account-dependent.

Use the current official guide when the user names VIDEO 3.0 or Omni. Preserve the user's shot and micro-timeline plan, then map it to the model's supported Custom Multi-Shot or element-reference controls. Never assume that a model's advertised multi-shot timing equals frame-level control.

### Kling 4.5 Preview

Source pages: `https://kling.ai/feature/ai-video-generator` and `https://kling.ai/feature/kling-4-5-preview` — **UNVERIFIED - RECHECK BEFORE USE**.

`VERIFIED OFFICIAL DOCUMENTATION`: the current official page describes 3–45 second clips, text or Keyframes input, first frame or first + last frame, multi-shot prompting, native sound/music/dialogue, 480p Draft, and 1080p when available in the account. Its FAQ states a prompt limit up to 16,000 tokens and says Kling 4.5 Preview runs in Keyframes mode, with no Omni Reference or intermediate keyframes for this model. The page advertises MCP, CLI, and plugin access; that does not establish this workspace's account access or an API schema.

Use it for a 3–45 second text-to-video or keyframe-led multi-shot scene with explicit timed shots. Do not assume Omni references, intermediate keyframes, native output FPS, or a public API schema in this path.

### Kling 4.0

Source page: `https://kling.ai/quickstart/kling-4-model-user-guide` — **UNVERIFIED - RECHECK BEFORE USE**.

`VERIFIED OFFICIAL DOCUMENTATION`: the reviewed guide describes 3–30 seconds, up to 8,000 tokens, 720p/1080p/4K options, multi-shot, audio, keyframes, and an Omni Reference path. Keyframes and Omni are described as separate modes; reference roles must be named in the prompt. Some extension/HDR claims were marked coming soon in the source guide.

Use it when the documented reference workflow is more important than the 4.5 long prompt path. Verify the current interface before spending credits.

## Higgsfield

- **Popcorn:** `VERIFIED OFFICIAL DOCUMENTATION` describes text/image guided storyboard sequences up to eight frames. Use for composition and key moments; it does not establish motion timing.
- **DoP:** `VERIFIED OFFICIAL DOCUMENTATION` describes image-to-video from one key image with camera/effect presets and short durations. Use for a single controlled shot, not a complete fight choreography.
- **Cinema Studio:** `VERIFIED OFFICIAL DOCUMENTATION` describes multi-scene direction, reusable characters/locations, cameras, lenses, lighting, references, and multiple models. The current version-specific help page describes Cinema Studio 4.0 as supporting up to 50 references and clips up to 30 seconds. Select the version explicitly before planning around a limit.
- **Editing Room:** `VERIFIED OFFICIAL DOCUMENTATION` describes targeted edits to uploaded video, including subject/object, camera, angle, relight, upscale, and frame-rate tools. It requires an existing video and generates a new result.
- **Canvas:** `VERIFIED OFFICIAL DOCUMENTATION` describes node-based orchestration. Building the graph is separate from generation; generation nodes consume credits according to the service.
- **Soul/Soul Cinema:** image-generation routes useful for visual development or a start frame. Do not treat them as motion tools.

## Routing decisions

| Goal | Route |
|---|---|
| One multi-shot 10–45s prompt | Kling 4.5 Preview, if available |
| Multiple identity/location references | Composite First Frame or First + Last Frame in Kling 4.5 Preview |
| Eight planning images | Higgsfield Popcorn |
| One image-driven camera take | Higgsfield DoP |
| Multi-scene workspace | Cinema Studio after checking version limits |
| Repair an existing take | Editing Room |

Never guess an endpoint, API schema, or native output FPS from a product page.

## Official sources retained

- https://kling.ai/feature/ai-video-generator
- https://kling.ai/quickstart/klingai-video-3-model-user-guide
- https://kling.ai/quickstart/klingai-video-3-omni-model-user-guide
- https://kling.ai/feature/kling-4-5-preview
- https://kling.ai/quickstart/kling-4-model-user-guide
- https://higgsfield.ai/creator-hub/help-center
- https://higgsfield.ai/creator-hub/help-center/tools/which-higgsfield-tool-should-i-use
- https://higgsfield.ai/creator-hub/help-center/tools/how-do-i-use-cinema-studio
- https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-popcorn
- https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-dop
- https://higgsfield.ai/creator-hub/help-center/tools/how-do-i-use-editing-room
- https://higgsfield.ai/creator-hub/help-center/tools/how-do-i-use-canvas
