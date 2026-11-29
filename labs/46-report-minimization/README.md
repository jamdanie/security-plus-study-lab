# Exercise 46: remove unnecessary report fields

[Data-handling exercise](../33-data-handling/README.md) · [Contents](../../study/contents.md)

Offline fictional exercise. Partial SY0-701 5.4 privacy concepts. Ready to try.

## Stated purpose and policy

A training coordinator needs the number of completed lab sessions per month and the lab category. The exercise policy permits sharing only fields needed for that purpose. No individual follow-up or participant identification is required.

A proposed report includes:

| Field | Example |
|---|---|
| Month | November |
| Lab category | Network basics |
| Completed session count | 18 |
| Participant full name | Fictional learner |
| Home address | Fictional address |
| Personal phone | Fictional number |

Which fields should remain in the shared report under this policy?

<details>
<summary>Worked review</summary>

Keep month, lab category, and completed session count. Names, home addresses, and phone numbers are unnecessary for the stated aggregate purpose.

Removing only phone numbers leaves other unnecessary fields. Encrypting the report can protect it in some circumstances, but does not make unrelated fields necessary.

The underlying collection, retention, access, and deletion rules would still need their own review. Do not assume this report decision establishes compliance with any law.

</details>

## Change the purpose

Suppose an authorized process later requires following up with a named learner. Reassess the minimum fields and approved destination for that new purpose. Do not automatically distribute the full original dataset.

For a visual task, draw the source table feeding an aggregate report. Cross out fields excluded from the shared output. Use fictional data only.

[Questions](../../practice-tests/risk-and-privacy-25.md) · [Learning notes](../../study/hands-on-notes.md).
