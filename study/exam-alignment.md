# SY0-701: exam weights and guide connections

Mapping reference: CompTIA Security+ SY0-701 objectives, version 5.0. Confirm that SY0-701 matches your registration before using this plan. This does not establish availability or retirement dates.

[Official objectives PDF](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/0f9b974d3b1837fe85ab8e6553f4d623/CompTIA-Security-Plus-SY0-701-Exam-Objectives.pdf). The percentages below are CompTIA's domain weights. Connections, coverage judgments, time allocations, and practice tasks below are this project's study design, not CompTIA endorsements.

## Exam version check

Checked December 9, 2026: CompTIA publishes [SY0-801 V8 objectives, version 2.0](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/efe4d00ab0b7980a594b83edf67db802/CompTIA_Security__SY0-801_Exam_Objectives__2.0_.pdf), in addition to the SY0-701 reference linked above. This repo's existing topic IDs and question mappings remain SY0-701; they have not been validated as an SY0-801 coverage map.

| Domain number | SY0-701 weight | SY0-801 weight |
|---|---|---|
| 1 | 12% | 16% |
| 2 | 22% | 24% |
| 3 | 18% | 19% |
| 4 | 28% | 27% |
| 5 | 20% | 14% |

Version numbers, objective IDs, topic scope, and weights must be checked together. The new document is not evidence that every old mapping transfers unchanged. Exam availability and retirement dates were not established in this check; consult CompTIA and your registration for scheduling.

Use [Start here](start-here.md) for short learning routes. The rack tool's capacity replay remains partial **SY0-701 3.4** practice in resilience and capacity; it is not a newly verified SY0-801 objective mapping.

## Domain weights

| Domain | Examination weight | Example allocation across 10 study hours |
|---|---|---|
| 1. General Security Concepts | 12% | 72 minutes |
| 2. Threats, Vulnerabilities, and Mitigations | 22% | 132 minutes |
| 3. Security Architecture | 18% | 108 minutes |
| 4. Security Operations | 28% | 168 minutes |
| 5. Security Program Management and Oversight | 20% | 120 minutes |

These are starting allocations, not a rule to stop reviewing a weak topic. Domain percentages do not specify the weight of an individual objective, the number of questions about it, or the points for a particular question. Do not multiply a practice percentage into an official scaled score.

## What the current material prepares you to do

Every row is partial coverage. Reading a linked page does not complete its entire objective.

| Official objective IDs | Material | Observable practice skill |
|---|---|---|
| 1.2, 1.4 | [Cryptography](../study-guides/cryptography-choices.md) | Select a mechanism for a stated need and explain why a plausible alternative fails |
| 1.2, 4.6 | [Identity and access](../study-guides/identity-and-access.md) | Remove grants that no longer match a person's work |
| 1.3, 4.1 | [Baselines](../study-guides/secure-baselines.md) | Check a changed setting against an approval and an exception |
| 2.2, 5.6 | [Phishing](../study-guides/phishing.md) | Pick an independent verification and reporting path |
| 2.5, 3.2, 4.5 | [Segmentation](../study-guides/network-segmentation.md) | Trace a new connection through rules and correct the first bad match |
| 3.4, 5.2 | [Recovery](../study-guides/backup-and-recovery.md) | Compare a usable data point and service restoration time with stated requirements |
| 4.3 | [Vulnerabilities](../study-guides/vulnerability-management.md) | Prioritize a validated finding using exposure and exploitation context |
| 4.4, 4.9 | [Logs](../labs/05-sign-in-log-review/README.md) | Separate recorded facts from an explanation that needs more evidence |
| 4.8 | [Response](../study-guides/incident-response.md) | Distinguish limiting spread from removing a foothold or restoring service |
| 5.2 | [Risk](../study-guides/risk-management.md) | Calculate a stated loss estimate and explain a risk decision |

## Newly connected sections

These are additional author-assigned partial connections. The official source above defines the objectives; these links identify where our examples practice a subset.

| Objective IDs | Read | Demonstrate |
|---|---|---|
| 1.2 | [Zero trust](../study-guides/zero-trust.md) | Explain a resource decision using role and device conditions |
| 5.3 | [Third-party risk](../study-guides/third-party-risk.md) | Match supplier evidence to service requirements |
| 1.1 | [Control selection](../study-guides/security-controls.md) | Separate implementation category from purpose |
| 1.4 | [Certificate trust](../concepts/certificate-trust.md) | Explain why one valid certificate property is insufficient |
| 2.3, 2.4 | [Web attacks](../concepts/web-attack-distinctions.md) | Identify the interpreter and matching defense |
| 3.1 | [Cloud responsibility](../study-guides/cloud-responsibility.md) | Apply the stated service agreement |
| 3.3 | [Data states](../concepts/data-states.md) | Locate the exposed copy and required control |
| 4.1 | [Wireless](../study-guides/wireless-access.md), [mobile](../concepts/mobile-deployment.md) | Separate access, ownership, and management scope |
| 4.2 | [Asset lifecycle](../study-guides/asset-lifecycle.md) | Reconcile device identity, ownership, and disposition evidence |
| 4.6 | [MFA](../concepts/multifactor-authentication.md), [SSO](../concepts/single-sign-on.md) | Distinguish factor categories and application permissions |
| 5.1 | [Governance](../study-guides/security-governance.md) | Choose the document that meets the request |

