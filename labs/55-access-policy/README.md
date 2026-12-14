# 55. Evaluate the complete access request

Status: ready to try. This offline exercise uses eight fictional records. No real identities, credentials, or service calls are involved.

[Policy explanation](../../concepts/access-policy-decisions.md) · [Paper game](../../resources/access-policy-game.md) · [Questions 32](../../practice-tests/access-policy-32.md)

## Run it with feedback

Use the [offline Python tool](../../tools/access-policy/README.md) to evaluate this same CSV or predict each decision in quiz mode. It explains every failed condition and reports missed request IDs. No account or administrator access is needed. The paper task below remains available without software.

## Supplied policy

All requests have already authenticated. Allow only when role is operator, device is managed, assigned rack equals requested rack, action is read, and the policy-clock hour is at least 9 but less than 17. Every condition must pass. Deny unknown required values. No other grants apply.

Hours in [requests.csv](requests.csv) are whole hours on the same fictional policy clock. No time-zone conversion or session-expiration rule is needed.

## Try the requests

For each row, write allow or deny and identify the deciding condition. Do not stop after checking role. A row denied on one condition does not mean its other conditions failed.

Before opening the key, explain whether A and B differ because of authentication, authorization, or a changed identity.

<details>
<summary>Worked decisions</summary>

| Request | Decision | Reason |
|---|---|---|
| A | Allow | Every condition passes; 09:00 is included |
| B | Deny | 17:00 is excluded |
| C | Allow | Every condition passes at 16:00 |
| D | Deny | Unknown device status fails the supplied requirement |
| E | Deny | Write is not an allowed action |
| F | Deny | Requested rack differs from assigned rack |
| G | Deny | Visitor is not operator |
| H | Deny | 08:00 is before the allowed window |

A and B demonstrate different authorization outcomes under a time condition. Both were authenticated; the records do not establish a changed identity.

</details>

## Change a fact

Change C's requested rack to R2. Its earlier allowed request does not authorize this new resource. Re-evaluate and deny the new request.

Now change the policy to allow write as well as read. E would pass, but the other denied records retain their separate failing conditions. A policy change must be evaluated across multiple cases.

## Evidence limit

The worksheet assumes the supplied attributes are trustworthy. A real implementation must establish where attributes come from and whether they are current. A user's unsupported claim that a device is managed is not equivalent to verified device status.

The worksheet does not model active-session revocation, caching, inheritance, or competing policies. Do not infer their behavior from these answers.

Record the condition you missed in your [learning notes](../../study/hands-on-notes.md). Partial exam connection: SY0-701 4.6.

## Practice changed scenarios

The [changed-request CSV](changed-requests.csv) adds six pairs of fictional requests. Each pair changes one attribute. The policy stays the same: operator, managed device, matching rack, read action, and hour at least 9 but less than 17.

Before opening the key, decide both outcomes and name the changed attribute. Then explain why the other conditions still pass.

```sh
python tools/access-policy/check_requests.py --data labs/55-access-policy/changed-requests.csv --quiz --shuffle --seed 42
```

<details>
<summary>Changed-scenario key</summary>

| Pair | First request | Second request | Deciding change |
|---|---|---|---|
| J | J1 allows | J2 denies | Read becomes write |
| K | K1 allows | K2 denies | Requested rack changes from assigned R2 to R3 |
| L | L1 allows | L2 denies | Managed device becomes unknown |
| M | M1 allows | M2 denies | 09:00 becomes 08:00 |
| N | N1 allows | N2 denies | 16:00 becomes 17:00 |
| P | P1 allows | P2 denies | Operator becomes visitor |

K1 demonstrates that the policy is not hardcoded to R1: an operator assigned R2 may read R2 when all other conditions pass.

</details>

For targeted review, select a pair with `--ids K1,K2`. Keep the pair together first, then shuffle all 12 cases. Scores apply only to these supplied cases. The original eight-request CSV remains unchanged.
