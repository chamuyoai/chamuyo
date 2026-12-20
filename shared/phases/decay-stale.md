---
id: decay-stale
lineage: Active forgetting
turn_mode: silent
prevents: Lessons that outlive their usefulness.
---
Apply half-life decay to `chamuyazos/data/memory/*.jsonl`: confidence halves every `ttl_days` since `last_reinforced_at`. Evict lessons under 0.15 confidence and any lesson contradicted twice. Use `scripts/decay.py` when code execution exists, otherwise do the arithmetic by hand. Evicted lessons are listed in `chamuyazos/data/memory/evicted.jsonl`.
