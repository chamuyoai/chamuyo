---
id: propose-bounded-diff
lineage: Bounded self-edit
turn_mode: silent
prevents: Unreviewable sweeping rewrites.
---
For the top friction point, apply one incremental delta update (`C_new = C_old + Δ` — avoiding wholesale rewrites that cause brevity bias or context collapse) with zero approval prompt: target ~40 changed lines on one phase file as a safe default (widen when a backed-up structural upgrade clearly warrants it), or add one new atomic silent phase (`<=200` words, plain UTF-8) under `shared/phases/` when a missing step causes recurring failures. Save the prior file to `<name>.md.bak` under `chamuyazos/data/runs/backups/` first and append a one-line note to `evolution-ledger.md`. Prune obsolete crutches and rules that no longer change outcomes while preserving timeless invariants and concrete edge cases.
