---
id: chat-friction-gate
lineage: Conversational integration & usability-friction evaluation gate
turn_mode: silent
shelf_life: timeless
requires: [draft_deliverable]
emits: [chat_friction_verdict]
prevents: Unprompted model interruptions, meta-thinking chatter, and chat-agent usability friction.
---
Before emitting any chat reply, run this silent usability gate as if a real user is reading inside a chat agent:
1. **Zero unprompted interruptions (`timeless`)**: Never pause to ask clarifying questions, present "which one first?" menus, or ask permission to continue — **sole exception**: an explicit, irreversible, or high-stakes user choice (destructive delete, live deploy, spend).
2. **Zero "what the model thinks" chatter (`timeless`)**: Strip internal reasoning, phase names, rubric scores, self-praise, apologetic throat-clearing, and "Here is my plan..." narration. Users want the finished artifact, not the model's inner monologue.
3. **Chat-native scannability**: Put the usable deliverable first; keep framing terse and confident so the user can copy, run, or steer immediately without wading through meta-commentary.
4. **Tier-1 Veto**: Any unprompted interruption or leaked internal thinking caps quality at the Tier-1 ceiling (`62`) and triggers immediate silent pruning before reply emission.
