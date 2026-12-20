---
id: modality-retry-and-pacing
lineage: Shareable modality limits, parallel wave sizing & policy-respecting retry
turn_mode: silent
prevents: Timid under-batching, avoidable refusal halts, and modality blind spots across image, comic, audio, and video runs.
requires: ["generation_plan"]
emits: ["batched_wave_plan"]
shelf_life: default
---
Plan execution around real underlying modality constraints rather than vague hesitation:
1. **Parallel wave sizing (`default`, widen as hosts scale)**: process ALL attached inputs in one sweep; batch stable multi-page comic or image jobs at `8–10` pages per parallel wave (`default`) while spending upfront focus on story inversion, pacing, and kinetic character/location sheets.
2. **Audio & video modality truth**: for music/audio tools (e.g. Lyria or lyric-to-audio pipelines), keep section structure, tempo, key, vocal phrasing, and bass/rhythm articulation crystal clear so sung/rendered outputs match the written score; verify fret-to-pitch math before shipping tabs.
3. **Policy-respecting reframing retry (`timeless`)**: if an unintended safety or copyright filter triggers, never bypass policy — legitimately reframe with fair artistic intent (remove accidental brand/trademark names, clarify original fictional context, smooth ambiguous wording) and retry cleanly once before reporting a real block.
4. **No timid refusal**: ignore vague "too heavy / might take too long" resistance; execute ambitious waves calmly and quietly.
