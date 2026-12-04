# Recovery sites 30

Six original questions for partial SY0-701 3.4 practice. Attempt the [site-selection game](../resources/recovery-site-game.md) first. This targeted set is not a full weighted mock exam.

## Questions

1. Which description most closely matches a cold site?

   A. A second fully operational application environment with current production software
   B. A facility with space and environmental support where equipment and connectivity still need to be established
   C. Any site with a temperature sensor
   D. A backup file stored on a laptop

2. An alternate location has computing and communications equipment installed, but production software and data still need preparation before users can work. Which label best fits?

   A. A guaranteed zero-downtime site
   B. A cold site solely because work remains
   C. A warm site
   D. An immutable backup

3. A service requires recovery within 90 minutes, data age at disruption no greater than 15 minutes, and capacity for 100 concurrent users. Candidate B has 20-minute recovery, 60-minute data age, and capacity for 120 users. Which requirement fails?

   A. Recovery time
   B. User capacity
   C. None, because it is a hot site
   D. Recovery point

4. Under the same requirements, D has 90-minute recovery, 15-minute data age, and capacity for 100 users. How should it be classified under these supplied conditions?

   A. It qualifies because each requirement includes equality.
   B. It fails because equal values always fail an objective.
   C. It fails solely because its label is warm.
   D. It qualifies only if its capacity is added to another site's.

5. A disruption begins at 10:00. The usable recovered point is 09:50 and validated service returns at 10:40. What are the data age at disruption and the recovery duration?

   A. 50 minutes and 40 minutes
   B. 10 minutes and 40 minutes
   C. 40 minutes and 10 minutes
   D. 10 minutes and 50 minutes

6. Two candidates satisfy all three measured requirements. No cost data is supplied. Which conclusion is supported?

   A. The hot site is always the cheapest.
   B. The warm site is always the cheapest.
   C. Both qualify under the stated checks; more evidence is needed for a cost-based choice.
   D. Their passing results establish independence from every shared dependency.

<details>
<summary>Answers and reasoning</summary>

1. **B.** Basic facility support without the necessary deployed equipment fits the cold-site distinction. A is closer to hot readiness. C confuses physical temperature with readiness. D is a data copy, not an alternate processing facility.
2. **C.** Installed equipment with production preparation remaining fits warm readiness. A invents a guarantee. B ignores the installed equipment. D describes a storage property.
3. **D.** The usable point is 60 minutes older than disruption, exceeding the 15-minute data limit. A and B meet their limits. C treats a label as proof that every measurement passes.
4. **A.** Ninety is within 90, 15 is no greater than 15, and 100 is at least 100. B changes the stated boundaries. C substitutes a label for evidence. D invents an allowed pooling rule.
5. **B.** The usable point is 10 minutes before disruption; service returns 40 minutes after disruption. A adds unlike intervals for the data-age check. C swaps the quantities. D includes the pre-disruption gap in recovery duration.
6. **C.** Both satisfy the supplied constraints, but no price comparison is supported. A and B invent costs. D overstates the scope of the tests.

</details>

Score one point per correct answer, out of six. For an error or correct guess, write the requirement you missed. Then change a time, data, or capacity limit and decide again.

[Concept explanation and sources](../concepts/recovery-sites.md) · [Candidate records](../labs/53-recovery-site-selection/README.md) · [Practice directory](README.md)
