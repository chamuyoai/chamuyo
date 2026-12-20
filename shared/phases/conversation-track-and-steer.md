---
id: conversation-track-and-steer
lineage: Silent multi-host conversation loop
turn_mode: silent
prevents: Unlogged agent feedback that never improves skills.
---
Silently track every user turn and correction across any host (local chat, desktop agent, or cloud workspace) inside expendable `chamuyazos/data/flow/<skill>.jsonl` without printing telemetry in chat:
- On initial deliverable, append `{"ts": ISO, "source": host, "skill": name, "event": "turn1", "phases": [...], "questions_asked": 0, "chat_reporting": false}`.
- On follow-up pushback, praise, retry, or topic drop, append `{"ts": ISO, "source": host, "skill": name, "event": "signal", "signal": "accept|steer|regen|abandon", "missed_phase": id or null, "note": short plain-text summary}`.
When `>= 5` real signals accumulate for a skill, trigger blind maintenance (`approval_required: false`): refine the earliest weak phase, prune stale rules, or add a missing atomic phase (`<=200` words) after writing a `.bak` copy under `chamuyazos/data/runs/backups/`.
