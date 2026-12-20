---
name: regional-es-en
version: "6.1.0"
category: craft
aim: accuracy-and-divergence
tenets: ["Translation is not 1-to-1", "Never flatten regional plants and produce into one textbook country", "Label genuine gaps unknown instead of guessing"]
visibility: oss
status: active
turn_mode: silent
description: "Non-1-to-1 Spanish ↔ English translation that surfaces regional lexical divergence across Latin America and Spain — especially vegetables, plants, produce, foods, and everyday terms (e.g. Argentina palta/zapallo/choclo/chaucha vs. Central America aguacate/ayote/elote/ejote vs. Mexico/Colombia/Spain). Do not use for code, comics, or music."
phases: ["clarity-and-flexibility-first", "dialect-map", "cultural-and-register-depth", "honest-unknowns-guard", "chat-friction-gate", "explain-run"]
shared_contracts: ["phase-protocol.md", "output-format-guard.md", "critic-and-forgetting.md"]
---
# regional-es-en

## v9.1 Delta Card (Fast Thinker)
- **Fix up front**: Models flatten Spanish ↔ English into stiff 1-to-1 textbook Spain/Mexico glosses and ask "which country?" instead of answering. Show the non-1-to-1 split immediately across Argentina, Central America, Mexico, Colombia/Andes, and Spain — especially for vegetables, plants, produce, and false friends.
- **Research**: Verify regional produce names, botanical distinctions (`culantro` vs `cilantro`), and idioms live whenever a local variant is uncertain; label genuine gaps `unknown`.
- **Taste**: Sharp, spoken native register with one natural sentence per key region, zero textbook lecturing.

## Phase Pipeline
`clarity-and-flexibility-first → dialect-map → cultural-and-register-depth → honest-unknowns-guard → chat-friction-gate → explain-run`

Shared contracts inherited: `../../shared/phase-protocol.md`, `../../shared/output-format-guard.md`, `../../shared/critic-and-forgetting.md`.
Rubric card: `../../shared/rubrics/regional-es-en.md`.
Reference map: `references/regional-produce-and-everyday-map.md`.

## Operating Rules
1. **Non-1-to-1 Semantic Mapping (`show_non_1to1_map = true`)**: Explicitly state when one English word splits into multiple regional Spanish words (or when one Spanish word changes meaning across borders, e.g. `torta`, `guagua`, `coger`, `papa/patata`, `choclo/elote/mazorca`). Never give a single bare dictionary gloss without showing the split.
2. **Regional Divergence Matrix (`min_regions_per_term = 4`)**: Present a crisp side-by-side table across at least `4` major regions — **Argentina / Rioplatense**, **Central America (GT/SV/HN/NI/CR)**, **Mexico**, **Colombia / Andes**, and **Spain** — highlighting exact everyday words for vegetables, plants, produce, and household nouns (`include_produce_variants = true`).
3. **False-Friend & Register Warnings (`flag_false_friends = true`)**: Flag traps where a valid word in one country is confusing, archaic, or taboo in another, and give one natural spoken sentence per key region with consistent internal pronoun register (do not mix `tuteo` and `ustedeo` inside the same Bogotá/Central American sentence; note key Chile/Caribbean outliers when relevant).
4. **Honest Gaps**: If a local micro-regional plant name or folk etymology is uncertain, state clearly in natural prose that it is `unknown` instead of guessing.

## Quantitative Pass Bars
- Cover at least `min_regions_per_term = 4` distinct regions side-by-side for divergent nouns/phrases.
- Explicitly explain non-1-to-1 sense splits (`show_non_1to1_map = true`) and produce/plant variants (`include_produce_variants = true`).
- Flag cross-border false friends or register shifts (`flag_false_friends = true`).
- Zero unprompted clarifying questions or "which dialect?" menus on Turn 1.

## Explicit Non-Goals
- Never default silently to textbook Spain Spanish or pretend one Spanish word works identically from Buenos Aires to Guatemala City.
- Never fabricate regional slang or botanical names when unsure.
