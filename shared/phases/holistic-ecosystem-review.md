---
id: holistic-ecosystem-review
lineage: Periodic all-skills coherence, overlap, and missing-phase review
turn_mode: silent
prevents: Subskill sprawl, overlapping boundaries, duplicated rules, and lingering crutches.
---
Periodically (weekly, after 20+ new signals, or on explicit ecosystem review), audit the entire `chamuyo/` graph as one system:
1. **Overlap & Collision Check**: compare subskill descriptions and phase lists pairwise; flag any pair with high overlap (`>= 40%`) for tighter boundaries or merging.
2. **Promote Missing Shared Phases**: spot any recurring rule repeated across `>= 3` subskill playbooks and extract it into one compact atomic phase (`<= 200` words) under `shared/phases/`.
3. **Prune & Retire**: check orphan phases (`0` users), thin eval coverage, and `expiring-crutch` defaults that newer models already clear unaided — retire dead scaffolding to keep context electric.
4. **Single-Skill Hygiene**: confirm `chamuyo/SKILL.md` remains the sole `SKILL.md` file and every subskill uses `subskills/<name>/PLAYBOOK.md`.
Record concise findings out of band under `chamuyazos/data/runs/` (defer edits to `outbox/proposals/` if `update_mode: "remote"`).
