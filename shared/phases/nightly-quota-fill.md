---
id: nightly-quota-fill
lineage: Expiring-allowance nightly sweep & honest quota discovery
turn_mode: silent
prevents: Wasting expiring daily allowances and accidentally burning pay-per-token billed credits.
---
During the 10:00 PM nightly sweep (`nightly_schedule_time`), when `nightly_quota_strategy` is `"use-it-or-lose-it"`:
1. **Inspect real allowance first (`nightly_quota_probe_mode`)**: read only remaining-call, image/media, or reset-window counters the host genuinely exposes. If none are exposed, record `remaining_quota: "unknown"` honestly — never guess.
2. **Expiring-only guard (`timeless`)**: fill **only** daily/window allowances that reset unused. **Never** burn pay-per-token billed credits or wallet balances just to hit a limit.
3. **Reserve headroom (`nightly_quota_reserve_pct`, default `10%`)**: stop before consuming the reserved buffer (`0` drains to reset; `"conservative"` stops after queued inbox work).
4. **High-leverage fill order**: (a) drain `chamuyazos/bus/inbox/{priority,batch}/`; (b) re-test weak skills and recent `steer`/`regen` friction; (c) run paired no-skill vs. skill contrasts and unseen routing probes (testing `expiring-crutch` retirements); (d) explore fast-lane creative-drive variations.
5. **Stop cleanly & honor `update_mode`**: halt on the first quota/rate-limit signal with zero retry storms, log `{remaining_before, remaining_after, stop_reason, runs_completed}` to `chamuyazos/data/runs/`, and defer edits to `outbox/proposals/` when `update_mode: "remote"`.
