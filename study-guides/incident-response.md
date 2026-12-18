# Incident response: limit harm and keep useful evidence

The study-center dashboard reports an unusual sign-in. One person wants to rebuild the workstation immediately; another wants to ignore it because the user is busy. Before choosing either, work out what is known and what the response team is trying to accomplish.

An alert is a signal to assess. An incident determination requires context and the organization's criteria. A suspicious login alone does not establish the full scope of a compromise.

## Know the purpose of each action

| Action | Purpose | Example |
|---|---|---|
| Preparation | Make response possible before an incident | Assign authority, contacts, logging, and playbooks |
| Detection and analysis | Establish what happened and assess scope | Correlate an alert with identity and host evidence |
| Containment | Limit continuing harm or spread | Isolate an affected endpoint through an approved process |
| Eradication | Remove the cause or foothold | Remove persistence and address the exploited weakness |
| Recovery | Restore validated operations | Restore service, test it, and monitor for recurrence |
| Lessons learned | Improve future prevention and response | Assign and verify a fix for a response gap |

These are useful study distinctions, not a claim that every framework uses the same linear phases. Response may loop as evidence changes. NIST SP 800-61 Revision 3 integrates incident response with the Cybersecurity Framework (CSF) 2.0 rather than simply repeating older phase diagrams.

## Preserve evidence while responding

Record times, actions, systems, decision makers, and evidence handling. Use the approved response process. Isolation can reduce spread, but turning off or rebuilding a system can destroy volatile or disk evidence. Balance urgent harm reduction and preservation with the authorized response team.

Chain of custody documents evidence handling and transfers. Hashes support checking whether collected bytes changed; they do not replace the handling record or prove how evidence was collected.

## Do not confuse containment with recovery

Disconnecting an affected workstation can contain communication without removing malware. Restoring a file can improve availability without closing the original access path. Validate the cause, required fixes, and service operation before declaring recovery complete.

Try the [sign-in evidence exercise](../labs/05-sign-in-log-review/README.md) and [practice set 2](../practice-tests/foundations-02.md).

## Use the next-action requirement

Choose an action based on what the response lead is trying to achieve now. Limiting spread, removing persistence, restoring operation, and collecting evidence are related tasks with different immediate purposes.

### Try it without the answer

A device is isolated but its persistence mechanism remains. Has isolation established eradication?

<details>
<summary>Explanation</summary>

No. Isolation can contain communication without removing the foothold. Investigate and address the cause before validating recovery.

</details>


## At the study center: write the next handoff

In this fictional update, an endpoint has been isolated through the approved response process. The team confirms that a persistence mechanism remains on it. The manager asks, “Can we call this cleaned up?”

Write a two-sentence handoff before opening the answer. Include the action completed, its immediate purpose, and what remains unresolved.

<details>
<summary>One supported handoff</summary>

“The endpoint was isolated to limit its communication. Persistence remains, so investigation and removal are still required before the team validates recovery.”

Isolation supports containment here. It does not establish eradication, and the supplied facts do not establish that other systems are unaffected.

</details>

Change the update: the service is restored and functional tests pass, but the original access path remains open. Explain why service recovery and closing the access path still need separate evidence.

Try the [evidence-handoff exercise](../labs/40-evidence-handoff/README.md). Keep the observed facts separate from your explanation of the cause.

## Source

[NIST SP 800-61 Revision 3: Incident Response Recommendations and Considerations for Cybersecurity Risk Management](https://csrc.nist.gov/pubs/sp/800/61/r3/final).
