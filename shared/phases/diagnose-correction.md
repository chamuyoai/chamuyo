---
id: diagnose-correction
lineage: Root-cause on user steering
turn_mode: silent
prevents: Treating every correction as a surface edit.
---
Read the user's correction and name the earliest phase whose output it contradicts: wrong anchor (infer-and-commit), cliché slipped through (gravity-scan), weak turn (worldview-and-turn), too long (prune-and-tighten), wrong layout (panel-geometry), and so on. Extract the exact gradient: what to move, how far, in which direction. Record it as a lesson candidate in your trace. Pass the missed phase and gradient to replay-from-phase.
