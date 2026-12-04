# Recovery sites: check what is ready and what still has to happen

Hot, warm, and cold describe a site's readiness. They do not give you a universal recovery time or prove that its data is current enough for your requirement.

## Readiness at a glance

| Site type | What is generally available | Work that may remain |
|---|---|---|
| Cold | Space, power, and environmental support | Obtain and install equipment and connectivity; load software and data; validate service |
| Warm | Infrastructure plus installed computing and communications equipment | Prepare the production software and data; establish user access; validate service |
| Hot | Operational equipment and production software ready to take over quickly | Bring data to the required point if needed; redirect access; validate service |

These distinctions follow NIST SP 800-34 Rev. 1. The actual design and test evidence determine the recovery result. A site label is a starting point for asking questions.

## Apply three separate requirements

The [site-selection exercise](../labs/53-recovery-site-selection/README.md) uses invented candidates and these business requirements:

- Recovery time objective (RTO): validated service within 90 minutes of disruption.
- Recovery point objective (RPO): usable data no more than 15 minutes older than the disruption.
- Capacity: support at least 100 concurrent users under the specified test workload.

All three must pass. A site ready in 20 minutes can still fail if its usable data is an hour old. A site meeting both recovery objectives can still fall short of the required user capacity.

```mermaid
flowchart TD
  C["Candidate site"] --> T{"Time within limit?"}
  T -->|No| F["Does not meet this requirement set"]
  T -->|Yes| D{"Data age within limit?"}
  D -->|No| F
  D -->|Yes| U{"Enough tested capacity?"}
  U -->|No| F
  U -->|Yes| P["Meets these supplied constraints"]
```

The final result applies to the supplied conditions. It is not a complete site assessment.

## Keep the two clocks separate

A disruption starts at 10:00. The usable recovery point is 09:50 and validated service returns at 10:40.

Data age at disruption is 10 minutes. Recovery duration is 40 minutes. Do not add recovery duration to data age when comparing the stated RPO; the two objectives answer different questions.

## Check your understanding

A hot site has working application servers, but its most recent usable data point is 60 minutes before the disruption. The RPO is 15 minutes. Does its hot-site label establish a pass?

<details>
<summary>Answer</summary>

No. The supplied recovery point fails the data-age requirement. Operational readiness does not establish data freshness. Ask what usable point can actually be recovered and verified.

</details>

## Practice route and scope

Try the [site-selection game](../resources/recovery-site-game.md), compare the [five fictional candidates](../labs/53-recovery-site-selection/README.md), then use [six original questions](../practice-tests/recovery-sites-30.md) and [three cards](../anki/recovery-sites.txt).

This supports part of SY0-701 3.4, including site considerations and capacity planning. Domain 3 has an 18% blueprint weight; that is not the weight of recovery-site questions alone. A site's classification does not establish staff availability, geographic independence, usable keys, or working dependencies.

Sources: [NIST SP 800-34 Rev. 1, alternate processing sites and recovery planning](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-34r1.pdf), [NIST RPO definition](https://csrc.nist.gov/glossary/term/recovery_point_objective), [NIST RTO definition](https://csrc.nist.gov/glossary/term/recovery_time_objective), and [official SY0-701 objectives, version 5.0](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/0f9b974d3b1837fe85ab8e6553f4d623/CompTIA-Security-Plus-SY0-701-Exam-Objectives.pdf). All candidate records and numeric examples are original and fictional.
