# Security controls: the alert sounded. Did anything stop?

A monitoring tool reports repeated failed sign-ins. An analyst sees the alert, but the connection remains open. What did the described component accomplish?

It detected activity. Calling the product a security tool does not establish that it prevented the next attempt.

## Ask two separate questions

How is the control implemented? What is its stated purpose?

| Implementation category | Example |
|---|---|
| Technical | Software enforces a permission check |
| Managerial | Management approves an access-review policy |
| Operational | Staff carry out a verification process |
| Physical | A locked cage restricts access to equipment |

These categories describe mechanisms. The purpose depends on what the scenario says the component does.

| Purpose | Example in that role |
|---|---|
| Preventive | A rule blocks an unapproved connection |
| Detective | An alert reports the attempt |
| Corrective | A recovery process repairs a damaged configuration |
| Deterrent | A warning discourages unauthorized entry |
| Directive | A policy states that approval is required |
| Compensating | An assessed, approved alternative addresses a requirement the normal control cannot meet |

A compensating control needs evaluation against the intended protection. Calling any extra safeguard a compensating control skips that requirement.

## Your turn: classify the alert

Software notifies an analyst and leaves the connection open. Give one implementation category and one purpose.

<details>
<summary>Work through the answer</summary>

Technical implementation, detective purpose. Software performs the alerting, and the stated action identifies activity. The prompt has not described blocking.

</details>

## Change the action, reconsider the purpose

Now the tool automatically blocks the next prohibited connection. That blocking component has a preventive purpose. The same product can perform several actions; classify the one the question emphasizes.

A visible camera offers another example. Reviewing its recording concerns detection. A prompt about discouraging entry emphasizes deterrence. If the device name is all you know, ask for its use before forcing a classification.

Try the [control-selection exercise](../labs/12-control-selection/README.md) and [five original questions](../practice-tests/controls-07.md). Underline the action verb in each scenario before choosing a label.

Sources: [NIST technical controls](https://csrc.nist.gov/glossary/term/Technical_Controls), [NIST compensating controls](https://csrc.nist.gov/glossary/term/compensating_controls), and [CompTIA SY0-701 objectives, 1.1](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/0f9b974d3b1837fe85ab8e6553f4d623/CompTIA-Security-Plus-SY0-701-Exam-Objectives.pdf). Examples are fictional, original, and classified by their stated function.
