# Recovery-site selection game

Pick a candidate, defend it with measurements, then change the business requirement. Play alone or with a partner using the supplied fictional records.

[Candidate table and CSV](../labs/53-recovery-site-selection/README.md) · [Readiness concepts](../concepts/recovery-sites.md)

## Set up the board

Make five site cards labeled A through E using the candidate table. Give each card four fields: readiness label, recovery minutes, data age at disruption, and tested concurrent users. Draw three columns labeled “time,” “data,” and “capacity.”

Readiness labels describe the site's preparation. Put each card through the three constraint checks before calling it eligible.

## Play four rounds

| Round | Time limit | Maximum data age | Minimum tested users |
|---|---|---|---|
| 1: standard recovery | 90 minutes | 15 minutes | 100 |
| 2: urgent recovery | 30 minutes | 15 minutes | 100 |
| 3: older recovery point accepted | 90 minutes | 60 minutes | 100 |
| 4: more users required | 90 minutes | 15 minutes | 130 |

List every qualifying card. “None” is a valid answer. For an ineligible card, name the failed constraint. A partner can reveal the next row only after you explain your current decision.

Award one point per correctly classified card per round, out of 20 across four rounds. Award the point only when the reason matches the measurements. The game score measures decisions in these invented cases; it does not predict an exam result.

<details>
<summary>Round key</summary>

1. A and D qualify.
2. None qualify.
3. A, B, and D qualify.
4. None qualify.

The [exercise key](../labs/53-recovery-site-selection/README.md) explains the individual constraints. D's exact boundary values qualify in rounds 1 and 3 because the limits include equality.

</details>

## Add a dependency card

After round 1, reveal: “D's restoration credential is unavailable, and the original test used that credential.” D's old 90-minute result no longer demonstrates that today's recovery can finish in 90 minutes. Mark it as requiring reassessment rather than inventing a new duration.

Now reveal: “A and the primary site share the only upstream connection required by users.” Ask which failure the original exercise tested and whether the shared connection was included. The readiness label alone cannot answer that.

## Pair it with an optional data center game

Use a second sketch as an alternate facility while playing a [Steam data center game](steam-data-center-games.md). Mark the components you would need to reproduce, then use the supplied cards to discuss recovery requirements.

The numeric recovery results come from this fictional card set. They are not measurements of gameplay. The activity does not claim a Steam title simulates alternate-site activation, data restoration, or these workload tests.

For a software-based alternative, use the free [local rack power challenge](../tools/rack-power/README.md). For review, try [six recovery-site questions](../practice-tests/recovery-sites-30.md) and [three Anki cards](../anki/recovery-sites.txt).

The partial exam connection is SY0-701 3.4. You can complete every round without software or a purchase.
