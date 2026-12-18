# Quick comparisons

Two answers can sound reasonable until you spot the detail that separates them. Use the table to find that detail, then follow its guide for a worked example. These comparisons summarize the repository's original scenarios.

| Pair | First distinction | Check the scenario for | Read |
|---|---|---|---|
| Authentication / authorization | Identity check / permitted action | Did sign-in fail, or was a resource action denied? | [Access](../study-guides/identity-and-access.md) |
| Hashing / encryption | Content digest / recoverable secrecy using a key | Is the request to compare bytes or protect disclosure? | [Cryptography](../study-guides/cryptography-choices.md) |
| Signature / encryption | Verify signed content and key origin / conceal content | Does the document need to remain public? | [Cryptography](../study-guides/cryptography-choices.md) |
| Salt / work factor | Distinguish derivations / increase cost per guess | Is the concern precomputation reuse or guessing cost? | [Password storage](../concepts/password-storage.md) |
| RPO / RTO | Data recovery point / recovery duration | What are the outage, usable data, and restoration times? | [Recovery](../study-guides/backup-and-recovery.md) |
| Threat / vulnerability / risk | Potential harm source / weakness / likelihood and consequence in context | What asset, exposure, and impact are stated? | [Risk](../study-guides/risk-management.md) |
| Containment / eradication | Limit spread / remove cause or foothold | Does isolation alone remove persistence? | [Response](../study-guides/incident-response.md) |
| Detection / prevention | Identify activity / block the unwanted action | Does the described component only alert? | [Controls](../study-guides/security-controls.md) |
| Policy / procedure | Broad obligation / operational steps | Does the team need direction or a task sequence? | [Governance](../study-guides/security-governance.md) |
| VLAN / traffic policy | Layer 2 separation / permitted routed communication | What rule enforces the boundary? | [Networks](../study-guides/network-segmentation.md) |
| Poisoning / escalation | Corrupt relied-on information / gain permissions | Which changed state is actually observed? | [Attack evidence](../study-guides/attack-patterns.md) |
| Patch installation / validated remediation | Job outcome / evidence the weakness is addressed | Has a suitable follow-up check occurred? | [Vulnerabilities](../study-guides/vulnerability-management.md) |

RPO means recovery point objective; RTO means recovery time objective; VLAN means virtual local area network.

## Make the call before opening the key

For each fictional case, name the distinction you would use. You do not need an answer letter.

| Case | What happened? | What does the question need? |
|---|---|---|
| A | A file's name changed; its bytes did not | Predict the content hash using the same algorithm |
| B | Software warned an analyst but left traffic flowing | Identify the purpose directly demonstrated |
| C | Data was restored, but it is older than the allowed recovery point | Identify which recovery objective needs review |
| D | A support exception is within its time window, but required logging is off | Decide whether every exception condition is satisfied |

<details>
<summary>Compare your reasoning</summary>

A: the content hash stays the same. The input bytes did not change.

B: detective purpose is shown. Alerting alone does not demonstrate prevention.

C: the recovery point objective needs review. A completed restore does not make an old recovery point recent.

D: the exception is not fully satisfied. Passing its time condition does not satisfy the separate logging condition.

</details>

Choose one row and change the deciding fact. Explain the new result before rereading the guide.

## Use a comparison

A statement that a backup restored successfully does not establish that stolen information was never disclosed. Identify the property the action supports and avoid extending it beyond the evidence.

For each pair, invent a small change to the scenario that would make the other concept relevant. Then try [Requirement review 12](../practice-tests/requirement-review-12.md).

[Contents](contents.md)

## Take a second shift at the study center

These original fictional prompts connect several guides. Try a short explanation without answer choices, then compare with the linked worked case.

| Situation | Explain before opening the case |
|---|---|
| A former billing employee can still use a saved export link | [Why hiding the button did not settle authorization](../study-guides/identity-and-access.md#at-the-study-center-the-old-shortcut-still-works) |
| The guest deny works, but a contractor source is still permitted | [Why “only staff” needs a broader check](../study-guides/network-segmentation.md#at-the-study-center-a-repair-that-only-partly-works) |
| An isolated endpoint still has persistence | [What containment accomplished and what remains](../study-guides/incident-response.md#at-the-study-center-write-the-next-handoff) |
| A patch job succeeds, but the follow-up finding remains | [Which evidence belongs in the ticket](../study-guides/vulnerability-management.md#at-the-study-center-the-installer-says-success) |
| A control reduces estimated annual loss by $700 and costs $900 per year | [Why the simplified comparison is $200 below cost](../study-guides/risk-management.md#at-the-study-center-make-the-numbers-explain-themselves) |

This is a discussion route, not a scored mock exam. Pick the case you found hardest, change one condition, and explain the new decision.
