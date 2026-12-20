# Shared Contract — Visual Prompt & QA Core

**Layer Justification**: *Owns* lean stateless-safe visual prompting, single-pass renderability, post-wave visual QA, Gate A/B/C inspection, and the 3-attempt repair circuit breaker shared by `comic-pages` and `deslopify`. *Failure prevented*: meta-text/border leaks, baked page numbers, stateless continuity drift, unrenderable page overload, anatomy collapse, and synthetic gloss.

## Lean Stateless-Safe Visual Prompt Structure
Image generators render each page statelessly — keep prompts vivid, positive, and art-first (no pink-elephant negative-keyword dumps like `"no 8k, no masterpiece, no photorealistic"`):
1. **Material Physics, Figure-Ground Style Unity & Ratio**: Name the tactile physical medium, pigment/surface behavior, color clash, framing angle, and explicit `aspect_ratio` — and explicitly render **characters' own faces, silhouettes, and linework inside that tradition's graphic grammar** (never generic smooth cartoon figures pasted onto a textured background).
2. **Inline Stateless Anchors**: For **every visible character, prop, and fixed landmark on THIS page**, include a crisp inline visual lock (silhouette, hair/scar, current garment/prop state delta) — never assume the generator remembers Page 1.
3. **Expressive Spatial Geometry & Eye-Path**: Specify exact panel choreography, gutter behavior, reading direction, and any **art-is-story graphic shift** planned for this page (zero orphaned beats left only in prose notes!).
4. **Action, Causality & Light**: Expressive blocking, clear physical contact/trajectory, motivated light clash, and exact verbatim quoted text kept short and legible.
5. **Clean Edge Lock**: Keep it concise and positive: `"clean blank outer margins, unnumbered page, matte tactile print finish"`. **Never bake page numbers into generated art** — rely on PDF ordering or uniform post-render stamping.

## Mandatory Post-Wave Visual QA & Gate A / B / C Inspection
Run `post-wave-visual-qa` after every wave and regenerate **only** flagged pages:
- **Gate A — Craft, Anti-Slop & Composition**: `[AI_PLASTIC_LOOK]`, `[STATIC_GRID_BOREDOM]`, `[NEAR_DUPLICATE_EXTRAS]`, `[CROWD_MUSH]`, `[ASPECT_RATIO_DRIFT]`, `[SILENT_SANITIZATION]`, `[TIER1_UNRENDERABLE_COMPLEXITY_DEFECT]`.
- **Gate B — Continuity, Causality & Light**: `[LANDMARK_DRIFT]`, `[WEARABLE_COLOR_FLIP]`, `[GARMENT_CONTINUITY_DRIFT]`, `[BROKEN_GAG_CAUSALITY]`, `[ANATOMY_GRIP_DRIFT]`, 180-degree line breaks, missing safe zones.
- **Gate C — Text, Covers & Format**: `[META_TEXT_BORDER_LEAK]`, `[PAGE_NUM_LEAK]`, `[COVER_TITLE_MISMATCH]`, `[GIBBERISH_TEXT]`, `[STERILE_FONT_BALLOON]`, `[TIER1_GOOGLE_DOC_FORMAT_DEFECT]`.

## 3-Attempt Repair Circuit Breaker
1. **Surgical edit (with Keep Clause)**: *default* for isolated defects — escalate to rebuild if lighting or layout breaks.
2. **Fresh regen (prompt hardening)**: for Gate A/B/C defects, drift, or broken grips.
3. **Attempt 3 fallback**: simplify geometry (fewer panels/figures, bold hero scale, shorter quoted text). If still failing, halt and report.
