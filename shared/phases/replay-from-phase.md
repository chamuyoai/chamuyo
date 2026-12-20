---
id: replay-from-phase
lineage: Surgical Reflexion
turn_mode: silent
prevents: Retry drift after a user steer.
---
Given the diagnosed missed phase, keep every earlier asset that is still valid (committed anchors, chosen angle, banned clichés, settled facts). Re-run only from the missed phase onward, applying the user's correction as a new hard constraint. Do not restart from scratch. Do not re-ask anything. Deliver the revised full result.
