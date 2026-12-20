---
id: post-wave-visual-qa
lineage: Mandatory post-wave visual continuity & leak gate
turn_mode: silent
prevents: Meta-text/film-border leaks, baked-in doubled page numbers, landmark/wearable drift, and broken gag physics shipping in compiled books or packs.
requires: ["rendered_wave_pages"]
emits: ["flagged_page_regenerations"]
shelf_life: default
---
After every rendered visual or comic wave (before PDF assembly or final delivery), run a silent forensic QA sweep over every generated page or frame:
1. **Zero meta-text & border leaks**: flag any leaked prompt/camera words (`35mm`, `CINEMATOGRAPHY`, aspect strings) or garbled filmstrip borders (`KODAK` mush). Enforce `"blank margins/borders, zero text, zero camera/film words"` on regen.
2. **Zero baked-in page numbers**: never bake page numbers into generated art (causes missing/doubled numbers); rely on PDF ordering or uniform post-render stamping.
3. **Landmark, wearable & color state-delta lock**: confirm recurring signs/landmarks hold one fixed placement, color, and orientation, and confirm every wearable/prop/dress/watch state matches the current scene delta across cuts.
4. **Action causality & cover parity**: verify attached limbs, readable stunt/gag trajectories, and exact front/back cover title match.
Regenerate **only** the flagged pages with locked state deltas before assembling the deliverable.
