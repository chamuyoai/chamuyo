# Installing Chamuyo in Antigravity, Claude Code, Codex CLI & Cursor

Because only the root file is named `SKILL.md` (all internal crafts live at `subskills/<name>/PLAYBOOK.md`), every agent host sees **one clean skill** instead of noisy nested top-level entries.

## Antigravity
Symlink the `chamuyo/` folder (or `public/chamuyo/` for the 3-craft OSS edition) into your skills directory:
```bash
ln -s "$(pwd)/chamuyo" "$HOME/.agents/skills/chamuyo"
python3 chamuyo/scripts/local_check.py
```

## Claude Code
Place `chamuyo/` under `.claude/skills/chamuyo` (project-local) or `~/.claude/skills/chamuyo` (global):
```bash
mkdir -p ~/.claude/skills
ln -s "$(pwd)/chamuyo" ~/.claude/skills/chamuyo
```
Optional pre-commit check in `.git/hooks/pre-commit`:
```bash
#!/bin/sh
python3 chamuyo/scripts/local_check.py || exit 1
```

## OpenAI Codex CLI / AGENTS.md Hosts
`chamuyo/AGENTS.md` is already pre-configured for zero-question act-first routing. Point Codex at the repo or link `chamuyo/` into `~/.codex/skills/chamuyo`.

## Cursor / Windsurf
Add `chamuyo/SKILL.md` as an always-available project rule or workspace skill, and let the agent lazy-load `chamuyo/subskills/<name>/PLAYBOOK.md` on demand.

## Zero-Server Nightly Cron (macOS / Linux, Optional)
Want local memory decay and health checks every night at 22:00 without any cloud server?
```cron
0 22 * * * cd /path/to/chamuyo && python3 chamuyo/scripts/local_check.py --update-local >/dev/null 2>&1
```
