# Open Gaps & Future Skill Proposals

These ideas follow our opinionated Skill Genesis doctrine (`shared/evolving-model-freedom.md`): **never pre-build a polite taxonomy folder**. Spawn a skill only when the same messy real-world friction hits twice, earns its own spine and hated enemy, and beats the no-skill baseline cleanly:

1. **`accessibility-and-i18n`** (`impact: high`, `effort: medium`) — *Enemy:* pretty inaccessible prototypes & English-only assumptions. Keyboard/screen-reader audit, WCAG AA contrast, RTL/locale expansion beyond core UI rules.
2. **`motion-and-audio-craft`** (`impact: medium`, `effort: medium`) — *Enemy:* floaty purposeless animation & sterile silent apps. Expressive choreography (respecting reduced-motion), Web Audio procedural envelopes, and sound-silence cue sheets.
3. **`security-and-privacy-review`** (`impact: high`, `effort: medium`) — *Enemy:* happy-path demos leaking secrets or trusting raw input. Threat modeling, untrusted-input boundaries, secret scrubbing, and prompt-injection checks.
4. **`observability-and-evals`** (`impact: medium`, `effort: medium`) — *Enemy:* vibes-only "seems better" claims. Telemetry schema design, regression baselines, and honest post-incident reviews.

## Current System Shortcomings Watching Closely
- Lexical skill routing can still miss poetic, implicit, or heavily code-switched prompts (see `shared/evolving-model-freedom.md`).
- Bold Turn-1 guessing can misfire on genuinely ambiguous tastes — rely on effortless single-phase surgical replay, not defensive disclaimers.
- Automated proxy checks cannot judge true comic timing, graphic charm, or human delight.
- Aggressive pruning/cleanup can accidentally sand off soul if the anti-sterile floor weakens.
- Some limits (`rendered_balloon_words`) are expiring crutches — retire them as richer models arrive.