MFA means multifactor authentication; SSO means single sign-on. [Clickable contents](contents.md) · [All practice sets](../practice-tests/README.md).

[Domain study routes](domain-routes.md) provide reading and practice sequences. [Trust and suppliers 14](../practice-tests/trust-and-suppliers-14.md) maps questions 1–3 to partial 1.2 and 4–6 to partial 5.3.

## How to read a scenario

First identify the requested outcome: identify, compare, apply, analyze, or choose a next action. Then identify constraints such as access scope, time, existing approval, and business need. Explain why the selected answer meets those constraints.

A question about "same file contents" can need a digest comparison. A question about "which key signed this" needs a signature and a trustworthy identity binding. A question about "who can read this" needs authorization. Similar wording about security does not make these interchangeable.

This approach is a study method. We do not know the wording of your actual exam.

## Question-level connections

| Existing set | Questions | Primary objective IDs for this project's items |
|---|---|---|
| [Mixed 1](../practice-tests/mixed-01.md) | 1–2 | 1.4 |
| Mixed 1 | 3–4 | 4.6 |
| Mixed 1 | 5–6 | 4.5, 2.5 |
| Mixed 1 | 7–8 | 4.9 |
| Mixed 1 | 9–10 | 4.1 |
| Mixed 1 | 11–12 | 5.2 |
| Mixed 1 | 13–14 | 5.6 |
| [Foundations 2](../practice-tests/foundations-02.md) | 1–3 | 5.2 |
| Foundations 2 | 4–6 | 4.3 |
| Foundations 2 | 7–9 | 4.8 |

These are author-assigned alignments to particular skills, not official question classifications. Neither existing set follows the official domain proportions.

## Applied visual mission connections

| Partial objective | Activity | Demonstrate |
|---|---|---|
| 3.4 | [Service dependencies](../labs/24-service-dependencies/README.md) | Trace a shared application dependency |
| 3.2, 4.5 | [Guest policy](../labs/25-guest-policy/README.md) | Apply stated destination and protocol constraints |
| 4.9 | [Event timeline](../labs/26-event-timeline/README.md) | Separate observation order from root cause |
| 3.4 | [Recovery validation](../labs/27-recovery-validation/README.md) | Compare usable data point and validated service time with targets |

[Data center decisions 17](../practice-tests/data-center-decisions-17.md) labels question-level connections. These offline activities do not establish practical configuration proficiency or full objective coverage.

## Availability and physical access practice

| Partial objective | Material | Demonstrate |
|---|---|---|
| 2.4 | [DoS distinctions](../study-guides/denial-of-service.md), [reflection sample](../labs/28-reflection-evidence/README.md) | Identify overlapping mechanisms from stated evidence |
| 1.2 | [Visitor access](../labs/29-visitor-access/README.md) | Apply physical entry and escort conditions |
| 4.8 | [Availability tabletop](../labs/30-availability-tabletop/README.md) | Explain roles, evidence needs, and follow-up |

[Questions 18](../practice-tests/availability-and-access-18.md) labels its question connections. These original discussion and data tasks do not establish live incident response proficiency.

## Coverage gaps and next priorities

The repository is strongest in introductory operations exercises, but it is not complete even in Domain 4.

| Domain | Examples of work still needed |
|---|---|
| 1 | Deeper certificate lifecycle, physical controls, deeper trust architecture |
| 2 | Actor comparisons, application weaknesses, malware and network indicators |
| 3 | Deeper deployment constraints, classification decisions, availability designs |
| 4 | Detailed wireless/mobile configuration, media-specific disposition, tools, automation |
| 5 | Deeper supplier assessments, compliance, audits, and governance lifecycle |

Choose the largest gaps that also match your weak areas. Review the full linked objectives document rather than treating this table as the whole syllabus.

## Plan practice by weight without inventing exam statistics

For a future 50-item practice set, exact domain-proportional counts would be 6, 11, 9, 14, and 10. That is a proposed authoring plan, not an already available mock exam and not a claim about your live exam's question distribution.

For now, use the [mapped scenario drill](../practice-tests/mapped-scenarios-03.md) to practice identifying the requirement and explaining the decision.
