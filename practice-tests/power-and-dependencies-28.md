# Power and dependencies 28

Six original questions for partial SY0-701 3.4 review. Try the [rack challenge](../tools/rack-power/README.md) or [paper exercise](../labs/51-power-failure/README.md) first. This is a focused drill, not a weighted mock exam or a readiness prediction.

## Questions

1. Two independent feeds each have 1,000 W usable capacity. Dual-fed devices total 1,200 W and share equally normally. All transfer their full demand to the surviving feed. What happens after A fails?

   A. B supplies 600 W because normal sharing continues.
   B. B supplies 1,200 W, exceeding its limit.
   C. B supplies 1,000 W and every device still gets its full demand.
   D. No demand reaches B because A failed.

2. Each feed powers a separate 400 W web branch. A 400 W database shares equally across both feeds and transfers instantly. The service needs one branch and the database. What demand must B supply after A fails?

   A. 200 W
   B. 400 W
   C. 600 W
   D. 800 W

3. Both switches use A. Both web servers use B. The database uses both. Feed A fails; B remains within capacity. Why is the service unavailable under the exercise rules?

   A. No complete switch/web branch remains powered.
   B. Every dual-fed database must stop after one feed fails.
   C. Losing A doubles the capacity of B.
   D. The failure proves the database was deleted.

4. A simulated layout passes normal operation and independent A/B failure tests. Someone discovers both feeds share an upstream supply. What is the supported conclusion?

   A. The tests prove all upstream failures are covered.
   B. Independent feeds can never share a dependency.
   C. A shared upstream loss is an additional failure to assess.
   D. A second connector removes the upstream dependency.

5. A team needs to bridge a short primary-power interruption while starting longer-term backup power. Which control most directly fits that immediate need?

   A. A retention schedule
   B. A UPS sized and validated for the required transition
   C. A new data classification label
   D. An inventory entry stating a generator exists

6. A layout keeps its only database powered after either feed fails. What risk remains outside that result?

   A. Every failed feed must corrupt data.
   B. A powered database always has a tested restore.
   C. Two feeds create a second database automatically.
   D. The single database can still fail internally.

<details>
<summary>Answers and reasoning</summary>

1. **B.** Full demand becomes 1,200 W on B. A assumes a failed feed still shares demand. C assumes the limit satisfies demand above it. D ignores the surviving feed.
2. **D.** B supplies its 400 W branch plus the full 400 W database. A counts half the database only; B omits the database; C retains the normal half-share.
3. **A.** Both switches are unpowered, so neither branch is complete. B invents a failure of the still-powered database. C confuses demand and capacity. D makes an unsupported data-loss claim.
4. **C.** The new evidence exposes a shared failure outside the test assumptions. A overstates the tests. B denies the supplied evidence. D treats connector count as proof of independent supply.
5. **B.** The requested outcome is continuity during the transition. A and C address different needs. D records an asset without demonstrating a working transition.
6. **D.** Feed resilience does not duplicate the database service. A invents corruption. B assumes restore evidence from power status. C confuses redundant supply with service redundancy.

</details>

Give one point per correct answer, out of six. For every error or correct guess, name the deciding condition and explain why the nearest alternative fails. Change a capacity or dependency and calculate again before repeating the same set.

[Concept and sources](../concepts/shared-power.md) · [Anki cards](../anki/power-and-dependencies.txt) · [Practice directory](README.md)
