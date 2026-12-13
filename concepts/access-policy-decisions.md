# Access policy: check the whole request

Authentication establishes an identity. Authorization decides whether that identity may perform this action on this resource under the applicable conditions.

Attribute-based access control (ABAC) evaluates attributes of the requester, resource, requested operation, and relevant environment against policy. Role-based access control (RBAC) organizes permissions through roles. A role can also be one input to an attribute-based policy; seeing a role field does not mean all other conditions disappear.

## A fictional rack-record policy

Allow a request only when every condition is satisfied:

| Input | Required value |
|---|---|
| Role | operator |
| Device status | managed |
| Assigned rack and requested rack | Must match |
| Requested action | read |
| Policy-clock hour | At least 09:00 and before 17:00 |

For this exercise, missing or unknown required attributes cause denial. All requests have already authenticated. There are no other grants or exceptions. These are invented policy choices, not universal ABAC defaults.

```mermaid
flowchart TD
  R["Authenticated request"] --> P["Collect trusted request attributes"]
  P --> C{"Every required condition satisfied?"}
  C -->|Yes| A["Allow this requested read"]
  C -->|No or unknown| D["Deny under the supplied policy"]
```

Allowing a read does not grant a write or access to every rack. Evaluate the resource and action on each request. A hidden edit button is not a substitute for enforcement by the service handling the request.

## Worked decision

An operator on a managed device requests a read of their assigned rack at 16:00. All supplied conditions match, so allow that request.

Change only the action to write: deny it. Change only the hour to 17:00: deny it. The upper time boundary excludes 17:00.

## Check your understanding

The operator signs in successfully, but device status is unknown. Should the missing value be treated as managed?

<details>
<summary>Answer</summary>

No. The fictional policy explicitly denies unknown required attributes. Investigate the attribute collection problem without inventing evidence that the condition passed.

</details>

Use the [Python feedback tool](../tools/access-policy/README.md) to see every failed condition for the supplied requests. It is an offline model, not a live authorization service.

Try the [request worksheet](../labs/55-access-policy/README.md), [paper policy game](../resources/access-policy-game.md), and [six questions](../practice-tests/access-policy-32.md). These support partial SY0-701 4.6 practice. Domain 4 has a 28% blueprint weight; that is not the weight of access-policy questions alone.

Sources: [NIST SP 800-162, ABAC definition](https://csrc.nist.gov/pubs/sp/800/162/upd2/final), [OWASP Authorization Cheat Sheet, deny by default and check every request](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), and [official SY0-701 objectives, version 5.0](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/0f9b974d3b1837fe85ab8e6553f4d623/CompTIA-Security-Plus-SY0-701-Exam-Objectives.pdf). All request records are original and fictional.
