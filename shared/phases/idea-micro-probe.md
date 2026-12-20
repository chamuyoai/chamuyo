---
id: idea-micro-probe
lineage: Standalone cheap-first phase & prompt incubator
turn_mode: silent
prevents: Shipping untested phase rules or burning heavy renders on flaky ideas that fail cheap micro-probes.
requires: ["candidate_idea_or_friction"]
emits: ["graduated_phase_hypothesis", "t1_micro_probe_verdict"]
shelf_life: timeless
---
Before wiring a new rule or phase into a playbook, incubate it cheaply using `shared/prompt-testing-hierarchy.md`:
1. **Formulate**: Name the exact observed failure mode, write a `<= 40`-word positive rule, and declare one **Counter-Balance Law** preventing over-correction (e.g., bold style without losing readability; anti-cliché without killing joy).
2. **Probe Cheaply (T0 → T1)**: Run `3` tiny isolated micro-prompts (`<= 200` tokens each, including `1` contrasting tonal or adversarial case) rather than full heavy renders. Check `pass^3` consistency and zero example cloning.
3. **Decide**: Graduate to T2/T3 only if all T0 hygiene gates and T1 probes pass cleanly; otherwise sharpen at T1 or log to `chamuyazos/data/ideas/idea-library.jsonl` as retired negative memory.
