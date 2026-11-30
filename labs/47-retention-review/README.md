# Exercise 47: review retention before disposal

[Records](records.csv) · [Data-handling exercise](../33-data-handling/README.md)

Offline fictional policy exercise. Partial SY0-701 5.1. Ready to try. These durations are invented, not legal requirements.

## Policy

Records remain for their stated retention period. Once older than that period, they become eligible for the approved disposal process only if no hold applies. Active holds suspend disposal. Unknown hold status must be resolved before disposal. The assigned owner verifies the decision.

Classify each row as retain, eligible for approved disposal, or resolve missing status.

<details>
<summary>Worked review</summary>

A is retained: 20 days is within its 30-day period.

B is eligible for approved disposal: its age exceeds the period and no hold applies. Eligibility is not evidence that disposal has been completed.

C is retained because of the active hold despite its age.

D requires status verification. Do not treat unknown as no hold.

</details>

## Check the distinction

An automated job proposes deleting every record older than 30 days. Explain which rows that would mishandle. It would improperly include C and act prematurely on D.

Do not run deletion commands. Draw records entering an age check, then a hold-status check, then an owner-approved disposition decision. Preserve required evidence of the process according to the exercise policy.

If a game has no retention features, use this dataset rather than inventing behavior. [Questions](../../practice-tests/retention-and-exit-26.md) · [Session](../../resources/data-lifecycle-session.md).
