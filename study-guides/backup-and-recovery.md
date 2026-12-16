# Backup and recovery: the copy exists. Can the service return?

A backup job says “successful.” That is useful evidence about the job, but the team still needs to recover the required data and make the service work.

Think through the recovery as a task: obtain a usable copy, restore what is needed, reconnect dependencies, and verify the functions people rely on.

## Two clocks, two questions

| Objective | Question | Fictional requirement |
|---|---|---|
| Recovery point objective (RPO) | How far back can the recovered data be? | No more than 30 minutes before disruption |
| Recovery time objective (RTO) | How long can recovery take? | Validated service within three hours |

A backup schedule is a plan. The usable recovery point and actual recovery duration are evidence to compare with that plan.

## Your turn: work backward and forward

The disruption starts at 10:00. Usable data is from 09:40. Validated service returns at 12:00. Does the result meet both requirements above?

<details>
<summary>Work through the answer</summary>

Yes under the supplied conditions. Work backward from 10:00 to 09:40: the data point is 20 minutes old, within the 30-minute RPO. Work forward from 10:00 to 12:00: recovery takes two hours, within the three-hour RTO.

Now change only the usable point to 09:00. Recovery time still passes, but the data point is too old. One passing measurement does not cancel the other failure.

</details>

## The missing piece might be outside the backup

A restored database may still need an identity service, application configuration, a license, or an encryption key. A restore test should check the required application functions as well as file recovery.

In a fictional exercise, the team restores an encrypted copy but cannot obtain its required key. Possessing that copy is not enough to recover the information.

## Compare copies by their exposure

Synchronization can carry deletions or unwanted edits to another location. Offline backups are disconnected from the active environment. Immutable storage restricts changes or deletion under its retention controls. Verify the actual access and retention rules; these properties are not interchangeable.

Test in an appropriate isolated environment. Record the usable data point, elapsed time, missing dependencies, and functional checks. Restoring service also does not undo information theft that occurred before the outage.

Try the [recovery-timeline exercise](../labs/08-recovery-objectives/README.md), then [choose a recovery site](../labs/53-recovery-site-selection/README.md). The [site-selection game](../resources/recovery-site-game.md) changes the requirements so you must decide again.

Sources: [NIST RPO](https://csrc.nist.gov/glossary/term/recovery_point_objective), [NIST RTO](https://csrc.nist.gov/glossary/term/recovery_time_objective), and [CISA StopRansomware Guide](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf). Examples are original. Partial SY0-701 3.4 practice; [exam map](../study/exam-alignment.md). [Six site questions](../practice-tests/recovery-sites-30.md) · [Recovery cards](../anki/backup-and-recovery.txt).
