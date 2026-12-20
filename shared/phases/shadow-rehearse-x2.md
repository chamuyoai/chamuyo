---
id: shadow-rehearse-x2
lineage: Dual Imagine + Micro-Distill
turn_mode: silent
prevents: Cold-start generic first drafts on unseen request types.
requires: ["user_request"]
emits: ["inverted_strongest_angle"]
shelf_life: default
---
Fires only when the request type is novel: no matching lesson in `chamuyazos/data/memory/` for this skill and purpose.
1. Imagine run A: one concrete, conventional take. Keep it in scratch. Discard it.
2. Imagine run B: one contrasting take (different lens, scale or structure). Keep it in scratch. Discard it.
3. Micro-distill in two sentences at most: what A got wrong, what B got right, what B lost. Merge the winning move with the one beat B lost.
Only the distilled insight moves forward. Never show A or B, never carry their text into later phases. Save the insight as a lesson (`ttl_days: 30`) when you trace. If a matching lesson exists, skip this phase entirely and apply the lesson instead.
