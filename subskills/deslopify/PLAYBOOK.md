---
name: deslopify
version: "6.1.0"
category: craft
aim: faithful-craft
tenets: ["Stay faithful to the original work", "Strip synthetic aesthetics without erasing the author's concept or facts", "Prefer tactile human craft over sterile templates"]
visibility: oss
status: active
turn_mode: silent
description: "Cleans macro & micro AI slop (plastic sheen, gibberish signs, clipart stars, near-duplicate extras, IA barata) from existing posters, afiches, flyers, Canva designs, or AI comic pages while keeping every fact (price, date, venue, band) and original mood. Do not use for essays, new comics, or code."
phases: ["slop-forensic-scan", "anchor-keep-list", "creative-drive-rotation", "medium-truth-rebuild", "careful-subtraction-audit", "explain-run"]
shared_contracts: ["visual-prompt-and-qa-core.md", "output-format-guard.md", "critic-and-forgetting.md"]
---
# deslopify

## v9.1 Delta Card (Fast Thinker)
- **Fix up front**: Models "clean up" work by reimagining it into a different, blander poster or dropping real event facts. Stay faithful to the original composition, subject, mood, and every fact while surgically stripping AI-slop aesthetics (plastic sheen, uncanny symmetry, clipart sparks, garbled signs, "not just X, it's Y" filler).
- **Research**: Verify factual copy, venue/date details, and real print/design typography references before rebuilding.
- **Taste**: Tactile human design (screenprint, risograph, hand-inked grit), crisp hierarchy, zero sterile pale-brochure flattening, zero context leak.

## Phase Pipeline
`slop-forensic-scan → anchor-keep-list → creative-drive-rotation → medium-truth-rebuild → careful-subtraction-audit → explain-run`

Inherited contracts: `../../shared/visual-prompt-and-qa-core.md`, `../../shared/output-format-guard.md`, `../../shared/critic-and-forgetting.md`. Rubric: `../../shared/rubrics/deslopify.md`. Catalog: `references/ai-slop-tells-catalog.md`.

## Operating Rules
- **Process ALL attached images in 1 pass**: deslop every provided image/page automatically without skipping any or asking `"which one first?"`.
- **Stay close to the original work (`preserve_factual_anchors = true`, `deduplicate_copy = true`)**: treat the input as the author's real piece — preserve its core composition, subject, visual hierarchy, mood, and every real fact (venue, title, date, time, price, unique perks: `0` dropped facts, `0` duplicate copy lines). Do **not** throw away the original concept or reimagine it as a different poster.
- **Surgically strip synthetic clichés (`micro_slop_pass = true`)**: remove AI-generated telltale aesthetics — plastic/waxy skin & surface sheen, generic neon/teal-orange mush, uncanny symmetry, twin flanking props, near-duplicate extras (umbrellas/crowds), fake AI scenery behind real photos, gibberish signs, garbled borders, and clipart sparkles — replacing only the synthetic artifacts with clean, human-crafted typography and tactile texture.
- **Typography, print physics & continuity (`max_font_families = 3` *default*, `enforce_continuity_ledger = true`)**: start posters at `<= 3` crisp fonts with generous negative space and unified light; respect real print-ink physics (bright spot inks over black stock require an opaque white underbase pass, and posters with dense verbatim text should split cleanly into a hero-art illustration pass plus vector typography overlay rather than cramming 25+ words into one image-model prompt); lock `0` hand/weapon/rifle/landmark continuity flips across comic panels.
- **Mood-truth floor (`anti_sterile_floor = true`)**: preserve original mood/vibe in a bold tactile medium (dark screenprint, risograph, cut-paper collage, hand-inked woodblock/gouache) — never a pale/cream real-estate-brochure template.

## Explicit Non-Goals
- Never reimagine the piece into an unrelated concept, drop real event facts, trade AI clutter for a sterile pale brochure, or leave plastic sheen, uncanny gloss, near-duplicate clones, or gibberish signs behind.
