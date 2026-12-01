# Exercise 50: keep a secret out of the handoff

[Data-handling exercise](../33-data-handling/README.md) · [Contents](../../study/contents.md)

Offline fictional policy review. Partial SY0-701 4.6. Ready to try. No actual token or credential is supplied.

## Policy

Service credentials belong in the approved secret store. The job retrieves them at runtime using its authorized identity. Tickets and logs may record a secret reference ID and operation status, but must not contain the credential value. A credential exposed in a public artifact must be revoked or rotated through the incident process; deleting the artifact alone does not close the incident.

## Proposed handoff

“The job succeeded. I copied the service credential value into the public README so the next person can run it. I also logged the value for troubleshooting.”

Identify the violations and write a replacement handoff that follows the policy.

<details>
<summary>Worked response</summary>

The public README and log contain credential values, contrary to policy. Follow the incident process to address the exposure, revoke or rotate the affected credential, update the authorized consumer, and verify the intended job behavior. Remove inappropriate exposed content through the approved process, but do not assume removal invalidates copies.

A replacement handoff could say: “The job uses the approved secret-store reference LAB-REF-7. The last supplied run status was successful. Credential values are not included in this note. Confirm the authorized runtime identity and check the next run after the credential transition.”

LAB-REF-7 is a fictional reference label, not a credential.

</details>

## Draw the intended flow

Show the job identity requesting an approved secret reference, then using the returned value for the authorized operation. Draw a separate log output containing status rather than the value. The diagram describes this policy, not a configured service.

If a game does not model secret storage, complete the offline review. [Questions](../../practice-tests/certificates-and-secrets-27.md).
