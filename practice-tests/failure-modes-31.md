# Failure modes 31

Six original questions for partial SY0-701 3.2 practice. Try the [paper path game](../resources/failure-path-game.md) first. This focused set is not a weighted mock exam.

## Questions

1. An inline filter fails and an unfiltered bypass forwards requests. Which behavior is described?

   A. Fail-open
   B. Fail-closed
   C. Proof that the original policy remains enforced

2. An inline control fails and the affected path stops forwarding both permitted and prohibited requests. Which interpretation fits?

   A. Every application has been deleted.
   B. The path fails closed with an availability consequence.
   C. The path has an unfiltered bypass.

3. After a primary failure, a standby handles requests. An approved page opens. What additional check directly tests the stated prohibition on administrative traffic?

   A. Count the rack lights.
   B. Assume standby policy matches the primary.
   C. Verify that a prohibited administrative request is blocked on the standby path.

4. A passive IDS sensor fails while a separate inline filter continues enforcing policy. Which capability is directly lost?

   A. Observations from that sensor
   B. Every forwarding decision
   C. All application authorization

5. A standby takes over but its outdated policy permits prohibited traffic. Which conclusion is supported?

   A. No failover occurred because policy was wrong.
   B. Failover occurred, but the security requirement was not met.
   C. Reachability proves all security requirements passed.

6. A network filter is bypassed. A separate application permission check remains active. What can you conclude about application access from the bypass fact alone?

   A. Every application permission is bypassed.
   B. Every request is blocked by the application.
   C. The network check is skipped; application authorization needs its own evidence.

<details>
<summary>Answers and reasoning</summary>

1. **A.** The stated bypass forwards without the failed filtering. B would stop the path. C invents continuing enforcement.
2. **B.** Both requests stop on the affected path. A invents data or application loss. C contradicts the forwarding result.
3. **C.** It tests the negative policy requirement on the replacement path. A is not a policy test. B substitutes an assumption for evidence.
4. **A.** The failed passive sensor loses its observations. B and C incorrectly extend its failure to separate controls.
5. **B.** Replacement handling and correct policy enforcement are separate facts. A confuses a transfer with its security result. C overstates connectivity evidence.
6. **C.** The network bypass establishes the skipped network control only. A assumes an unrelated check vanished. B assumes the outcome without testing it.

</details>

Score one point per correct answer, out of six. Explain why the closest alternative fails the supplied facts. Then change one policy card and trace the requests again.

[Concepts and sources](../concepts/failure-modes.md) · [Case CSV and exercise](../labs/54-failure-paths/README.md) · [Practice directory](README.md)
