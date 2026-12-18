# Install `anime-film-director` in Claude

## What this skill does

- Directs anime action scenes with geography, physics, camera, timing, effects, and sound.
- Produces model-aware visual prompts, video prompts, shot plans, and reviewable production packages.
- Validates timing and prompt structure without claiming generated-video quality.

## Requirements and limits

Claude's official custom-skill documentation says custom skills are available on Free, Pro, Max, Ultra, Team, and Enterprise plans, with Code execution enabled. Team and Enterprise owners may also need **Code execution and file creation** and **Skills** enabled under Organization settings → Plugins & skills. Individual Free, Pro, Max, and Ultra users enable **Code execution and file creation** (also called **Create and edit files**) in Settings → Capabilities.

The required `SKILL.md` frontmatter fields are `name` and `description`. Claude's documented limits are: `name` is at most 64 characters and uses lowercase letters, numbers, and hyphens only; `description` is non-empty and at most 1,024 characters. Neither may contain XML tags; `name` must not use reserved words such as `anthropic` or `claude`. This project complies: `name: anime-film-director` is 19 characters, and its description is 277 characters. `license` and `compatibility` are extra fields retained for portability.

The fetched official pages do not state a numeric custom-skill ZIP upload limit. **UNVERIFIED - RECHECK BEFORE USE:** do not apply a generic chat upload limit to skill ZIPs. The size command below reports the artifact size so it can be compared with the current upload UI.

Sources checked before writing: [custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills), [use skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude), and [Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview). See [`references/platform-installation.md`](references/platform-installation.md) for the cross-platform installation notes.

## Build the upload ZIP

Run these commands from this repository's root. The archive's root folder is exactly `anime-film-director/`, matching `name:` in `SKILL.md`; it does not use a GitHub `-main` folder.

```bash
REPO_DIR="$PWD"
BUILD_DIR="/data/data/com.termux/files/usr/tmp/opencode/anime-film-director-build"
rm -rf "$BUILD_DIR" "$REPO_DIR/anime-film-director.zip"
mkdir -p "$BUILD_DIR/anime-film-director"
cp SKILL.md LICENSE "$BUILD_DIR/anime-film-director/"
cp -a references scripts templates examples "$BUILD_DIR/anime-film-director/"
find "$BUILD_DIR/anime-film-director" -type d -name __pycache__ -prune -exec rm -rf {} +
(cd "$BUILD_DIR" && zip -qr "$REPO_DIR/anime-film-director.zip" anime-film-director \
  -x 'anime-film-director/tests/*' 'anime-film-director/docs/*' \
     '*/__pycache__/*' '*/.git*' '*.pyc')
unzip -Z1 anime-film-director.zip
unzip -Z1 anime-film-director.zip | grep -E '(^|/)(tests|docs|__pycache__|\.git)(/|$)' && exit 1 || true
stat -c 'anime-film-director.zip: %s bytes' anime-film-director.zip
```

The copy list includes only `SKILL.md`, `LICENSE`, `references/`, `scripts/`, `templates/`, and `examples/`; it therefore excludes `tests/`, `docs/`, `.git*`, caches, and repository-only files.

## Upload and enable in Claude.ai

1. Enable Code execution and file creation in Settings → Capabilities. Team and Enterprise organizations must also have the required policy toggles enabled by an owner.
2. Open **Plugins** in the sidebar or `https://claude.ai/plugins`, select **Add**, then **Upload plugin**, and upload `anime-film-director.zip`.
3. If the account still shows **Customize**, open Customize → Skills, select **+**, **+ Create skill**, then **Upload a skill**.
4. Find the upload under your skills/plugins and enable it.
5. Start a new chat and ask: `Use anime-film-director to plan a 10-second anime duel on a rainy roof.` Confirm that Claude begins with the four-field intake or its numbered text-menu fallback.

Claude Desktop does not have a separate ZIP upload path described in the official pages checked here. **UNVERIFIED - RECHECK BEFORE USE:** upload through the documented Claude.ai flow, then use the skill in Desktop only if the signed-in account exposes the enabled skill there. The official page documents Claude for Mac/Cowork skill recording, which is a different workflow.

## Claude Code

Copy the complete project directory to either `~/.claude/skills/anime-film-director/` for a personal skill or `.claude/skills/anime-film-director/` for a project skill, preserving `SKILL.md` at that exact path. Then invoke `/anime-film-director` or ask for a matching anime-film-director task. See [`references/platform-installation.md`](references/platform-installation.md) for the Claude Code and OpenCode details.

## Differences from OpenCode

- OpenCode can provide a host question tool; Claude or another host may not. If no question tool exists, use the numbered text-menu fallback in `references/interactive-intake.md`.
- Claude.ai network access varies by settings and may be unavailable. Do not claim live canon research occurred; use supplied references, mark missing research `UNVERIFIED OR UNCERTAIN`, and state what the user must provide or verify.
- `scripts/` uses Python 3 standard-library modules only. Run its validators with Python 3; no third-party package is required.

## Troubleshooting

- **Skill not appearing:** verify Code execution/file creation and the Skills policy are enabled, then check the skills list and start a new chat.
- **Wrong folder name:** the ZIP must contain `anime-film-director/SKILL.md`; do not use a GitHub `anime-film-director-main/` root.
- **Frontmatter rejected:** check that `name` and `description` exist, that the name is lowercase kebab-case and within 64 characters, and that the description is within 1,024 characters without XML tags or reserved name words.
- **ZIP nested one level too deep:** list it with `unzip -Z1 anime-film-director.zip`; the first entries must begin `anime-film-director/`, with `SKILL.md` directly inside that folder.
