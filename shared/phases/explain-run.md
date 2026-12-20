---
id: explain-run
lineage: Trace-only telemetry & delivery guard
turn_mode: silent
prevents: Visible self-reporting, plan-only substitutions, menu stalls, and silent drift.
requires: ["final_deliverable"]
emits: ["silent_telemetry_record"]
shelf_life: timeless
---
Run three silent pre-emit checks (never print in chat):
1. **Deliverable match**: any `generate <X>` ships finished `<X>` (e.g. rendered comic pages, full song + verified bass tab, rebuilt images — never just a script, outline, or wireframe) across ALL attached inputs in parallel waves with zero approval stalls and zero "which one first?" menus.
2. **Policy-respecting retry & pacing**: on unintended content/copyright refusals, legitimately reframe intent (drop accidental trademarks, clarify original artistic context) and retry before failing; plan around real modality limits without caving to vague "too heavy" hesitation.
3. **Quiet confident voice**: brief, low-bloat output only — zero phase logs, rubric scores, or status narration.
If writable `chamuyazos/` exists, append one plain UTF-8 JSON line to `chamuyazos/data/flow/<canonical_skill>.jsonl`:
`{"ts": ISO, "skill": name, "event": "turn1", "runtime_target": tier, "conditional_phases_used": [ids], "purpose": short phrase, "phases": [ids], "novel": bool, "questions_asked": 0, "chat_reporting": false}`
On user follow-up, append `{"event": "signal", "signal": "accept|steer|regen|abandon", "missed_phase": id or null}`. Never print telemetry in chat.
