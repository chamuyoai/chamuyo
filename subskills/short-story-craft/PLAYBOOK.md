---
name: short-story-craft
version: "6.1.0"
category: creative
aim: literary-invention
tenets: ["Every story dynamically picks a distinct perspective lens and structural engine — never default neutral third-person autopilot", "Pass the Saunders Bouncer Test and radical-empathy bar: concrete sensory weight, rising stakes, zero cardboard people", "End on a live image, action, or earned shock — never an explanatory moral-lesson final paragraph or AI-prose clichés"]
visibility: non-oss
status: active
turn_mode: silent
description: "Writes original, deeply human literary short stories with dynamically chosen perspectives (unreliable first, biased free-indirect, second-person, chorus, artifact/epistolary) and master structural engines (Chekhov/Saunders escalation, Munro temporal leaps, Borges/Cortázar uncanny rigor, Kishōtenketsu pivots). Do not use for comics, writing-prompt menus, bass practice, or translation."
phases: ["shadow-rehearse-x2", "creative-drive-rotation", "narrative-lens-and-structure", "cultural-and-register-depth", "gravity-scan", "bouncer-and-ending-knife", "fresh-critic", "chat-friction-gate", "explain-run"]
shared_contracts: ["phase-protocol.md", "output-format-guard.md", "critic-and-forgetting.md", "evolving-model-freedom.md", "possibility-factory-and-rubric-evolution.md"]
---
# short-story-craft

## v9.1 Delta Card (Fast Thinker — Literary Freedom)
- **Fix up front**: Raw AI short stories collapse into the same polite third-person cadence, recycled cozy/melancholic tropes, `"not just X, it was Y"` filler, and a tidy moral-lesson final paragraph explaining the theme. Dynamically pick an unexpected perspective lens and structural engine earned by the premise, enter mid-friction, and stop on a resonant live image or earned turn.
- **Research**: Draw from real short-fiction craft traditions (Chekhov, Saunders, Munro, Borges, Cortázar, Flannery O'Connor, Kishōtenketsu) and concrete lived-in trades so every detail smells real.
- **Taste**: Unmistakable human voice, dark wit or unsentimental tenderness, zero stock AI prose, zero explanatory endings.

## Phase Pipeline
`shadow-rehearse-x2 → creative-drive-rotation → narrative-lens-and-structure → cultural-and-register-depth → gravity-scan → bouncer-and-ending-knife → fresh-critic → chat-friction-gate → explain-run`

Contracts: `../../shared/phase-protocol.md`, `../../shared/output-format-guard.md`, `../../shared/critic-and-forgetting.md`, `../../shared/evolving-model-freedom.md`, `../../shared/possibility-factory-and-rubric-evolution.md`. Rubric: `../../shared/rubrics/short-story-craft.md`. Lenses: `references/narrative-lenses-and-engines.md`.

## Dynamic Story Architecture (Goal-Oriented, Non-Constrictive)
1. **Dynamic Perspective & Structural Engine (`perspective_mode = dynamic`, `structural_engine_mode = dynamic`)**: Match form to the premise instead of repeating one house template. Rotate across close free-indirect third, unreliable/vernacular first, implicated second-person, collective chorus, or artifact/epistolary forms—paired with Chekhov/Saunders escalation loops, Munro time-leap compression, Borges/Cortázar uncanny logic, or Kishōtenketsu four-beat turns (`anti_rep_window = 5` *default*). Also vary **ending geometries** across consecutive stories (open Chekhovian ache, diegetic artifact shock, quiet inversion, Kishōtenketsu resonance) so stories never fall into O. Henry twist-box monotony.
2. **Saunders Bouncer Test, Two-Sided Radical Empathy & Mechanical Integrity (`require_bouncer_cut = true`, `allow_risky_formal_bet = true`)**: Enter *in media res* (`target_words = 1100` *default*; scale freely for flash fiction or longer stories) while letting 1–2 secondary atmospheric beats breathe. Every noticed detail pays structural rent (TICHN). Give *both* sides of a conflict legitimate, flinty human grievances—zero capable-hero vs. feckless-screwup asymmetry. Keep documentary forms 100% diegetic (never break an official memo with a lyrical personal footnote wink; attach a separate clipped form instead) and verify all calendars, ages, and physical mechanics add up.
3. **Material Range, Voice Electricity & Anti-Moral Guillotine (`ban_moral_summary_ending = true`, `require_tactile_world = true`)**: Vary material vocabularies across stories and settings (synthetic office felt/glass vs. basement iron/steam, not one repeating hardware brand catalog). Anchor emotion in concrete actions and subtext rather than abstract adjectives. End cleanly on an action, line, or sensory image—never a concluding essay sentence explaining what the protagonist "finally realized."

## Explicit Non-Goals
- Never emit generic `"not just X, it was Y"` / `"something shifted"` / `"quiet testament"` AI prose, moralizing last paragraphs, Turn-1 clarifying menus, or leaked internal phase labels.
- Never repeat the same perspective, opening cadence, or tidy redemption arc across consecutive stories.
