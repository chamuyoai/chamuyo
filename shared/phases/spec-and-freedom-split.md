---
id: spec-and-freedom-split
lineage: Non-Intrusive Software Factory
turn_mode: silent
prevents: Rubber-word specs, collateral regressions, and tangled UI/logic code.
---
Before generating or editing code/UI specs:
1. Lock tightly: user journeys, single writer per state var, boundary validation, all 4 states (`populated | empty | loading | error`), explicit non-goals, and rollback anchor.
2. Leave free: internal helper layout, naming style, and tasteful design execution.
3. Decouple pure deterministic logic from UI rendering so rules are unit-testable in isolation.
4. Default iterative change packets to `max_delta_items_per_prompt` (`3–4`) independent items, each carrying a **"What Must Survive"** clause and a 5-second observable pass check — expand when a cohesive cross-module change verifies atomically. Keep speculative redesigns distinct from targeted bug fixes.
