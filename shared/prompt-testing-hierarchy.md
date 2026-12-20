# Shared Contract — Prompt Testing Hierarchy & Standalone Idea Incubator

**Layer Justification**: *Owns* the 5-tier cost-aware testing ladder (`T0 -> T4`), the standalone phase/prompt formulation protocol, and the Idea & Iteration Library contract (`chamuyazos/data/ideas/idea-library.jsonl`). *Failure prevented*: burning expensive multi-page renders or deep critiques on raw ideas that fail cheap, repeatable micro-probes — or leaving promising phase ideas untested because full end-to-end runs feel too heavy.

## 1. The 5-Tier Prompt Testing Hierarchy (`T0 -> T4`)
Never run a Tier $N$ test on an idea that has not already graduated Tiers $0 \dots N-1$. Push 90% of exploration volume into **T0 and T1**, where repeating an idea 10–30 times costs nearly nothing.

| Tier | Name | Cost & Speed | Repeat Cadence | What It Tests | Graduation Gate |
| --- | --- | --- | --- | --- | --- |
| **T0** | **Deterministic Micro-Checks** | `$0` · `< 50 ms` | Every edit (`100x+`) | Format hygiene, word budgets (`<= 200w` phases), dead knobs, typed contracts, bass-tab fret math, chat-friction & prose-slop guards, renderability complexity caps, routing smoke. | `100%` Tier-1 clean (`0` leaks, `0` vetoes). |
| **T1** | **Cheap Text Micro-Probes** | Ultra-cheap · `1–5 s` | Repeated over the Idea Library (`10–30x`) | Isolated slice prompts (`<= 200` tokens out): *5-prompt zero-cloning style draw*, *80-word anti-sitcom story spine*, *6-term regional produce matrix*, *4-bar tab + pitch math*, *Turn-1 interruption trap*. | `pass^3 >= 0.70` (consistent, not lucky `pass@k`), zero example cloning, counter-balance intact. |
| **T2** | **Full Blueprint & Split Evaluation** | Low–Moderate · `10–30 s` | Per T1 graduate (`1–4x`) | Full Turn-1/Turn-2 deliverables evaluated across train/validation/test splits, multi-objective efficiency vs. craft trade-offs, and cross-skill phase interactions. | Strict non-regression + measurable lift over current incumbent. |
| **T3** | **Blind Swapped A/B Deep Critique** | Expensive · `30–90 s` | Champions only | Position-swapped (`A/B` and `B/A`) frozen-counterpart critique scoring atomic assertions + hunting for hidden logic flaws, tonal lock-in, and continuity contradictions. | Consistent debiased win in both orders (`0` position bias) + zero Tier-1 risks. |
| **T4** | **Heavy Multimodal Render Crucible** | Highest cost | T3 winners only | Real single-pass image generation, Lyria audio playback, and visual Gate A/B/C inspection (legible lettering, Figure-Ground Style Unity, prop continuity). | Clean single-pass render verified visually/audibly before codifying as default. |

## 2. Standalone Phase & Idea Formulation Protocol
Any contributor or chat agent can formulate and test a new phase idea standalone without heavy infrastructure:
1. **State the Failure Mode**: Name one concrete, recurring flaw seen in real outputs (e.g., *"characters look like stock cartoons pasted onto woodcut backgrounds"*).
2. **Write the Hypothesis (`<= 40` words)**: One crisp behavioral rule — positive mechanics first, zero pink-elephant negative dumps.
3. **Name the Counter-Balance Law**: Predict how your rule could *over-correct* and add a guardrail upfront (e.g., *pushing bold style must never break single-pass renderability or erase joy/comedy*).
4. **Design 3 Cheap T1 Micro-Probes**: Write 3 tiny `<= 2`-sentence stress prompts that isolate ONLY that behavior (including 1 adversarial/tonal-range probe) and run them repeatedly against the Idea Library.
5. **Decide Monotonically**:
   - **Graduate**: clears T0 + T1 (`pass^3 >= 0.70`) → promote to T2/T3 and wire into `shared/phases/<id>.md` (`<= 200w`, `turn_mode: silent`, typed `requires`/`emits`/`shelf_life`).
   - **Iterate at T1**: partial signal or counter-balance drift → sharpen wording and re-run T1 cheaply.
   - **Retire**: no lift or breaks an invariant → archive in `chamuyazos/data/memory/` so future runs never retry the same dead end.

## 3. Idea & Iteration Library (`chamuyazos/data/ideas/idea-library.jsonl`)
Store candidate phase ideas and reusable micro-probes as plain UTF-8 JSONL records with: `id`, `target_skill`, `phase_candidate`, `hypothesis`, `failure_mode_prevented`, `counter_balance`, `micro_probes[]`, `tier_status` (`T0|T1|T2|T3|T4|graduated|retired`), `runs`, `pass_pow_3`, and `last_learning`.

## 4. Codified Best Practices (From Empirical Runs)
- **Test cheap slices before full outputs**: A 5-prompt style-draw micro-probe exposes example-cloning in 5 seconds for 2% of the cost of rendering 4 full comic pages.
- **Measure `pass^k`, not `pass@k`**: A prompt idea that succeeds 1 out of 3 tries (`pass@3 = 0.70`, `pass^3 = 0.04`) is flaky noise; ship only ideas that hold reliably across repeated runs.
- **Separate deterministic vetoes from creative judgment**: Use T0/T1 scripts for hard math, hygiene, and complexity budgets; use T3 blind swapped critics for originality (regex keyword lists falsely penalize genuinely novel styles).
- **Never contaminate evals with top-of-file examples**: Put selection *principles* in playbooks and rotate across deep catalogs so T1 probes test true exploration, not example cloning.
- **Inspect at least one real T4 render before declaring victory**: Visual inspection catches real-world failure modes (e.g., Figure-Ground Style Split, missing prop transfers) invisible in text transcripts alone.
