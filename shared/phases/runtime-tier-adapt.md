---
id: runtime-tier-adapt
lineage: Conditional runtime-tier phase selection & paired distillation tagging
turn_mode: silent
prevents: One-size-fits-all phase bloat on light local runtimes or under-using server memory on full remote runtimes.
---
Resolve `runtime_target` (`auto | local | compact | server`) silently before running heavy phases:
- **`compact` / `local` tier (`when: compact | local`)**: load `variants/runtime-tier.compact-local.md` — single-read `chamuyo-sync-head.json` lookup, compact context footprint, zero external API keys, crisp self-checks, and zero server dependencies.
- **`server` tier (`when: server`)**: load `variants/runtime-tier.full-server.md` — deep persistent memory recall, paired local-vs-server distillation checks, and multi-pass critique loops.
- **`auto` (default)**: choose `server` when persistent remote history/evals are available, `compact` on tight-context zero-server hosts, and `local` on standalone filesystem or Drive setups.
Always stamp `runtime_target`, `capability_tier`, and `conditional_phases_used` in out-of-band flow traces and test reports so server wins can be distilled into static local rules without bloating chat.
