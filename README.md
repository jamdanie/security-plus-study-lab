# Security+ study lab

I'm building this project while studying for CompTIA Security+. It connects explanations, original practice questions, Anki cards, and exercises so I can understand the concepts and help others work through them.

**[Start here: choose by time, format, or weak topic](study/start-here.md)**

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

Start with a situation you can picture, then make a decision before opening the answer. Each topic connects the explanation to an exercise or questions. If you guess correctly, review the reasoning too: the next scenario may change the detail that made your answer work.

| Start with this situation | Open |
|---|---|
| You renamed a download. Should its hash change? | [Hashing](study-guides/hashing.md) |
| An urgent support message asks for a password | [Phishing](study-guides/phishing.md) |
| A setting differs from the approved reference | [Baselines](study-guides/secure-baselines.md) |
| The alert sounded, but traffic kept moving | [Security controls](study-guides/security-controls.md) |
| The backup exists, but can the service return? | [Recovery](study-guides/backup-and-recovery.md) |

The situations are fictional study examples. Use the worked answer to check the deciding condition, then change one fact and try again.

The [study index](study/README.md) now brings all twenty main guides and thirty-two practice sets into one place. Short pages add authentication factors, password storage, federation, certificate trust, data states, web attacks, mobile deployment, and local PowerShell event review.

## Asset tracking and disposal

[Asset lifecycle guide](study-guides/asset-lifecycle.md) · [Offline disposition exercise](labs/15-asset-disposition/README.md) · [Four practice questions](practice-tests/assets-13.md)

## Visual and gamified learning

Start with the free [interactive rack power challenge](tools/rack-power/README.md). Assign equipment to power feeds, change usable capacity, and read the explanation of overloads or missing dependencies. Download the files and open the HTML locally; GitHub's source preview does not run it.

| What you want to try | Open |
|---|---|
| Choose a recovery site as requirements change | [Site-selection game](resources/recovery-site-game.md), [five candidates](labs/53-recovery-site-selection/README.md), [six questions](practice-tests/recovery-sites-30.md) |
| Trace traffic after a security control fails | [Failure-path paper game](resources/failure-path-game.md), [six questions](practice-tests/failure-modes-31.md) |
| Get feedback on access-policy decisions | [Offline Python quiz](tools/access-policy/README.md): predict requests, read reasons, review missed IDs |
| Act as an access-policy engine | [Five-gate paper game](resources/access-policy-game.md), [eight requests](labs/55-access-policy/README.md), [six questions](practice-tests/access-policy-32.md) |
| A malware clue game, solo or with a partner | [Evidence reveal game](resources/malware-evidence-game.md), [six questions](practice-tests/malware-evidence-29.md) |
| Power dependencies without software | [Paper exercise and CSV](labs/51-power-failure/README.md) |
| Explain the power calculation | [Short concept page](concepts/shared-power.md), [six questions](practice-tests/power-and-dependencies-28.md), [three cards](anki/power-and-dependencies.txt) |
| A short exercise for a weak topic | [Question-based mission selector](resources/mission-selector.md) |
| A visual networking tool or beginner challenge | [Free and gamified resources](resources/visual-and-gamified-learning.md) |
| Optional Steam data center games | [Title comparison and companion exercises](resources/steam-data-center-games.md) |
| A sequence of rack security decisions | [Rack security campaign](resources/rack-security-campaign.md) |
| Every available exercise | [Exercise directory](labs/README.md) |

The [full contents](study/contents.md) connects older and newer sessions, including recovery, offboarding, automation, privacy, retention, certificates, and secrets. Optional game observations are starting points for study; the supplied offline exercises have their own conditions.

## Hands-on practice

Try [PowerShell file hashing](labs/01-file-hashing/README.md), the [Python hash checker](labs/03-python-hash-checker/README.md), or [reading a small Windows event sample](concepts/powershell-log-review.md). The [Python tests](tests/test_hash_file.py) cover seven cases and passed during its development. No new Windows execution result is claimed.

## Status and scope

The existing objective reference is SY0-701 version 5.0. CompTIA also publishes SY0-801 objectives; see the [version comparison](study/exam-alignment.md#exam-version-check) and match your registration before using these mappings. Coverage is partial. The existing short question sets are not full weighted mock exams, and their scores do not establish readiness.

Exercises remain ready to try unless a learner records actual results. A performance-style task here is an original offline exercise, not a reproduction of CompTIA's interface. The rack power challenge runs locally. The [study-checks workflow](.github/workflows/study-checks.yml) runs content and tool checks on pushes and pull requests. A hosted study website and hosted learning services are not implemented.

## Textbook and sources

I'm using Mark Ciampa's *CompTIA Security+ Guide to Network Security Fundamentals*, eighth edition, published by Cengage, as a starting point. Supporting documentation is linked in the guides and [references](resources/README.md).

The textbook PDF and copied textbook review questions aren't included. Public practice questions are original supporting material. This project is independent and isn't affiliated with or endorsed by CompTIA or Cengage.

## Keeping the guide usable

The [practice directory](practice-tests/README.md) lists all 32 sets in its main table. Contributors can run the [content and tool checks](study/maintaining-content.md) before sharing a change. Automated checks cover public Anki structure and the local rack model; technical explanations and real browser behavior still need review.

## Corrections and contributions

If an explanation is wrong or a step doesn't work, open an issue with the page, command, and what happened. Remove personal information from screenshots and error messages before posting. Contributions should use original material or material you have permission to share.
