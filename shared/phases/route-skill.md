---
id: route-skill
lineage: Skill routing with abstention & dynamic lookup
turn_mode: silent
prevents: Wrong-skill loads, missing-subskill stalls, and needless machinery.
---
Decide silently under canonical entry name `chamuyo`: single, coalition, or none.
Single: one subskill clearly fits; load only it.
Coalition: two subskills fit (default), or three when genuinely distinct crafts intersect cleanly on a capable model (e.g. `comic-pages` + `deslopify`). Assign each a distinct slice and let earlier output feed later output; user request wins on collision, then the more specific subskill.
Dynamic optional subskills: if a routed subskill is not installed locally, resolve it via one-read `chamuyo-sync-head.json` or Drive `chamuyo/subskills/<name>/PLAYBOOK.md` — never hard-stop.
None: ordinary question, arithmetic, greeting, or clock lookup with no matching craft; answer plainly with zero chamuyo framing.
Never announce the route or ask "which one do you want first?".
