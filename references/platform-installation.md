# Platform installation

This file contains platform instructions only. The cinematic knowledge remains in the other references.

## OpenCode V2

OpenCode discovers global directory skills under `~/.config/opencode/skills`, and also checks compatibility locations such as `~/.claude/skills`. A directory skill is discovered through its `SKILL.md`; the path-derived ID is `anime-film-director`.

Install the directory so this relative structure exists:

```text
<skill-source>/anime-film-director/SKILL.md
<skill-source>/anime-film-director/references/
<skill-source>/anime-film-director/templates/
<skill-source>/anime-film-director/examples/
<skill-source>/anime-film-director/scripts/
```

For a global OpenCode install, place it in `~/.config/opencode/skills/anime-film-director/`. For a project install, use `.opencode/skills/anime-film-director/`. Load it with the exact ID `anime-film-director`. If both global OpenCode and compatibility copies exist, keep their contents identical; OpenCode's documented source precedence selects the OpenCode global source over the global compatibility source.

Official reference: https://opencode.ai/docs/skills/

## Claude Code

Claude Code discovers directory skills from `~/.claude/skills/<skill-name>/SKILL.md` and project skill directories. Copy the complete directory to `~/.claude/skills/anime-film-director/` or `.claude/skills/anime-film-director/`, then invoke `/anime-film-director`. Current Claude Code watches skill files; use `/reload-skills` if a new skill does not appear.

Official reference: https://code.claude.com/docs/en/skills

## Claude.ai and the Agent Skills API

For Claude.ai, upload only `anime-film-director.zip`, not the outer kit ZIP or knowledge archive. Keep the top-level `anime-film-director/` directory with `SKILL.md` inside. Enable Code execution and file creation (also labelled Create and edit files). In the current interface use Plugins → Add → Upload plugin; an interface that shows Customize → Skills may offer Upload a skill instead. Enable the uploaded skill, then start a conversation that invokes its directing workflow. Organization policy may control upload availability.

Checked against official documentation on 2026-12-18. The package structure and local checks have been verified; an authenticated Claude.ai upload and Claude Code model execution were not performed in this environment. OpenCode runtime loading of the prior package revision is preserved in the companion research archive; the current release additionally undergoes extracted-package checks.

For the API, custom skill upload and activation are separate operations. Follow the current Agent Skills documentation and API schema for the account and date in use; do not copy an old endpoint or assume a UI feature is available in every deployment.

Official references:

- https://support.claude.com/en/articles/12512198-how-to-create-custom-skills
- https://support.claude.com/en/articles/12512180-use-skills-in-claude
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/quickstart
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices

## Portable path rule

All links from `SKILL.md` use paths relative to the skill directory. The package does not depend on Termux, OpenCode configuration files, a project root, an API key, or a particular account.
