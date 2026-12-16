# Hashing: did the file change, or just its name?

You download a lab file, rename it so you can find it later, and calculate its hash again. Should the result change? Predict before reading on.

A content hash measures the file's bytes. Renaming the file does not change those bytes, so the hash stays the same when you use the same algorithm.

## What the tool actually gives you

A cryptographic hash function produces a fixed-length message digest. SHA-256 means Secure Hash Algorithm with a 256-bit output. Its digest is useful for comparing content, not reading it back later.

| You change this | Expected result |
|---|---|
| Filename only | Same content hash |
| A word inside the file | Normally a different hash |
| Line endings or text encoding | A different hash if the bytes change |
| Nothing, then run the same algorithm again | Same hash |

Different inputs can have the same hash; that is a collision. A secure algorithm makes finding useful collisions computationally difficult. A matching digest is evidence to assess alongside the trustworthiness of the reference.

## The download check that can fool you

In this fictional example, someone replaces both a download and the hash displayed beside it. Your calculation matches the displayed value. You have checked agreement with that reference, but you have not established that the reference came from a trusted publisher.

Ask where the reference came from before treating a match as a safety verdict.

## Your turn: two files look identical

Two files display the same words, but their SHA-256 hashes differ. Which conclusion fits?

- Their bytes differ.
- One definitely contains malware.
- The hash identifies who edited them.

<details>
<summary>Work through the answer</summary>

Their bytes differ. An editor might have changed encoding or line endings. The mismatch does not identify malware, an editor, or the cause. Investigate the difference.

</details>

## Change the requirement

If someone asks you to keep a file private, a digest alone does not meet that request. Encryption protects confidentiality and supports recovery with the appropriate key. Hashing has no decryption key.

Try [Windows file hashing](../labs/01-file-hashing/README.md) or the [Python hash checker](../labs/03-python-hash-checker/README.md), then use the [three original cards](../anki/hashing.txt). Explain what the result proves before naming a cause.

Source: [Microsoft Get-FileHash documentation](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash?view=powershell-5.1). The examples and questions are original. Partial SY0-701 1.4 practice; see the [exam map](../study/exam-alignment.md).
