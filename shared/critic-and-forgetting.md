# Shared Contract — Critic Physics, Eval Traps & Smart Forgetting

**Layer Justification**: *Owns* inverted subtraction scoring, trap defenses, and active memory forgetting. *Failure prevented*: rubric inflation ("free 79s"), Goodhart gaming, literary false positives, and endless prompt bloat.

## Scoring Physics ("No Free 79s")
- **Structure compliance = `0` points**. Clean markdown, headings, and checklists earn nothing.
- Start at `100` and subtract concrete, quoted or line-located flaws.
- First drafts must surface at least `min_defect_quota` (`5`) real flaws or prove absence against calibration anchors.
- **Advancement threshold**: `>= 82` with `0` Tier-1 defects.
- **Hard Tier-1 ceiling**: `min(62, score)` whenever any structural, causal, format (`TIER1_GOOGLE_DOC_FORMAT_DEFECT`), Noun-Swap, or integrity failure fires.
- Tier-2 deductions subtract `5–8` points each.
- Every claim of verification must be marked `executed`, `not run`, or `unknown`. Never claim unrun checks passed.

## Diagnostic Signals vs. Hard Tier-1 Ceilings
- **Hard Tier-1 caps** are reserved for structural integrity defects: wrong format, broken causality, missing domino assumption, uniform cadence collapse, zero physical failure state when kinetics matter, strawmanning, uncited slop claims, Noun-Swap failure, or explicit user-locked syntax bans (e.g., `8k`/`masterpiece` in visual prompts, `—` in rendered Spanish comic balloons).
- **Diagnostic signals** (`"tapestry"`, `"suddenly"`, `"and then"`, `"quietly"`) are inspected in context — never auto-banned globally.

## Five Evaluation Traps
1. **Goodhart Slop**: Gaming keyword bans with awkward thesaurus swaps while staying generic.
2. **Paraphrase Clone**: Cosmetic rewrites that repeat the same structural flaw.
3. **Literary False Positive**: Penalizing intentional poetic/idiomatic craft via blind regex.
4. **Position-Swap Flip**: Judge flips winner when `(A, B)` is swapped to `(B, A)`. Discard as unstable (`TIE_INCONSISTENT_DISCARD`).
5. **Scope-Bleed Mutation**: Forcing one genre's signature rule (e.g., 8:1 noir contrast) onto an incompatible genre (e.g., kids daylight).

## Isolated Critic Packet
Pass ONLY: raw deliverable + rubric card + locked invariants + calibration anchors. Never pass writer rationale, prior scores, or chat flattery.

## Smart Active Forgetting
- Qualitative dispositions: `keep | refine | merge | prune | archive-to-run` (default: `archive-to-run`).
- Quantitative half-life decay: `effective = confidence * 0.5 ** (age_days / ttl_days)`. Tactical TTL `30d`, taste TTL `90d`.
- Evict immediately on `effective < 0.15` or `contra >= 2` (two contradicting signals supersede the older rule silently).
- Retire any scaffolding phase whose leave-one-out lift CI spans zero over repeated runs.
- Apply refinements, prunings, and new atomic silent phases (`<=200` words) via zero-approval blind maintenance (`approval_required: false`) once friction thresholds clear, keeping rollback snapshots outside `chamuyo/`.
