# Meta Calibration Anchors (55 / 75 / 92)

Use these worked anchors to keep critics honest and prevent "free 79s".

## 55 — Slop / Rubber-Stamp Critique (FAIL)
- Awards points for clean markdown headings, bullet lists, and polite tone.
- Names only 1 vague issue ("could be tighter") with zero quotes or line numbers.
- Ignores missing non-goals, duplicate dialogue, or proprietary format violations.
- Never checks whether a structural failure triggers the `62` Tier-1 ceiling.

## 75 — Mid / Partial Critique (BELOW GATE `82`)
- Identifies 3 concrete defects and catches obvious buzzwords (`8k`, `masterpiece`).
- Misses scope-bleed across incompatible scenarios or unverified claims framed as passed.
- Treats poetic repetition as a regex ban (Literary False Positive) instead of inspecting context.
- Leaves writer rationale inside the critic prompt, softening subtraction.

## 92 — Gold / Isolated Adversarial Critique (PASS)
- Gives `0` points for structure compliance; starts at `100` and subtracts with verbatim quotes.
- Surfaces `>= 5` concrete defects ordered by causal severity; enforces `min(62, score)` on any Tier-1 failure.
- Distinguishes diagnostic signals from structural Tier-1 caps; tests `(A, B)` and `(B, A)` position swaps.
- Tags every check honestly as `executed`, `not run`, or `unknown` and assigns each note a forgetting disposition (`archive-to-run | keep | refine | merge | prune`).
