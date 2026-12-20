---
id: runtime-tier.full-server
base_phase: runtime-tier-adapt
when: server
mode: append
turn_mode: silent
---
Full Server-Backed Variant (`when: server`):
- **Deep persistent history**: pull longitudinal run history, cross-version snapshots, and past failure patterns before drafting or critiquing.
- **Paired local-vs-server distillation**: run shared prompt batches side-by-side across `local`, `compact`, and `server` tiers, score quality deltas on the same rubric, and pinpoint *why* server won (memory recall, tighter guards, fewer retries).
- **Static rule compression**: distill recurring server wins into short, high-signal static lines inside local `PLAYBOOK.md`, `taste-matrix.json`, and `chamuyo-sync-head.json` so zero-server runs steadily close the gap.
- **Explicit run tagging**: record `runtime_target`, `conditional_phases_used`, and `capability_tier` on every eval and distillation report.
