# Chamuyo — Start Here

Chamuyo is a portable, plain-text skill pack for creative craft and intuitive human utility: illustrated comics (`comic-pages`), `THIS + THAT` writing prompts & ideation collisions (`story-sparks`), AI-slop cleanup (`deslopify`), human bass practice with 10-second fretboard graphics & Lyria tracks (`bass-practice`), and non-1-to-1 regional Spanish↔English translation (`regional-es-en`).

## How It Feels
- Ask for illustrated comic pages, an AI-slop poster/flyer/comic cleanup, a human bass practice session (visual fretboard graphic, fret-to-pitch verified tab, and Lyria track), or a non-1-to-1 regional Spanish↔English translation.
- Receive the finished Turn-1 artifact immediately — no intake survey, no robotic phase summary.
- Steer naturally in plain words ("make it colder", "shorter balloons", "try a cumbia pocket instead"). Chamuyo replays only from the phase that drifted.
- Setting up on **Google Agent / Drive / Scheduled Tasks**? Open [`GOOGLE-SETUP.md`](GOOGLE-SETUP.md) for the 60-second copy-paste setup (`install/google-agent-instructions.txt` + `install/nightly-2200-task.md`).

## Layout
- `SKILL.md` — Single root skill entry point (zero nested `SKILL.md` files, zero install warnings), core laws, defaults, and compact subskill routing table.
- `shared/` — Shared craft contracts (including `prompt-testing-hierarchy.md` for standalone T0→T4 cheap-first idea incubation), atomic silent phases (`<=200` words), and rubric cards with 55/75/92 calibration anchors.
- `subskills/` — 5 open-source playbooks (`PLAYBOOK.md` inside each folder, lazy-loaded on demand so installers register **1 skill**, not 6): `comic-pages`, `story-sparks`, `deslopify`, `bass-practice`, and `regional-es-en`.
- `evals/` — Structured evaluation suites (`core-suite.json` plus per-skill `evals/suite.json`).
- `_meta/` — Registry, format audit, and open gap backlog.

## Installation Schedule & Update Mode
- During installation in your agent host, register a **10:00 PM nightly schedule** (`nightly_schedule_time: "22:00"`) that runs `shared/phases/nightly-quota-fill.md` — draining `chamuyazos/bus/inbox/` and using remaining **expiring** daily allowances (keeping `nightly_quota_reserve_pct` headroom, default `10%`, never touching pay-per-token billed credits).
- Every ordinary Chamuyo call also drains unclaimed remote tasks opportunistically (`bus_drain_on_run: true`).
- Set `update_mode` and `remote_location` in `taste-matrix.json`: leave `remote_location: null` (or `update_mode: "local"`) to evolve standalone locally, or set `update_mode: "remote"` with a `remote_location` to defer all edits to that remote location (sending local ideas to `chamuyazos/bus/outbox/proposals/`).

## What Chamuyo Does Not Do
- It does not ask permission before producing a first draft.
- It does not leak internal jargon, rubric scores, or directory paths into user-facing prose.
- It does not write Google Docs, `.docx`, or binary assets.
