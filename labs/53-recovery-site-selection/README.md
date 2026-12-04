# 53. Choose a recovery site using the actual requirements

Status: ready to try. This is a fictional offline comparison, not a live failover test.

[Concept explanation](../../concepts/recovery-sites.md) · [Game rounds](../../resources/recovery-site-game.md) · [Questions 30](../../practice-tests/recovery-sites-30.md)

## Supplied conditions

Use [sites.csv](sites.csv). The five candidates have different readiness and measured results from fictional exercises. Values are deliberately simplified and are not typical recovery times for every hot, warm, or cold site.

The business requires:

| Check | Requirement | Passing boundary |
|---|---|---|
| Recovery time objective (RTO) | Validated service within 90 minutes of disruption | Recovery minutes <= 90 |
| Recovery point objective (RPO) | Usable point no more than 15 minutes before disruption | Data age minutes <= 15 |
| Workload capacity | At least 100 concurrent users | Tested users >= 100 |

Recovery minutes include the entire interval from disruption through detection, decision, activation, data work, access changes, and successful service validation. Data age is measured backward from disruption to the usable recovery point, not backward from the end of recovery. User-capacity results assume the same specified workload on every candidate.

For this exercise, all other necessary conditions are assumed satisfied. In an actual assessment, verify those conditions rather than assuming them.

## Build your decision table

For each site, mark the time, data, and capacity checks separately. List every site meeting all three. If several qualify, the supplied evidence does not establish which is cheapest or best overall.

| Site | Recovery minutes | Data age minutes | Tested users | Your decision |
|---|---|---|---|---|
| A: hot | 40 | 10 | 120 | Decide before opening the key |
| B: hot | 20 | 60 | 120 | Decide before opening the key |
| C: warm | 70 | 10 | 60 | Decide before opening the key |
| D: warm | 90 | 15 | 100 | Decide before opening the key |
| E: cold | 480 | 5 | 120 | Decide before opening the key |

<details>
<summary>Worked decision table</summary>

| Site | Time | Data | Capacity | Result |
|---|---|---|---|---|
| A | Pass | Pass | Pass | Qualifies under the supplied conditions |
| B | Pass | Fail: 60 > 15 | Pass | Does not qualify |
| C | Pass | Pass | Fail: 60 < 100 | Does not qualify |
| D | Pass: 90 = 90 | Pass: 15 = 15 | Pass: 100 = 100 | Qualifies at each boundary |
| E | Fail: 480 > 90 | Pass | Pass | Does not qualify |

A and D qualify. B is faster but has older usable data. C meets both recovery objectives but lacks the required tested capacity. D passes because each stated limit includes equality. No cost figures are supplied, so a price-based choice is unsupported.

</details>

## Change one requirement

1. Keep the original data and capacity requirements but reduce RTO to 30 minutes. Which sites qualify?
2. Return RTO to 90 minutes and allow data age up to 60 minutes. Which sites qualify?
3. Return to the original time and data limits but require 130 concurrent users. Which sites qualify?

<details>
<summary>Changed-requirement answers</summary>

1. None. B meets the new time limit but still fails data age.
2. A, B, and D. C still fails capacity; E still fails recovery time.
3. None. C has insufficient capacity; A, B, D, and E each fail at least one requirement.

</details>

## Explain the limit of your result

The warm-site label did not prevent D from qualifying in this fictional test. The hot-site label did not make B's usable data current. Recheck evidence when requirements or dependencies change.

Record the assumptions and missed constraint in your [learning notes](../../study/hands-on-notes.md). This activity supports partial SY0-701 3.4 study; it does not establish complete objective coverage.
