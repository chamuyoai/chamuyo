# Chamuyo on Google Agent & Scheduled Tasks (60-Second Setup)

Chamuyo keeps **1 root `SKILL.md`** and **2 Drive folders** (`chamuyo/` as source of truth, `chamuyazos/` as expendable runs/bus) so Google Agent and Google Tasks stay clean, fast, and free of multi-skill warnings.

## Option A — Direct Drive Instructions (60 Seconds, Zero Zip Issues)
1. **Paste Instructions**: copy `chamuyo/install/google-agent-instructions.txt` into your Google Agent / Gem custom instructions.
2. **Schedule the 10:00 PM Nightly Sweep**: create one recurring daily task at `22:00` pointing at `chamuyo/install/nightly-2200-task.md`.
3. **Two-Step Compiled Fast Path (Zero Context Bloat)**: Chamuyo publishes a tiny `chamuyazos/bus/pack/chamuyo-routing-index.json` (~3 KB) pointing to flat, uniquely named compiled cards (`chamuyazos/bus/pack/compiled/chamuyo-card-<skill>.md`) with active phases and compact variants pre-merged. Each turn does **1 Drive read** of the exact subskill card needed (with `chamuyo-sync-head.json` kept as full backup). Keep timeless laws in Gem instructions so subskill updates roll out in Drive without re-pasting instructions.

## Option B — Thin 2-File Installed Shell (Solves `ZIP_NOT_CLEAN`)
If your host's `skills:update_skill` security scanner rejects large multi-file zip uploads (`ZIP_NOT_CLEAN`), install the ultra-clean **2-file Thin Shell** (`SKILL.md` + `ROUTING-INDEX.json`) while keeping the full skill pack in Drive:
```bash
python3 chamuyo/scripts/local_check.py --build-thin-shell ./dist/thin-shell --zip ./dist/chamuyo-thin-shell.zip
```
Upload `./dist/chamuyo-thin-shell.zip` — just 2 plain UTF-8 files, zero nested `SKILL.md` files, zero scanner triggers!

## Zero-Server Local Checks & Updates
Test or update your local checkout anytime with standard Python 3 (no cloud server or API keys):
```bash
python3 chamuyo/scripts/local_check.py
python3 chamuyo/scripts/local_check.py --update-local
```
See `install/agent-bootstrap.md` and `install/claude-codex-antigravity.md` for Antigravity, Claude Code, Codex CLI, and Cursor setups.
