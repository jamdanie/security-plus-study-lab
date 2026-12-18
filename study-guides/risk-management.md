# Risk management: explain the decision

The study center can spend money on a new safeguard, stop a risky activity, or retain a documented risk. “Buy the tool” is not the whole decision. Ask what loss matters, what the safeguard changes, and who can approve the remaining risk.

A threat is a potential cause of harm. A vulnerability is a weakness that could be exploited. Risk considers the likelihood and consequences of a harmful event in context.

For example, an unsupported booking server is a weakness; an attacker exploiting it is a threat scenario. The risk depends on exposure, data, service importance, and existing protections.

## Choose a response

| Response | Fictional example |
|---|---|
| Mitigate | Restrict access and replace unsupported software |
| Avoid | Stop offering the activity that creates the risk |
| Transfer or share | Arrange contractual or insurance coverage for defined consequences |
| Accept | An authorized owner documents a decision to retain the risk |

Insurance does not remove a technical weakness or transfer every responsibility. Acceptance should identify an accountable owner and review conditions. Doing nothing accidentally is not the same as informed acceptance.

Residual risk remains after controls. Controls can reduce exposure without eliminating every possible loss.

## Quantitative practice

A simplified annual loss model uses:

- Single loss expectancy (SLE) = asset value × exposure factor.
- Annualized loss expectancy (ALE) = SLE × annualized rate of occurrence (ARO).

Exposure factor is the estimated fraction lost in one event. ARO is the estimated frequency per year.

For fictional values of $20,000, an exposure factor of 25%, and an ARO of 0.2, SLE is $5,000 and ALE is $1,000 per year. An ARO of 0.2 means an estimated average rate of one event per five years, not a prediction of its date.

These estimates support comparison; they do not capture every dependency or guarantee the actual loss. State assumptions and uncertainty.

## Practice

A control costs $600 annually and is estimated to reduce ALE from $1,000 to $300. Its estimated annual loss reduction is $700, or $100 above its annual cost in this simplified model. Business, safety, and contractual requirements can still matter beyond that comparison.

Try [practice set 2](../practice-tests/foundations-02.md).

## Keep units attached to the number

Single loss expectancy describes an estimated loss per event. Annualized loss expectancy includes estimated event frequency per year. Converting a percentage to a decimal is part of the calculation, not a separate security judgment.

### Try it without the answer

A $10,000 asset has a 20% exposure factor and an annualized occurrence rate of 0.5. What is the annualized loss estimate?

<details>
<summary>Explanation</summary>

$10,000 × 0.20 = $2,000 per event. $2,000 × 0.5 = $1,000 per year in this simplified model. This is an estimate, not a guaranteed yearly loss.

</details>


## At the study center: make the numbers explain themselves

Use the fictional control comparison above: annualized loss expectancy falls from $1,000 to $300, and the control costs $600 each year.

| Step | Calculation | Unit |
|---|---|---|
| Estimated reduction | $1,000 − $300 = $700 | Dollars per year |
| Reduction above annual control cost | $700 − $600 = $100 | Dollars per year |
| Loss estimate remaining after the control | $300 | Dollars per year |

Does that mean the organization is guaranteed to make $100 next year?

<details>
<summary>Read the estimate carefully</summary>

No. The inputs are estimates and the model is simplified. The $100 is the estimated reduction above annual cost under those assumptions. It is not guaranteed profit or a prediction of when an incident will happen.

</details>

Change only the annual control cost to $900. The estimated reduction is still $700, now $200 below cost. That changes this comparison, but it does not establish that the organization can ignore a safety, business, or contractual requirement.

Try the [risk-response decisions](../labs/45-risk-response/README.md). Name the response and remaining consequence before discussing whether a purchase is justified.

## Source

[NIST: Risk response](https://csrc.nist.gov/glossary/term/risk_response). Numerical examples are fictional teaching calculations.
