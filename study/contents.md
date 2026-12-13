# Table of contents

Choose a topic below, then click its explanation, exercise, questions, or available card file. A dash means no dedicated item is linked here, not that it is unnecessary.

Prefer a sequence? Follow the [domain study routes](domain-routes.md). For a specific question, use the [mission selector](../resources/mission-selector.md).

## Jump to a section

- [1. General security concepts](#1-general-security-concepts)
- [2. Threats and mitigations](#2-threats-and-mitigations)
- [3. Security architecture](#3-security-architecture)
- [4. Security operations](#4-security-operations)
- [5. Program management and oversight](#5-program-management-and-oversight)
- [Visual and hands-on learning](#visual-and-hands-on-learning)
- [Quick reference and study tools](#quick-reference-and-study-tools)
- [Recovery and communication](#recovery-and-communication-practice)
- [Maintenance and access](#maintenance-and-access-review)
- [Assessment and automation](#control-assessment-and-automation)
- [Risk and privacy](#risk-and-privacy-practice)
- [Retention and supplier exit](#retention-and-supplier-exit)
- [Certificate time and secrets](#certificate-time-and-secret-handling)
- [Power and service dependencies](#power-and-service-dependencies)

Sections use SY0-701 domain groupings for navigation. Topics can span domains; see the [objective map](exam-alignment.md) for partial connections and official weights. This is a contents page for available material, not a complete copy of the exam blueprint.

## 1. General security concepts

| Topic | Read | Try | Questions | Cards |
|---|---|---|---|---|
| Zero trust | [Explanation](../study-guides/zero-trust.md) | [Exercise](../labs/16-zero-trust-decisions/README.md) | [Practice](../practice-tests/trust-and-suppliers-14.md) | — |
| Security controls | [Explanation](../study-guides/security-controls.md) | [Exercise](../labs/12-control-selection/README.md) | [Practice](../practice-tests/controls-07.md) | — |
| Hashing | [Explanation](../study-guides/hashing.md) | [Exercise](../labs/01-file-hashing/README.md) | [Practice](../practice-tests/mixed-01.md) | [Anki](../anki/hashing.txt) |
| Encryption and signatures | [Explanation](../study-guides/cryptography-choices.md) | [Exercise](../labs/06-choose-cryptographic-controls/README.md) | [Practice](../practice-tests/applied-review-04.md) | [Anki](../anki/cryptography-choices.txt) |
| Certificate trust | [Explanation](../concepts/certificate-trust.md) | — | [Practice](../practice-tests/concept-review-10.md) | — |
| Password storage | [Explanation](../concepts/password-storage.md) | — | [Practice](../practice-tests/concept-review-10.md) | — |

## 2. Threats and mitigations

| Topic | Read | Try | Questions | Cards |
|---|---|---|---|---|
| Malware: spread, infection, concealment, triggers, payload | [Explanation](../concepts/malware-behaviors.md) | [Case records](../labs/52-malware-evidence/README.md), [reveal game](../resources/malware-evidence-game.md) | [Practice](../practice-tests/malware-evidence-29.md) | [Anki](../anki/malware-evidence.txt) |
| DoS, DDoS, reflection, amplification | [Explanation](../study-guides/denial-of-service.md) | [Exercise](../labs/28-reflection-evidence/README.md) | [Practice](../practice-tests/availability-and-access-18.md) | [Anki](../anki/availability-and-access.txt) |
| Phishing | [Explanation](../study-guides/phishing.md) | [Exercise](../labs/09-message-triage/README.md) | [Practice](../practice-tests/mixed-01.md) | — |
| Attack evidence and poisoning | [Explanation](../study-guides/attack-patterns.md) | [Exercise](../labs/13-attack-evidence/README.md) | [Practice](../practice-tests/attack-patterns-08.md) | — |
| Web attack distinctions | [Explanation](../concepts/web-attack-distinctions.md) | — | [Practice](../practice-tests/concept-review-10.md) | — |

## 3. Security architecture

| Topic | Read | Try | Questions | Cards |
|---|---|---|---|---|
| Fail-open, fail-closed, and failover | [Explanation](../concepts/failure-modes.md) | [Path records](../labs/54-failure-paths/README.md), [paper game](../resources/failure-path-game.md) | [Practice](../practice-tests/failure-modes-31.md) | — |
| Hot, warm, and cold recovery sites | [Explanation](../concepts/recovery-sites.md) | [Candidate CSV and exercise](../labs/53-recovery-site-selection/README.md), [selection game](../resources/recovery-site-game.md) | [Practice](../practice-tests/recovery-sites-30.md) | [Anki](../anki/recovery-sites.txt) |
| Shared power dependencies | [Explanation](../concepts/shared-power.md) | [Paper exercise](../labs/51-power-failure/README.md), [interactive challenge](../tools/rack-power/README.md) | [Practice](../practice-tests/power-and-dependencies-28.md) | [Anki](../anki/power-and-dependencies.txt) |
| Cloud responsibility | [Explanation](../study-guides/cloud-responsibility.md) | [Exercise](../labs/10-cloud-responsibility/README.md) | [Practice](../practice-tests/cloud-05.md) | — |
| Data states | [Explanation](../concepts/data-states.md) | — | [Practice](../practice-tests/concept-review-10.md) | — |
| Backup and recovery | [Explanation](../study-guides/backup-and-recovery.md) | [Exercise](../labs/08-recovery-objectives/README.md) | [Practice](../practice-tests/mixed-01.md) | [Anki](../anki/backup-and-recovery.txt) |

## 4. Security operations

| Topic | Read | Try | Questions | Cards |
|---|---|---|---|---|
| Asset lifecycle | [Explanation](../study-guides/asset-lifecycle.md) | [Exercise](../labs/15-asset-disposition/README.md) | [Practice](../practice-tests/assets-13.md) | — |
| Privilege scope, time, and approval | [Explanation](../study-guides/privilege-decisions.md) | [Exercise](../labs/31-temporary-access/README.md) | [Practice](../practice-tests/permissions-and-data-19.md) | [Anki](../anki/permissions-and-data.txt) |
| Attribute-based request decisions | [Explanation](../concepts/access-policy-decisions.md) | [Worksheet and CSV](../labs/55-access-policy/README.md), [Python feedback](../tools/access-policy/README.md), [paper game](../resources/access-policy-game.md) | [Practice](../practice-tests/access-policy-32.md) | — |
| Identity and permissions | [Explanation](../study-guides/identity-and-access.md) | [Exercise](../labs/02-access-review/README.md) | [Practice](../practice-tests/applied-review-04.md) | [Anki](../anki/identity-and-access.txt) |
| Multifactor authentication | [Explanation](../concepts/multifactor-authentication.md) | — | [Practice](../practice-tests/concept-review-10.md) | — |
| Single sign-on | [Explanation](../concepts/single-sign-on.md) | — | [Practice](../practice-tests/concept-review-10.md) | — |
| Firewall rules and segmentation | [Explanation](../study-guides/network-segmentation.md) | [Exercise](../labs/04-firewall-rule-review/README.md) | [Practice](../practice-tests/applied-review-04.md) | [Anki](../anki/network-segmentation.txt) |
| Secure baselines | [Explanation](../study-guides/secure-baselines.md) | [Exercise](../labs/07-configuration-drift/README.md) | [Practice](../practice-tests/mixed-01.md) | [Anki](../anki/secure-baselines.txt) |
| Vulnerability management | [Explanation](../study-guides/vulnerability-management.md) | — | [Practice](../practice-tests/foundations-02.md) | — |
| Incident response | [Explanation](../study-guides/incident-response.md) | [Exercise](../labs/05-sign-in-log-review/README.md) | [Practice](../practice-tests/foundations-02.md) | — |
| Log interpretation | [Explanation](../labs/05-sign-in-log-review/README.md) | — | [Practice](../practice-tests/mapped-scenarios-03.md) | [Anki](../anki/sign-in-log-review.txt) |
| PowerShell event review | [Explanation](../concepts/powershell-log-review.md) | — | [Practice](../practice-tests/concept-review-10.md) | — |
| Wireless access | [Explanation](../study-guides/wireless-access.md) | [Exercise](../labs/14-wireless-access/README.md) | [Practice](../practice-tests/wireless-09.md) | — |
| Mobile deployment | [Explanation](../concepts/mobile-deployment.md) | — | [Practice](../practice-tests/concept-review-10.md) | — |

## 5. Program management and oversight

| Topic | Read | Try | Questions | Cards |
|---|---|---|---|---|
| Third-party risk | [Explanation](../study-guides/third-party-risk.md) | [Exercise](../labs/17-supplier-review/README.md) | [Practice](../practice-tests/trust-and-suppliers-14.md) | — |
| Governance documents | [Explanation](../study-guides/security-governance.md) | [Exercise](../labs/11-governance-documents/README.md) | [Practice](../practice-tests/governance-06.md) | — |
| Risk and loss estimates | [Explanation](../study-guides/risk-management.md) | — | [Practice](../practice-tests/foundations-02.md) | — |

## Visual and hands-on learning

| Need | Open |
|---|---|
| Reveal malware clues alone or with a partner | [Evidence game](../resources/malware-evidence-game.md), [case records and CSV](../labs/52-malware-evidence/README.md) |
| Select a recovery site under changing requirements | [Paper game](../resources/recovery-site-game.md), [candidate records](../labs/53-recovery-site-selection/README.md) |
| Choose a free challenge or visual tool | [Learning resource directory](../resources/visual-and-gamified-learning.md) |
| Compare similarly named paid Steam games | [Data center game guide](../resources/steam-data-center-games.md) |
| Watch network events step by step | [Packet Tracer exercise](../labs/18-packet-tracer-visual/README.md) |
| Find a shared failure without software | [Visual resilience exercise](../labs/19-visual-resilience/README.md) |
| Choose a question-driven activity | [Hands-on missions](../resources/hands-on-missions.md) |
| See encoding and hashing side by side | [CyberChef exercise](../labs/20-cyberchef-basics/README.md) |
| Inspect a saved capture | [Wireshark exercise](../labs/21-wireshark-display/README.md) |
| Reconcile rack records | [Inventory exercise and dataset](../labs/22-rack-inventory/README.md) |
| Check a change and rollback | [Change rehearsal](../labs/23-change-rehearsal/README.md) |
| Review tool observations | [Questions 15](../practice-tests/visual-tools-15.md), [cards](../anki/visual-tools.txt) |
| Review operations decisions | [Questions 16](../practice-tests/operations-missions-16.md), [cards](../anki/operations-missions.txt) |
| Trace shared service dependencies | [Exercise 24](../labs/24-service-dependencies/README.md) |
| Apply a guest-network policy | [Exercise 25](../labs/25-guest-policy/README.md) |
| Correlate supplied event records | [Exercise 26 and CSV](../labs/26-event-timeline/README.md) |
| Validate recovery objectives | [Exercise 27](../labs/27-recovery-validation/README.md) |
| Check your interpretation | [Questions 17](../practice-tests/data-center-decisions-17.md), [cards](../anki/data-center-decisions.txt) |
| Compare observation and conclusion | [Visual lab reference](visual-lab-terms.md) |
| Trace reflection and response size | [Exercise 28 and CSV](../labs/28-reflection-evidence/README.md) |
| Review physical visitor access | [Exercise 29](../labs/29-visitor-access/README.md) |
| Discuss availability response decisions | [Exercise 30](../labs/30-availability-tabletop/README.md), [free resource](../resources/tabletop-learning.md) |
| Review availability and access | [Questions 18](../practice-tests/availability-and-access-18.md), [cards](../anki/availability-and-access.txt) |
| Review temporary grants | [Exercise 31 and CSV](../labs/31-temporary-access/README.md) |
| Compare backup exposure and restore evidence | [Exercise 32](../labs/32-backup-exposure/README.md) |
| Apply a data-handling policy | [Exercise 33](../labs/33-data-handling/README.md) |
| Give gameplay a study goal | [Session challenges](../resources/game-session-challenges.md) |
| Review permissions and data | [Questions 19](../practice-tests/permissions-and-data-19.md), [cards](../anki/permissions-and-data.txt) |
| Check server release settings | [Exercise 34 and CSV](../labs/34-server-hardening/README.md) |
| Verify a patch result | [Exercise 35](../labs/35-patch-validation/README.md) |
| Compare alert tradeoffs | [Exercise 36](../labs/36-alert-tradeoffs/README.md) |
| Follow a fictional rack campaign | [Mini campaign](../resources/rack-security-campaign.md) |
| Review rack readiness | [Questions 20](../practice-tests/rack-readiness-20.md), [cards](../anki/rack-readiness.txt) |
| Trace a failed control layer | [Exercise 37](../labs/37-layered-controls/README.md) |
| Review expiring exceptions | [Exercise 38 and CSV](../labs/38-exception-review/README.md) |
| Choose a mission by your question | [Mission selector](../resources/mission-selector.md) |
| Review layers and exceptions | [Questions 21](../practice-tests/layers-and-exceptions-21.md), [cards](../anki/layers-and-exceptions.txt) |
| Explain and save your observations | [Hands-on notes](hands-on-notes.md) |

## Quick reference and study tools

- [Commonly confused concepts](quick-comparisons.md)
- [Build a short review session](review-plan.md)
- [Scenario reading practice](../practice-tests/requirement-review-12.md)
- [All exercises](../labs/README.md)
- [All practice sets](../practice-tests/README.md)
- [Short concept explanations](../concepts/README.md)
- [Anki import instructions](../anki/README.md)
- [Sources and textbook credit](../resources/README.md)

Questions are original. Class/textbook review questions are not redistributed. Exercises remain ready to try until actual results are recorded.

## Recovery and communication practice

- [Recovery scheduling and dataset](../labs/39-recovery-priority/README.md)
- [Evidence handoff](../labs/40-evidence-handoff/README.md)
- [Visual session route](../resources/recovery-session.md)
- [Four review questions](../practice-tests/recovery-and-handoff-22.md)

## Maintenance and access review

- [Finding priority and CSV](../labs/41-maintenance-priority/README.md)
- [Offboarding access paths](../labs/42-offboarding-review/README.md)
- [Visual study session](../resources/maintenance-session.md)
- [Four review questions](../practice-tests/maintenance-and-offboarding-23.md)

## Control assessment and automation

- [Control evidence and CSV](../labs/43-control-evidence/README.md)
- [Automation scope and failure review](../labs/44-automation-review/README.md)
- [Visual session](../resources/evidence-session.md)
- [Four review questions](../practice-tests/evidence-and-automation-24.md)

## Risk and privacy practice

- [Risk response decisions and CSV](../labs/45-risk-response/README.md)
- [Report minimization](../labs/46-report-minimization/README.md)
- [Visual session](../resources/risk-privacy-session.md)
- [Four review questions](../practice-tests/risk-and-privacy-25.md)

## Retention and supplier exit

- [Retention records and review](../labs/47-retention-review/README.md)
- [Supplier exit verification](../labs/48-supplier-exit/README.md)
- [Visual data lifecycle session](../resources/data-lifecycle-session.md)
- [Four review questions](../practice-tests/retention-and-exit-26.md)

## Certificate time and secret handling

- [Certificate windows and CSV](../labs/49-certificate-window/README.md)
- [Secret-handling policy review](../labs/50-secret-handling/README.md)
- [Visual trust session](../resources/trust-session.md)
- [Four review questions](../practice-tests/certificates-and-secrets-27.md)

## Power and service dependencies

- [Interactive local rack challenge and download instructions](../tools/rack-power/README.md)
- [Paper exercise and device CSV](../labs/51-power-failure/README.md)
- [Why two feeds can still fail the requirement](../concepts/shared-power.md)
- [Six original review questions](../practice-tests/power-and-dependencies-28.md)
- [Three Anki cards](../anki/power-and-dependencies.txt)
