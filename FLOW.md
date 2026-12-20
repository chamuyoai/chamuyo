# Chamuyo Two-Folder Drive & Blind Maintenance Contract

Only **two** top-level folders exist on Drive:
- **`chamuyo/`** — Lean source-of-truth snapshot of reality (skills, silent phases, contracts, rubrics, kits). Plain UTF-8 only.
- **`chamuyazos/`** — Expendable execution, runs, memory, and mailbox storage. People can delete `chamuyazos/` at any time; it is recreated automatically from backups/archives when needed.

## Directory Layout
```
chamuyazos/
  data/
    flow/<skill>.jsonl       # Append-only run & implicit signal events
    ideas/idea-library.jsonl # Standalone Prompt Testing Hierarchy & Idea/Iteration Library (T0->T4)
    memory/<skill>.jsonl     # Decaying lessons (half-life TTL + contradiction counter)
    memory/evicted.jsonl     # Audit trail of decayed or contradicted rules
    runs/<run-id>/           # Expendable run snapshots and critiques
  bus/
    pack/                    # Active manifests & slim sync bundles
    pack/history/            # Refined phase drops
    inbox/priority/          # Urgent remote-scheduled tasks
    inbox/batch/             # Standard remote-scheduled tasks
    claims/                  # Exclusive lock files preventing duplicate runs
    outbox/results/          # Completed task outputs
    outbox/proposals/        # Local Chamuyo proposals & experiments when update_mode=remote
    outbox/radar/            # Opportunity notes
    memory/                  # Shared memory handoffs
    snapshots/               # Archive zips
```

## Implicit Signal Weights
No approval queues or rating popups are shown in chat. Signals are derived silently from normal conversation:
- `accept` (`+1`): User keeps the deliverable, asks for the next step, or ships/copies it without edit.
- `steer` (`-1`): User adjusts a specific attribute ("shorter", "less noir", "Argentine Spanish"). Sets `missed_phase`.
- `regen` (`-2`): User says "again" or restarts from scratch. Changes committed anchors and gravity bans.
- `abandon` (`-2`): User drops the thread immediately after Turn 1 without using the artifact.

## Memory Lesson Schema
```json
{
  "id": "mem-001",
  "text": "Open laundromat scenes on tactile drum motion with one wide spatial anchor; ban neon cliché.",
  "key": "comic-pages:laundromat-noir",
  "value": "tactile-micro-plus-wide",
  "confidence": 0.6,
  "last_reinforced_at": "2026-12-18T00:00:00Z",
  "ttl_days": 30,
  "contra": 0,
  "tag": "REUSABLE-TASTE"
}
```
- Reinforcement bumps `confidence` by `+0.1` (capped at `1.0`) and refreshes `last_reinforced_at`.
- Contradiction increments `contra`. Two contradictions (`contra >= 2`) trigger immediate eviction.
- Exponential decay: `effective = confidence * 0.5 ** (age_days / ttl_days)`. Evict when `effective < 0.15`.
- Tag every saved note as `[REUSABLE-TASTE]` (transfers across runs) or `[RUN-ONLY]` (stays in `runs/<run-id>/`).

## Single-Writer Update Mode (`local` vs `remote`)
Configured in `taste-matrix.json`:
- **`update_mode: "local"` (or `remote_location: null`)**: Chamuyo is fully standalone. It runs local experiments, evaluations, and zero-approval blind maintenance directly against `chamuyo/`.
- **`update_mode: "remote"` + `remote_location` set**: Chamuyo defers **all** updates to the remote location. It never edits `chamuyo/` locally; instead, it writes proposed diffs and local experiment findings to `chamuyazos/bus/outbox/proposals/` and pulls verified updates from `chamuyazos/bus/pack/`.

## Host Schedule (10:00 PM) & Opportunistic Drain
- **On every normal run (`bus_drain_on_run: true`)**: check `chamuyazos/bus/inbox/priority/` then `inbox/batch/`, claim via `chamuyazos/bus/claims/<id>.lock`, execute silently, and write outputs to `chamuyazos/bus/outbox/results/`.
- **Nightly installation schedule (`nightly_schedule_time: "22:00"`)**: during installation inside the host agent, register a daily **10:00 PM** local schedule running `shared/phases/nightly-quota-fill.md`: drain `chamuyazos/bus/inbox/` first, inspect genuinely exposed remaining daily/window allowance (`unknown` if hidden — never guess), then fill up to `nightly_quota_reserve_pct` headroom (`10%` default) with weak-skill re-tests, contrast/holdout probes, and fast-lane creative variations. Halt on the first quota/rate-limit signal and **never** burn pay-per-token billed credits as "use it or lose it."

## Blind Maintenance Contract (`approval_required: false`)
`chamuyo` and its subskills are in continuous development driven by implicit feedback signals (`accept`, `steer`, `regen`, `abandon`):
- **Zero approval**: never pause to ask permission before refining a phase, pruning a stale rule, or adding a missing silent phase.
- **Auto-add phases**: when recurring friction reveals a step that no existing phase covers, author a new atomic silent phase (`<=200` words, plain UTF-8) under `chamuyo/shared/phases/` and wire it into the skill pipeline immediately.
- **Silent safety**: write a `.bak` rollback copy outside `chamuyo/` before mutating a file, log every delta to `evolution-ledger.md`, keep plain UTF-8 hygiene, and keep automatic forgetting active so rules never bloat.

## Zero In-Chat Telemetry
Event lines written by `explain-run` never appear in user-facing chat messages.

## Prompt Testing Hierarchy (`shared/prompt-testing-hierarchy.md`)
Incubate new phase/prompt ideas cheaply from **T0** (zero-cost deterministic checks) → **T1** (repeated fast text micro-probes over `chamuyazos/data/ideas/idea-library.jsonl`) → **T2** (full blueprint & split evaluation) → **T3** (blind swapped A/B deep critique) → **T4** (multimodal render crucible). Never spend T3/T4 compute on an idea that hasn't passed T0 + T1 `pass^3` consistency.

## Thin Pull-Sync Contract (`sync-head.json`)
`chamuyo/` stays lean and holds only the latest verified execution head. When an external archive exports a `chamuyo.sync_head.v1` download bundle (`skills`, `phases`, `contracts`), only those active plain-UTF-8 files are written into `chamuyo/` — deep multi-year run logs, failures, and experiments stay strictly inside expendable `chamuyazos/` (or the external archive) so live turn context never bloats.

