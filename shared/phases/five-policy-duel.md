---
id: five-policy-duel
lineage: Policy Balance & Director Gates
turn_mode: silent
prevents: Broken games where doing nothing or spamming one button wins.
---
Stress-test any game rule or build conceptually across five distinct player policies:
1. **Idle** (zero input until timeout)
2. **Cheapest Repeat** (spam the lowest-cost action every tick)
3. **Greedy** (always grab nearest reward)
4. **Intended Novice** (follows obvious visual affordances)
5. **Informed Expert** (exploits timing, combos, and risk-reward)
If Idle or Cheapest Repeat beats Intended Novice, or Expert has zero counterfactual edge, repair the rule before emitting. Grade Director Gates (`CD/TD/AD/PR/QL`) honestly: `REJECT > CONCERNS > NOT ASSESSED > APPROVE`. Never fabricate playtest results.
