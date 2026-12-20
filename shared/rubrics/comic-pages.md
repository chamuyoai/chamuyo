# Rubric — `comic-pages` (Contextual Mode Bank + Timeless Floor)

Structure compliance earns `0` points. Start at `100` and subtract concrete quoted defects.
Pass gate: `>= 82` with `0` Tier-1 defects. Hard Tier-1 ceiling: `62`.

## Step 1 — Pick ONE Active Contextual Mode (Never Stack Contradictory Modes!)
Match the rubric to what the story is actually trying to be:
- **Mode A · Dialogue & Banter Comedy**: Voice distinctiveness, comedic timing/escalation, Wally Wood camera variety solving talking heads, metronome grid-and-break pacing, and crisp readable balloon navigation. **Penalize (`-25`)** starved 6-word telegrams or forced silence that kills the jokes.
- **Mode B · Caption-Counterpoint / Literary**: Sharp ironic pull between dry/layered narration captions and what the art reveals, architectural-to-atmospheric layout evolution (Ware/Eisner/Kishōtenketsu), zero cheesy slogans, earned breathing beat.
- **Mode C · Kinetic Action / Slapstick**: Physical causality, clear trajectories and attached limbs, silhouette speed, dynamic angles/ruptures, integrated diegetic SFX.
- **Mode D · Silent / Atmospheric Closure**: McCloud gutter closure, visual metaphor, hero-scale clarity (`>= 40%` *default* focal reveals), and wordless emotional subtext.

## Step 2 — Shared Craft Dimensions (All Modes)
1. **Authorial Tactile Medium & Figure-Ground Unity (`-20` if generic or split)**: Characters' faces, clothes, and linework obey the exact same physical ink/brush/grain grammar as the background—never smooth digital cartoon cutouts on textured backdrops or cloned stock examples.
2. **Purposeful Page Architecture & Eye-Path (`-20` if monotonous)**: Layout engine actively serves pacing, eye-flow, and page-turn payoff.
3. **Stateless Continuity & Exact Prop/Anatomy Locks**: Visible `[CHAR]`/`[ENV]`/`[PROP]` locks (including exact counts like 3 legs or signature tools) appear verbatim inside each stateless page prompt with zero-duplicate `scene_state_ledger`.

## Universal Disqualifiers (Tier-1 Cap `62` — `timeless`)
- Unreadable/garbled lettering or micro-text crammed into tiny slivers (`TIER1_UNRENDERABLE_COMPLEXITY_DEFECT`).
- Script-only or placeholder-stub substitute when illustrated comic art was requested (`TIER1_PLACEHOLDER_LAYOUT_DEFECT`).
- Dropped signature character/prop constraints (e.g., wrong limb count, erased key prop), broken reading order, leaked internal phase names, pre-work clarifying questions, or `.docx` output.
