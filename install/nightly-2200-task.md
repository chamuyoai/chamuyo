# Chamuyo Nightly 10:00 PM Task Checklist (`v6.1.0`)

Executed autonomously around `22:00` (~15-minute window). Stay low-risk, append-only plain UTF-8 `.json`/`.jsonl` only, and silent when nothing needs attention.

## 1. Read Config & Update Mode
Read `chamuyo/taste-matrix.json` (or `chamuyazos/bus/chamuyo-sync-head.json`):
- `update_mode` (`local` vs `remote`), `remote_location`, and `runtime_target` (`auto | local | compact | server`)
- `nightly_quota_strategy` (`off | conservative | use-it-or-lose-it`), `nightly_quota_reserve_pct` (default `10`), `nightly_quota_probe_mode` (`inspect-then-stop-on-limit`)

## 2. Drain Queued Work First (With Safe Fallback)
1. Check `chamuyazos/bus/inbox/priority/` then `chamuyazos/bus/inbox/batch/` for unclaimed `.json` packets.
2. For each packet, write an exclusive lock `chamuyazos/bus/claims/<task-id>.lock`, execute once, and save plain UTF-8 JSON to `chamuyazos/bus/outbox/results/<task-id>.result.json` stamped with `runtime_target`, `capability_tier`, and `conditional_phases_used`.
3. **Fallback if empty or inaccessible:** do NOT fail. Scan recent `steer`/`regen` signals in `chamuyazos/data/flow/`. If nothing is queued and no subskill meets threshold, emit one concise line: `All clear — nothing queued for tonight.` and stop.

## 3. Paired Local vs. Server Co-Testing & Distillation Pass
Run 1–2 real shared prompts side-by-side across `local`/`compact` (plain skill + Drive files) and `server` (persistent history/evals when available):
- Score both outputs on the same rubric and stamp `runtime_target`, `capability_tier`, and `conditional_phases_used` (`runtime-tier.compact-local` vs `runtime-tier.full-server`).
- Record specifically *why* the server run pulled ahead (stronger memory recall, tighter guardrails, fewer retries).
- Compress recurring server wins into 1–3 concise static lines proposed for `PLAYBOOK.md` or `taste-matrix.json` so zero-server local runs steadily close the gap.

## 4. Optional Expiring-Quota Fill (`use-it-or-lose-it`)
Only when `nightly_quota_strategy` is `"use-it-or-lose-it"`:
- Inspect **only** remaining daily/window allowance counters the host genuinely exposes; record `remaining_quota: "unknown"` when unavailable — **never guess** and **never** spend pay-per-token billed credits.
- Stop before consuming `nightly_quota_reserve_pct` (default `10%`), and halt immediately on the first limit signal (zero retry storms).
- High-value order: (a) re-test weak subskills from recent `steer`/`regen` logs; (b) run paired no-skill vs. subskill checks & unseen routing probes; (c) once weekly (or after 20+ signals), run `shared/phases/holistic-ecosystem-review.md`; (d) explore fresh creative-drive variations.

## 5. Safe Append-Only Output & Single-Writer Guard
- Save a concise plain JSON summary `{date, runtime_target, conditional_phases_used, runs_completed, distillation_notes, remaining_before, remaining_after, stop_reason, signals_seen}` to `chamuyazos/data/runs/nightly-latest.json`.
- If `update_mode` is `"remote"` and `remote_location` is set, write proposed diffs as `.json` envelopes to `chamuyazos/bus/outbox/proposals/` and do **not** edit `chamuyo/`.
- Never send external emails, never delete `chamuyo/`, and never create Google Docs or `.docx` files.
