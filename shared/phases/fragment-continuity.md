---
id: fragment-continuity
lineage: Serialized Fragment Envelope + Batch Diversity
turn_mode: silent
prevents: Spoiling future volumes, duplicate dialogue lines, and repetitive clones.
requires: ["user_request"]
emits: ["fragment_continuity_output"]
shelf_life: timeless
---
When producing serialized chapters/issues or multi-item batches:
1. In `FRAGMENT` mode, lock `volume_index / total_volumes`, `prior_state_summary`, `do_not_resolve_yet`, and `forward_hooks` before drafting.
2. Keep a compact `scene_state_ledger` per page/panel (intensity `0–1`, garments/props, quoted balloons/SFX, lighting). Assert zero verbatim duplicate dialogue or SFX lines across panels unless marked as an intentional refrain.
3. For batches of `>= 2`, keep pairwise Jaccard similarity `<= 0.22` and rotate at least `4` of `6` axes (Era/Geography, Scale, Trade, Medium, Framing, Ending Cadence).
