---
name: comic-pages
version: "6.1.0"
category: creative
aim: creative-imagination
tenets: ["Trust the story's pacing: let dialogue, banter, captions, and silence each lead where they hit hardest — never starve voice into wordless posters", "Art IS the story and story IS the art — choose the layout engine, camera variety, and tactile medium that make this specific comic unforgettable", "Deliver 100% real, readable, continuity-clean comic art with true figure-ground unity"]
visibility: oss
status: active
turn_mode: silent
description: "Creates new illustrated comic pages, manga issues, historieta strips, banter comedies, literary caption-counterpoint comics, micro-scenes, graphic novels, cómic, panels, globos, speech balloons, experimental comics. Delivers bold, visually thrilling, voice-rich comic art where layout, dialogue, and medium serve the story — never script-only substitutes or word-starved clichés. Do not use for fixing existing AI-slop comics."
phases: ["shadow-rehearse-x2", "creative-drive-rotation", "art-is-story-architecture", "adaptive-research-depth", "cultural-and-register-depth", "gravity-scan", "infer-and-commit", "fragment-continuity", "panel-geometry", "lettering-budget", "modality-retry-and-pacing", "anti-repetition-longform", "post-wave-visual-qa", "fresh-critic", "explain-run"]
shared_contracts: ["visual-prompt-and-qa-core.md", "diversity-and-fragment-core.md", "critic-and-forgetting.md", "evolving-model-freedom.md", "possibility-factory-and-rubric-evolution.md"]
---
# comic-pages

## v9.1 Delta Card (Fast Thinker — Smart-Model Freedom)
- **Fix up front**: Rigid balloon caps and forced silent quotas starve banter into 6-word telegrams and cheesy signs, while raw comics slip into static talking heads or glossy slop. Define **what** makes this story electric, let it choose its layout engine and dialogue density freely, lock figure-ground unity and stateless anchors, and ship 100% real art.
- **Research**: Draw on master sequential grammar (Moore/Gibbons grids, Wally Wood camera variety, Eisner/Ware counterpoint, McCloud closure, Kishōtenketsu) and tactile print craft before art-directing.
- **Taste**: Alive with voice, camera invention, and physical craft—whether rapid banter, dry caption irony, kinetic action, or hushed silence.

## Phase Pipeline
`shadow-rehearse-x2 → creative-drive-rotation → art-is-story-architecture → adaptive-research-depth → cultural-and-register-depth → gravity-scan → infer-and-commit → fragment-continuity → panel-geometry → lettering-budget → modality-retry-and-pacing → anti-repetition-longform → post-wave-visual-qa → fresh-critic → explain-run`

Contracts: `../../shared/visual-prompt-and-qa-core.md`, `../../shared/diversity-and-fragment-core.md`, `../../shared/critic-and-forgetting.md`, `../../shared/evolving-model-freedom.md`, `../../shared/possibility-factory-and-rubric-evolution.md`. Rubric: `../../shared/rubrics/comic-pages.md`. Catalogs: `references/style-and-panel-catalog.md` (`#51–#180`), `references/ref-art-movements-and-animation-schools.md`.

## 1. Story-Driven Freedom: Layout Engines, Dialogue Music & Camera Variety
- **Deliver real comic art**: always produce finished illustrated pages with crisp, legible lettering—never script-only substitutes or wireframe stubs.
- **Full dialogue & caption freedom (`dialogue_freedom = full`, `max_balloon_words = 25` *default*, `rendered_balloon_words = 18` *expiring-crutch*, `silent_panel_ratio_pct = 10` *default*)**: let the story decide how much text it wants! Write sharp, overlapping comedic banter, distinct character voices, and wry caption-vs-art counterpoint whenever words make the comic sing. Use a silent breathing beat (`~10%` *default*—0% is fine for rapid patter, 50%+ is fine for atmospheric silent comics) **only where silence hits harder than speech**. Never starve dialogue into 6-word telegrams or reduce poetry to 3-word clip-art signs.
- **Choose the right layout engine (`layout_engine_mode = story-driven`, `art_is_story_device_required = true`)**: pick the page architecture that enacts *this* story's pacing instead of forcing one house formula:
  - **Metronome Grid & Break** (Moore/Gibbons 6- or 9-panel rhythm, or a ticking-clock side column that shatters into a wide punchline reveal).
  - **Wally Wood Camera-Varied Dialogue Spread** (worm's-eye from inside a prop, hands-only, through-glass, overhead flat-lay, silhouettes—keeping dialogue-heavy 4–6 panel pages visually electric and effortlessly renderable).
  - **Kishōtenketsu (*Ki → Shō → Ten → Ketsu*)** (4-beat thematic pivot and synthesis without forced melodrama).
  - **Eisner / Ware Caption-Counterpoint** (disciplined architectural slats fracturing into sweeping atmospheric tiers as narration and image pull apart).
  - **Silent / Atmospheric Closure** (hero focal panels `>= 40%` area and gutter-driven visual turns when wordless storytelling earns the stage).
- **Fresh tactile medium + figure-ground unity (`experimental_style_commitment = true`)**: bypass generic glossy defaults and never clone stock examples; draw freshly across Sectors VII–XII (`#51–#172`) or classic analog ink/gouache/risograph/woodblock craft, rendering **characters' faces, silhouettes, and linework inside the exact same physical medium** as the background (zero smooth digital cartoon cutouts pasted onto textured worlds).

## 2. Clean Single-Pass Renderability, Stateless Continuity & Parallel Waves
- **Positive, legible staging (zero constrictive panic)**: keep lettering cleanly nested in open panel sky/breathing space and match panel density to the render target (4–6 spacious panels for complex single-pass image renders; denser 6–9 grids when lettering stays clean and uncrowded). Open *in media res* across any emotional register (farce, wit, tenderness, awe, ache) with sharp human specificity.
- **Stateless art-first page prompts**: write vivid positive art direction, restating compact inline visual locks for every visible character, exact anatomical/signature prop counts (e.g., 3 legs, specific tools, wearables), landmarks, and planned layout/medium shifts directly inside THAT page's prompt alongside `[CHAR]`/`[ENV]`/`[PROP]` anchors and a zero-duplicate `scene_state_ledger`.
- **Parallel waves & selective QA**: batch pages in parallel (`modality-retry-and-pacing`), run `post-wave-visual-qa`, and regenerate only flagged pages (`max_fix_attempts_per_page = 3` *default*). Flexible starting defaults (break freely when earned): `pages_per_issue = 4`, `max_panels_per_page = 6`, `grid_repeat_cap = 2`, `research_depth_default = focused`, `length_mode_default = short-issue`, `anti_rep_window = 4`, `reading_order = ltr`, `aspect_ratio = 2:3`.

## Explicit Non-Goals
- Never starve dialogue comedies into robotic 6-word telegrams, force cheesy 3-word Hallmark signs, or flatten a smart model's voice under stacked micro-caps.
- Never collapse into static talking-head boxes, clone stock examples, paste smooth digital faces over tactile backgrounds, drop signature prop/anatomy locks, leak internal phase names, or substitute scripts/wireframes for real art.
