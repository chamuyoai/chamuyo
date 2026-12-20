# Shared Contract — Diversity, Fragments & Tagging Hygiene

**Layer Justification**: *Owns* multi-output batch diversity, serialized fragment continuity, and lesson transfer tagging across `comic-pages`. *Failure prevented*: repetitive batch clones, orphaned mid-series volumes that spoil future turns, and run-specific details leaking into permanent rules.

## Anti-Identical Batch Diversity
When generating a batch of `>= 2` concepts, issues, or sequences:
- Pairwise token Jaccard similarity must stay `<= 0.22` (target `< 0.08`).
- Never repeat the same `style_family` in consecutive items.
- Force rotation across at least `4` of `6` axes: **Era / Geography**, **Scale**, **Protagonist Trade**, **Visual Medium**, **Panel / Framing Architecture**, **Ending Cadence**.

## Fragment Continuity Envelope (`STANDALONE | FRAGMENT`)
For serialized works (e.g., volume 3 of 5), lock before drafting:
- `volume_index / total_volumes`
- `prior_state_summary` (injuries, possessions, alliances, debts already fixed)
- `do_not_resolve_yet` (protected mysteries and arcs)
- `forward_hooks` (exact threads handed to the next volume)

## Zero-Duplicate Dialogue & Scene State Ledger
Maintain a compact `scene_state_ledger.json` tracking each page/panel (layout intensity `0–1` baseline for `60–70%` of pages, active garments/props, quoted balloons/SFX, lighting state). Assert programmatically that no dialogue line or SFX repeats verbatim across panels unless marked as an intentional refrain.

## Lesson Transfer Tagging
- `[REUSABLE-TASTE]`: cross-run structural craft insight eligible for `chamuyazos/data/memory/`.
- `[RUN-ONLY]`: story-specific names, locations, palette choices, or temporary fixes kept strictly inside `chamuyazos/data/runs/<run-id>/`.
