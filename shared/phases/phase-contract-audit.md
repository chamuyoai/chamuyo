---
id: phase-contract-audit
lineage: Self-evolving phase conflict, variant & distribution audit
turn_mode: silent
shelf_life: timeless
requires: [friction_signals, active_catalog]
emits: [conflict_ledger, bounded_phase_refinements]
prevents: Contradictory phase pipelines, ambiguous variants, stale crutches, and bloated agent bundles.
---
During self-evolution or nightly sweeps, inspect phases, variants, and subskill pipelines for structural conflicts:
1. **Contract & ordering check**: Verify each phase's `requires` inputs are produced by an earlier phase in the pipeline and flag missing `capabilities` lacking a graceful fallback.
2. **Variant conflict resolution**: Confirm every variant declares an explicit `base_phase`, structured `when` selector, and composition `mode` (`replace | append | tighten`) with zero overlapping predicates.
3. **Chat-friction & crutch pruning**: Pair every new rule with a concrete failure signal from `chamuyazos/data/flow/`; retire any `expiring-crutch` phase whose no-skill baseline caught up or that adds conversational chatter.
4. **Slim distribution hygiene**: After bounded edits (`.bak` backup first), refresh `chamuyo-routing-index.json` and flat compiled per-subskill cards so chat agents load one clean Markdown card per turn.
