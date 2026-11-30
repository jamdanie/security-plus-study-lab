# Exercise 48: verify the supplier exit

[Supplier guide](../../study-guides/third-party-risk.md) · [Contents](../../study/contents.md)

Offline fictional exercise. Partial SY0-701 5.3. Ready to try.

## Exit requirements

The team's agreed exit plan requires:
- Export all in-scope records and attachments.
- Validate counts and required fields, then test representative records in the replacement system.
- Revoke the old supplier's integration access after the approved cutover.
- Obtain disposition evidence covering the agreed data scope and any stated exceptions.

## Supplied evidence

| Item | Observation |
|---|---|
| Export | Download completed; attachments are absent |
| Validation | Record counts match; replacement-system checks not performed |
| Access | Old integration token remains active after cutover |
| Disposition | Supplier says “removed,” with no scope or exception details |

Should the exit be closed as complete? Identify each gap and the next verification.

<details>
<summary>Worked review</summary>

No. Request and verify the missing attachments. Matching counts do not establish complete content or usability; check required fields and test representative records in the replacement system.

Revoke the old integration access under the approved plan and verify invalidation. Obtain disposition evidence tied to the agreed scope and exceptions. A vague statement does not meet the stated requirement.

These are next actions. The exercise does not supply evidence that any correction has succeeded.

</details>

## Change one condition

Suppose the replacement checks pass but attachments remain missing. The exit is still incomplete under the stated requirements. Passing one condition does not waive another.

Draw data moving from the supplier to export storage to the replacement system. Add a separate arrow for the old integration access so revocation is not lost inside the data-copy task.

[Questions](../../practice-tests/retention-and-exit-26.md) · [Session](../../resources/data-lifecycle-session.md).
