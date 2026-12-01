# Certificates and secrets 27

Four original questions. Partial SY0-701 1.4 (1–2) and 4.6 (3–4). This targeted set is not a weighted mock exam.

[Session](../resources/trust-session.md) · [Contents](../study/contents.md)

## 1. At December 1, a certificate's validity begins December 2. The client clock is accurate. What is its date-check status?

- A. Not yet valid.
- B. Expired.
- C. Fully trusted.
- D. Revoked by definition.

## 2. A certificate is within its validity window. What follows from that alone?

- A. Every application must trust it.
- B. It passes this time-window check; other required checks remain.
- C. Its private key was never exposed.
- D. Its subject has every permission.

## 3. Policy permits a secret reference ID in a ticket but prohibits the credential value. Which fits?

- A. Copy the credential into a public README.
- B. Log the credential for convenience.
- C. Record the reference and operation status.
- D. Assume every repository is private.

## 4. An exposed credential is removed from a public artifact. Policy requires revocation or rotation after exposure. Is deletion enough?

- A. Yes; copies cannot exist.
- B. Yes; the filename changed.
- C. Yes; the job worked once.
- D. No; follow the credential incident process and verify the transition.

<details>
<summary>Answers and explanations</summary>

1. **A.** A follows the start date. B concerns a passed end date. C needs other checks. D cannot be inferred from dates.

2. **B.** B limits the conclusion to the evidence. A, C, and D assert properties the dates do not establish.

3. **C.** C follows the stated policy. A and B expose the value. D invents an access condition.

4. **D.** D meets the explicit requirement. A assumes no copies, B is unrelated, and C does not address exposure.

</details>

Review correct guesses too. Explain the check or policy condition that decided the answer, then change one fact and try again.
