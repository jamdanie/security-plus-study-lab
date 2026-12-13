# Be the access-policy engine

Use request cards to practice authorization decisions. Play solo or with a partner, without software or a paid account.

[Eight requests and answer key](../labs/55-access-policy/README.md) · [CSV](../labs/55-access-policy/requests.csv) · [Concept explanation](../concepts/access-policy-decisions.md)

## Play in a terminal

The [offline feedback tool](../tools/access-policy/README.md) uses these same requests. Quiz mode accepts your prediction before showing reasons and a review list. Change a copy of the CSV to replay with a different rack or action. The tool does not save progress.

## Build the board

Draw five gates: role, device, rack, action, and time. Put the required condition under each gate using the worksheet policy. Make one token for each request A through H.

All five gates must pass. A failed or unknown required value stops the request under this fictional policy. A successful sign-in happens before this board and does not skip any gate.

## Play two rounds

In round 1, move each request through the gates. Say allow or deny and identify the deciding evidence. Award one point for the decision and one for its explanation, up to 16 points.

In round 2, change only the requested rack on C to R2. Then change only the action on A to write. Re-evaluate each request; do not reuse its earlier allow result. Award two points per changed request, up to four additional points.

The total is 20 game points, not a prediction of an exam score. A partner can read the request while you act as the evaluator. When playing alone, cover the worked key until you record each decision.

<details>
<summary>Round key</summary>

Round 1 allows A and C. B fails the time boundary, D has unknown device status, E requests write, F requests the wrong rack, G has the wrong role, and H is too early.

Round 2 denies both changed requests: C has a rack mismatch and A requests an unauthorized action.

</details>

## Add an attribute-source discussion

Your partner says, “I typed managed into my request.” Does that establish the device condition? Explain who should supply or verify the value before trusting it. This question concerns evidence quality, not a new automatic allow rule.

## Pair it with a data center game

During an optional [Steam data center session](steam-data-center-games.md), label a paper rack R1 and another R2. Keep these permission decisions on the paper board beside the game.

This activity does not claim the game implements identity policies, device management, or authorization APIs. Its policy and records are supplied study conditions. If you want a local interactive activity, use the [rack power challenge](../tools/rack-power/README.md) for a separate dependency exercise.

Finish with [six original questions](../practice-tests/access-policy-32.md). Partial exam connection: SY0-701 4.6.
