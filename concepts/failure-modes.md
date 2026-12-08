# Failure modes: follow the traffic after the fault

A service staying reachable does not prove that its security checks still work. Ask which path carries the traffic and which control enforces the policy on that path.

| Term | Network study meaning | What to check |
|---|---|---|
| Fail-open | Traffic can continue through a failure path without the failed control enforcing its checks | Which protection is lost and which other controls remain |
| Fail-closed | The affected path stops admitting traffic when the control fails | Which required services lose that path |
| Failover | Work moves to another component or path | Whether the replacement enforces the required policy |
| Passive monitoring | A sensor observes a copy of traffic rather than being the forwarding control | Whether loss of observation affects detection while forwarding continues |

These descriptions apply to the supplied network scenarios. They are not universal rules for physical locks or life-safety systems. Name the component and failure condition rather than assuming every device has the same behavior.

## A working standby is different from a bypass

The fictional policy permits approved web traffic and blocks administrative traffic from a guest network. In normal operation, an inline control applies that policy.

```mermaid
flowchart TD
  F["Primary control fails"] --> B["Bypass forwards traffic"]
  F --> S["Standby takes over"]
  B --> U["Primary filtering no longer applies"]
  S --> V["Verify standby policy and service behavior"]
```

In the bypass case, connectivity may remain even though the primary filtering is gone. In the standby case, successful enforcement is possible, but it needs evidence. Test both something that should pass and something that should be blocked.

A passive intrusion detection system (IDS) observing mirrored traffic is a different arrangement. Losing that sensor can remove visibility while the forwarding path keeps working. That fact alone does not establish an inline fail-open event.

## Check your understanding

After a failure, an approved page opens. Is that sufficient to establish successful security failover?

<details>
<summary>Answer</summary>

No. It shows one allowed function worked in that test. It does not show that prohibited traffic was blocked, that the standby carried the request, or that its policy matched the requirement.

</details>

## Try it

Use the [path records](../labs/54-failure-paths/README.md), [paper traffic game](../resources/failure-path-game.md), and [six review questions](../practice-tests/failure-modes-31.md). The examples are fictional; no live fault injection is required.

This supports part of SY0-701 3.2, including failure modes and inline versus monitoring placement. Domain 3 has an 18% blueprint weight, not an 18% weight for this topic alone.

Sources: [NIST fail-secure definition](https://csrc.nist.gov/glossary/term/fail_secure), [NIST SP 800-53 Rev. 5, SC-7(18)](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final), and [official SY0-701 objectives, version 5.0](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/0f9b974d3b1837fe85ab8e6553f4d623/CompTIA-Security-Plus-SY0-701-Exam-Objectives.pdf). NIST's fail-secure discussion concerns retaining security properties during failure; it does not mean every secure design must lose availability.
