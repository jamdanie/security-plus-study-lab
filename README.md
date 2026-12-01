# Security+ study lab

I'm building this project while studying for CompTIA Security+. It connects explanations, original practice questions, Anki cards, and exercises so I can understand the concepts and help others work through them.

## Table of contents

**[Open the full clickable table of contents](study/contents.md)** to choose a domain, topic, explanation, exercise, questions, or available Anki cards.

[Exercises](labs/README.md) · [Practice tests](practice-tests/README.md) · [Short explanations](concepts/README.md) · [Quick comparisons](study/quick-comparisons.md) · [Review plan](study/review-plan.md)

Follow a [guided route through each domain](study/domain-routes.md) when you want a reading, exercise, and review sequence.

Use the [question-based mission selector](resources/mission-selector.md) to choose a short activity without scrolling through the full exercise list.

## Pick a starting point

| What you need | Open |
|---|---|
| A topic you find difficult | [Study index](study/README.md) |
| Official domain weights and our partial mapping | [SY0-701 exam alignment](study/exam-alignment.md) |
| Short explanations of commonly confused terms | [Concept pages](study/README.md#short-explanations) |
| A first mixed question set | [Mixed practice 1](practice-tests/mixed-01.md) |
| Practice on the new concepts | [Concept review 10](practice-tests/concept-review-10.md) |
| Explain a correction without answer choices | [Applied review 11](practice-tests/applied-review-11.md) |
| Flashcard downloads and instructions | [Anki](anki/README.md) |
| A repeatable review process | [Study methods and resources](resources/study-methods.md) |

## How a section works

Read the explanation, predict the worked example, and answer its hidden-answer check. Follow the section's exercise or question link. For an error or correct guess, explain why the nearest alternative does not meet the requirement.

The [study index](study/README.md) now brings all twenty main guides and twenty-seven practice sets into one place. Short pages add authentication factors, password storage, federation, certificate trust, data states, web attacks, mobile deployment, and local PowerShell event review.

## Asset tracking and disposal

[Asset lifecycle guide](study-guides/asset-lifecycle.md) · [Offline disposition exercise](labs/15-asset-disposition/README.md) · [Four practice questions](practice-tests/assets-13.md)

## Visual and gamified learning

[Choose a free lab or optional paid game](resources/visual-and-gamified-learning.md). Watch packets in Packet Tracer, try a beginner challenge, or connect a Steam data center session to availability and asset concepts. Start with the [packet observation exercise](labs/18-packet-tracer-visual/README.md) or the [offline resilience drawing](labs/19-visual-resilience/README.md).

Follow the [hands-on missions](resources/hands-on-missions.md) for CyberChef, saved-capture Wireshark review, rack inventory, and change rehearsal. New [visual tool questions](practice-tests/visual-tools-15.md), [operations questions](practice-tests/operations-missions-16.md), and [Anki sets](anki/README.md) connect doing to review.

The [next missions](resources/hands-on-missions.md#next-missions) cover shared service dependencies, guest policy, event timelines, and recovery validation. Use the [visual result reference](study/visual-lab-terms.md) and [six new questions](practice-tests/data-center-decisions-17.md) to check what each observation establishes.

Try the [DoS and DDoS explanation](study-guides/denial-of-service.md), [reflection diagram and data](labs/28-reflection-evidence/README.md), [visitor-access review](labs/29-visitor-access/README.md), and [availability tabletop](labs/30-availability-tabletop/README.md). [Questions 18](practice-tests/availability-and-access-18.md) connects these activities to review.

The [focused session challenges](resources/game-session-challenges.md) add temporary access, backup exposure, and data-handling decisions. Start with the [privilege guide](study-guides/privilege-decisions.md), then use [questions 19](practice-tests/permissions-and-data-19.md) to review the distinctions.

Work through the [rack security mini campaign](resources/rack-security-campaign.md) for inventory, access, server hardening, patch verification, alert review, and recovery. [Questions 20](practice-tests/rack-readiness-20.md) and [cards](anki/rack-readiness.txt) connect the new missions to review.

Try [layered controls](labs/37-layered-controls/README.md) and [exception review](labs/38-exception-review/README.md), then answer [questions 21](practice-tests/layers-and-exceptions-21.md). Both work offline with original supplied conditions.

Follow the [recovery and handoff session](resources/recovery-session.md) or the [maintenance and access session](resources/maintenance-session.md) for newer offline scenarios and original review questions.

Use the [evidence and automation session](resources/evidence-session.md) to assess control records and review a proposed automated change. The two original offline exercises support partial SY0-701 5.5 and 4.7 study.

Try the [risk and privacy session](resources/risk-privacy-session.md) for risk-response decisions and a purpose-based report review. The supplied conditions support offline visual practice and [questions 25](practice-tests/risk-and-privacy-25.md).

Use the [data lifecycle session](resources/data-lifecycle-session.md) to review retention records and supplier-exit evidence. The two offline exercises support partial SY0-701 5.1 and 5.3 practice with [questions 26](practice-tests/retention-and-exit-26.md).

Try the [visual trust session](resources/trust-session.md) for certificate timelines and secret-handling decisions. Both exercises work offline and connect to [questions 27](practice-tests/certificates-and-secrets-27.md).

## Hands-on practice

Try [PowerShell file hashing](labs/01-file-hashing/README.md), the [Python hash checker](labs/03-python-hash-checker/README.md), or [reading a small Windows event sample](concepts/powershell-log-review.md). The [Python tests](tests/test_hash_file.py) cover seven cases and passed during its development. No new Windows execution result is claimed.

## Status and scope

The objective reference is SY0-701 version 5.0; confirm your exam registration uses that code. Coverage is partial. The existing short question sets are not full weighted mock exams, and their scores do not establish readiness.

Exercises remain ready to try unless a learner records actual results. A performance-style task here is an original offline exercise, not a reproduction of CompTIA's interface. The website, hosted services, and automated GitHub workflow are not implemented.

## Textbook and sources

I'm using Mark Ciampa's *CompTIA Security+ Guide to Network Security Fundamentals*, eighth edition, published by Cengage, as a starting point. Supporting documentation is linked in the guides and [references](resources/README.md).

The textbook PDF and copied textbook review questions aren't included. Public practice questions are original supporting material. This project is independent and isn't affiliated with or endorsed by CompTIA or Cengage.

## Corrections and contributions

If an explanation is wrong or a step doesn't work, open an issue with the page, command, and what happened. Remove personal information from screenshots and error messages before posting. Contributions should use original material or material you have permission to share.
