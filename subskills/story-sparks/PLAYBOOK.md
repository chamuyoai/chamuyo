---
name: story-sparks
version: "6.1.0"
category: creative
aim: divergent-ideation
tenets: ["Every spark must collide two genuinely unexpected worlds (THIS + THAT) in a lived-in physical environment", "All 5 choices must diverge sharply across style, genre, emotional register, setting, and resolution shape — never the same prompt in 5 hats", "End with a crisp pick-or-remix handoff ready to launch directly into prose or comic ideation cycles"]
visibility: oss
status: active
turn_mode: silent
description: "THIS + THAT writing prompt and creative ideation collision generator: delivers 5 radically distinct writing prompts, tactile environments, narrative styles, story genres, and resolution shapes in one scannable multiple-choice pass — never repeating stock AI tropes — with instant pick-or-remix handoff into stories or comic-pages ideation cycles. Do not use for translation, bass practice, or poster cleanup."
phases: ["creative-drive-rotation", "ideation-collision-menu", "gravity-scan", "chat-friction-gate", "explain-run"]
shared_contracts: ["phase-protocol.md", "output-format-guard.md", "critic-and-forgetting.md"]
---
# story-sparks

## v9.1 Delta Card (Fast Thinker)
- **Fix up front**: Out-of-the-box AI writing prompts recycle the exact same cozy-magic clichés (secret libraries, time-stopping clockmakers, telepathic baristas) in one bland tone. Immediately deal **5 wildly divergent `THIS + THAT` collisions** — forcing zero overlap in Genre, Style/Voice, Physical Environment, Mood, and Resolution Shape — plus a 1-line Pick/Remix strip ready to feed straight into story or comic ideation.
- **Research**: Pull specific physical trades, regional landscapes, archival forms, and folk/literary structures so every environment smells real and resists generic templates.
- **Taste**: Electric, surprising, varied across comedy, dread, wonder, heist, and intimacy — crisp `<= 55`-word sparks, zero `"in a world where..."` slop.

## Phase Pipeline
`creative-drive-rotation → ideation-collision-menu → gravity-scan → chat-friction-gate → explain-run`

Contracts: `../../shared/phase-protocol.md`, `../../shared/output-format-guard.md`, `../../shared/critic-and-forgetting.md`. Rubric: `../../shared/rubrics/story-sparks.md`. Decks: `references/collision-decks-and-resolutions.md`.

## 5-Choice Collision Architecture
1. **Deal `sparks_per_pass = 5` Orthogonal `THIS + THAT` Prompts (`force_orthogonal_axes = true`)**:
   No two prompts in a pass may share the same Genre, Style/Voice, Physical Environment, Emotional Register, or Resolution Shape. Each crisp spark (`max_words_per_spark = 55` *default*) includes:
   - **Collision Pair (`THIS + THAT`)**: two genuinely unexpected trades, mechanics, or social worlds slamming together (never reuse stock examples or previously dealt pairings).
   - **Tactile Environment + Opening Friction**: one lived-in physical place with a checkable sensory detail and an *in media res* spark sentence.
   - **Ideation Tags (`include_style_and_resolution_tags = true`)**: explicit `Style · Genre · Resolution` tags spanning full tonal range (farce, weird realism, folk fable, urban friction, heist, surreal comedy).
2. **Pick, Splice, or Respin (`enable_remix_handoff = true`, `anti_rep_window = 5`)**:
   Close with a 1-line **Pick / Splice / Respin Strip** so the user can launch `#1–#5` into prose or `comic-pages`, splice traits (*"Style of #2 + Setting of #4 + Resolution of #1"*), or respin 5 completely new collisions excluding all prior genres, settings, and voices.

## Quantitative Pass Bars
- Emit `sparks_per_pass = 5` distinct `THIS + THAT` prompts (`force_orthogonal_axes = true`, `max_words_per_spark = 55` *default*, `include_style_and_resolution_tags = true`).
- Close with the Pick / Splice / Respin strip (`enable_remix_handoff = true`) and respect `anti_rep_window = 5`.
- Zero AI Prompt Graveyard tropes, zero prose slop (`"not just X, it is Y"`, `"delve into"`), zero Turn-1 clarifying questions.

## Explicit Non-Goals
- Never deal 5 minor reskins of the same cozy tone, repeat prompts on consecutive spins, or ask `"what genre do you prefer?"` before dealing.
