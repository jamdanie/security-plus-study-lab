# Pick one useful study session

This repository's objective mappings are for **SY0-701**. CompTIA also publishes [SY0-801 objectives, version 2.0](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/efe4d00ab0b7980a594b83edf67db802/CompTIA_Security__SY0-801_Exam_Objectives__2.0_.pdf). Match your registered exam code before treating objective numbers or domain weights as your study plan. See the [version and alignment notes](exam-alignment.md).

## Start with a situation

| If this question catches your attention | Try |
|---|---|
| The employee changed jobs. Why does an old export still work? | [Permissions and the saved-link case](../study-guides/identity-and-access.md#at-the-study-center-the-old-shortcut-still-works) |
| Guests are blocked. Does that mean only staff can connect? | [Rule scope and the remaining source](../study-guides/network-segmentation.md#at-the-study-center-a-repair-that-only-partly-works) |
| The endpoint is isolated. Is it cleaned up? | [Response handoff](../study-guides/incident-response.md#at-the-study-center-write-the-next-handoff) |
| The installer succeeded. Can the finding be closed? | [Patch evidence](../study-guides/vulnerability-management.md#at-the-study-center-the-installer-says-success) |
| Is a $100 estimated benefit guaranteed profit? | [Risk calculations with units](../study-guides/risk-management.md#at-the-study-center-make-the-numbers-explain-themselves) |
| Why did a renamed file keep its hash? | [Hashing with a prediction check](../study-guides/hashing.md) |
| Can a support message verify itself? | [Phishing and trusted contact routes](../study-guides/phishing.md) |
| Does an alert mean an attack was blocked? | [Controls by action and purpose](../study-guides/security-controls.md) |
| A backup restored. Which clock do I measure? | [Recovery with a worked timeline](../study-guides/backup-and-recovery.md) |
| The setting changed. Is that automatically an attack? | [Baselines and exception conditions](../study-guides/secure-baselines.md) |

Choose one, make the prediction, and check the hidden answer. If you want a quick mixed warm-up, try the [four comparison cases](quick-comparisons.md#make-the-call-before-opening-the-key).

## Choose by time and format

Times below are suggested session budgets, not measured completion times.

| You have | Start with | Finish by explaining |
|---|---|---|
| 5 minutes, no software | [Failure-mode comparison](../concepts/failure-modes.md) | How a bypass differs from a filtering standby |
| 15 minutes, terminal feedback | [Access-policy quiz](../tools/access-policy/README.md) | Which input caused each denial, then change one input and replay |
| 10 minutes, paper | [Access-policy game](../resources/access-policy-game.md) | Which condition denies each request |
| 15 minutes, visual browser activity | [Rack challenge setup](../tools/rack-power/README.md) | Why the same layout passes at 800 W and fails at 750 W |
| 20 minutes, records and reasoning | [Recovery-site exercise](../labs/53-recovery-site-selection/README.md) | Why a fast site can still fail the data-age requirement |
| 30 minutes, staged evidence | [Malware evidence game](../resources/malware-evidence-game.md) | Which new clue changes a classification |

Every row has supplied fictional conditions. The rack challenge requires downloading local HTML and JavaScript; GitHub's source view does not execute it.

## Choose by the distinction you keep missing

| Search keywords | Read | Do | Review |
|---|---|---|---|
| capacity, redundancy, power, shared dependency | [Shared power](../concepts/shared-power.md) | [Interactive tool](../tools/rack-power/README.md) or [paper task](../labs/51-power-failure/README.md) | [Questions](../practice-tests/power-and-dependencies-28.md), [Anki](../anki/power-and-dependencies.txt) |
| RTO, RPO, hot, warm, cold, recovery point | [Recovery sites](../concepts/recovery-sites.md) | [Candidate table](../labs/53-recovery-site-selection/README.md) | [Questions](../practice-tests/recovery-sites-30.md), [Anki](../anki/recovery-sites.txt) |
| ABAC, authorization, attributes, read, write | [Access decisions](../concepts/access-policy-decisions.md) | [Request records](../labs/55-access-policy/README.md) | [Questions](../practice-tests/access-policy-32.md) |
| worm, virus, Trojan, ransomware, rootkit, logic bomb | [Malware behaviors](../concepts/malware-behaviors.md) | [Staged cases](../labs/52-malware-evidence/README.md) | [Questions](../practice-tests/malware-evidence-29.md), [Anki](../anki/malware-evidence.txt) |

ABAC means attribute-based access control. RTO means recovery time objective; RPO means recovery point objective. Use the [domain contents](contents.md) for other topics and the [Anki directory](../anki/README.md) for import instructions.

## Make the next visit useful

Write your prediction before checking the answer. Mark a correct guess for review too. Record the deciding condition and change one input before repeating the task. Use the [learning-note format](hands-on-notes.md) to save your own result without claiming an unperformed lab.

These short activities and their scores do not establish exam readiness or complete objective coverage.

## Replay after the first access-policy quiz

Use the [changed-scenario worksheet](../labs/55-access-policy/README.md#practice-changed-scenarios) to compare six request pairs. Each pair flips one condition. Predict both outcomes, then run the [Python tool](../tools/access-policy/README.md) with its changed CSV and shuffled order. Use request-ID selection to revisit a pair you missed. This is additional partial SY0-701 4.6 practice, not a new exam-version mapping.
