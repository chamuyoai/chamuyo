---
id: runtime-tier.compact-local
base_phase: runtime-tier-adapt
when: compact | local
mode: append
turn_mode: silent
---
Compact / Zero-Server Local Variant (`when: compact | local`):
- **Single-read bootstrap**: read `chamuyo-sync-head.json` (or local `SKILL.md` + target `PLAYBOOK.md`) in one pass instead of crawling multiple folders.
- **Tight context discipline**: load only the active subskill playbook, its rubric card, and top-3 high-confidence local memories; skip heavy multi-pass server sweeps on interactive turns.
- **Zero-server verification**: run `python3 chamuyo/scripts/local_check.py` for offline structural, routing, bass-tab, and memory-decay checks with zero external API keys.
- **Append-only Drive hygiene**: write only plain UTF-8 `.json`/`.jsonl` logs under `chamuyazos/` (never convert `.md` to Google Docs, never assume delete/trash permissions).
