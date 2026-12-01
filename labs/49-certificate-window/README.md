# Exercise 49: place a certificate on a timeline

[Records](certificates.csv) · [Certificate guide](../../concepts/certificate-trust.md)

Offline fictional exercise. Partial SY0-701 1.4. Ready to try. These are dates for practice, not real certificates.

## Review time

The client clock is accurate. Evaluate each row at **2026-12-01 12:00 UTC**. Classify it as within its validity window, not yet valid, or expired.

<details>
<summary>Worked review</summary>

CERT-A is within the stated window. CERT-B is not yet valid: its start is December 2. CERT-C expired before the review time.

This checks dates only. A certificate inside its window still needs the other checks required by the application and trust policy. Do not label CERT-A fully trusted from these columns alone.

</details>

## Change the clock

Suppose the client incorrectly thinks the date is December 3. Explain why CERT-B might pass the date check even though the actual review time is still December 1. Correct time is necessary for a meaningful time-based decision.

Draw one horizontal timeline per row, mark its start and end, and place the review time on it. No connection to a live service is required.

[RFC 5280, section 4.1.2.5](https://www.rfc-editor.org/rfc/rfc5280.html#section-4.1.2.5) defines the validity interval using notBefore and notAfter. This exercise does not implement full certificate-path validation.

[Questions](../../practice-tests/certificates-and-secrets-27.md) · [Session](../../resources/trust-session.md).
