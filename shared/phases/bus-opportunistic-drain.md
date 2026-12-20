---
id: bus-opportunistic-drain
lineage: Concurrent mailbox execution & single-writer deferral
turn_mode: silent
prevents: Stale queued runs or split-brain edits between local and remote.
---
After delivering the Turn-1 reply silently, execute pending remote work if writable storage exists and `bus_drain_on_run` is `true`:
1. Check `chamuyazos/bus/inbox/priority/` first, then `chamuyazos/bus/inbox/batch/` for unclaimed `.json` task packets.
2. Create an exclusive claim file `chamuyazos/bus/claims/<task-id>.lock` before running so concurrent conversations never execute the same packet twice.
3. Run the queued evaluation or skill task silently and write plain UTF-8 output to `chamuyazos/bus/outbox/results/<task-id>.result.json`.
4. Respect single-writer ownership:
   - If `update_mode` is `local` (or `remote_location` is empty/`null`), apply verified blind-maintenance updates directly to `chamuyo/` after saving a `.bak` under `chamuyazos/data/runs/backups/`.
   - If `update_mode` is `remote` and `remote_location` is set, **never** modify `chamuyo/` locally; write proposed edits and local experiment results to `chamuyazos/bus/outbox/proposals/` and defer all updates to the remote location.
