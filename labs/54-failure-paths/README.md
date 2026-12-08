# 54. Trace the path after a control fails

Status: ready to try. Four independent fictional offline cases. No equipment changes or live failures are needed.

[Concept explanation](../../concepts/failure-modes.md) · [Paper game](../../resources/failure-path-game.md) · [Questions 31](../../practice-tests/failure-modes-31.md)

## Supplied policy and assumptions

The guest network may reach an approved web service. It may not reach the administrative service. Each row in [paths.csv](paths.csv) describes a separate design after the named fault. There are no unlisted alternate paths or additional blocking controls in this exercise.

“Passes” means the request reaches its named service in this model. “Blocked” means the request does not reach it. The records are exercise facts, not captured traffic from real equipment.

## Predict, then compare

Cover the last two CSV columns. Trace each post-failure path and predict the outcomes of the approved web request and prohibited administrative request.

1. Which case demonstrates an unfiltered fail-open bypass?
2. Which case blocks the affected path and loses the approved service too?
3. Which case transfers to a standby that still enforces policy?
4. Which case loses passive observation while the forwarding filter remains?
5. For C, explain why a successful web request alone would be incomplete evidence.
6. For D, name the capability lost even though both forwarding outcomes still match policy.

<details>
<summary>Worked answer</summary>

| Case | Interpretation | Approved web | Prohibited admin | Consequence |
|---|---|---|---|---|
| A | Fail-open through the stated bypass | Passes | Passes | Reachability remains but the required administrative block is lost |
| B | Fail-closed on the affected path | Blocked | Blocked | The prohibited request is stopped; approved service is unavailable on this path |
| C | Policy-enforcing failover | Passes | Blocked | Both supplied forwarding requirements are met |
| D | Loss of passive monitoring | Passes | Blocked | Forwarding policy remains; the failed sensor loses its observations |

For C, test an allowed request and a prohibited request, and confirm which component handled them. An allowed request alone cannot distinguish C from A. In D, the forwarding filter is still active; a passive sensor failure is not the same as failure of that inline filter.

</details>

## Change a fact

C's standby now has an outdated policy permitting administrative traffic. The path is still a failover path, but it no longer meets the supplied security requirement. Continuing service and successful policy enforcement are separate checks.

Next, add an independent application authorization control to A. The bypass still skips the primary network filter, but the supplied records no longer settle whether administrative access succeeds at the application. State what the new control actually enforces before changing your conclusion.

These are partial SY0-701 3.2 exercises. Record predictions and corrections in your [learning notes](../../study/hands-on-notes.md). No production readiness or actual fault-test result is claimed.
