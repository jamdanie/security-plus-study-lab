# Secure baselines: changed compared with what?

A server's remote-support setting is on. Is that a problem?

You need a reference before answering. Perhaps the service requires it, perhaps someone enabled it for a repair, or perhaps it is an unapproved change. The setting alone does not tell you which explanation fits.

A baseline configuration is an approved, documented reference. A security baseline records settings that support the system's security requirements.

## Keep the terms attached to an action

| Term | Think of the task |
|---|---|
| Baseline | Record the approved configuration you will compare against |
| Hardening | Reduce unnecessary exposure through configuration and other protections |
| Configuration drift | Find where current settings differ from the reference |
| Change control | Review, approve, test, and document a change |
| Exception | Document a permitted departure and its conditions |

Drift tells you something changed. It does not automatically identify an attack or justify immediately flipping a production setting.

## Work the fictional support case

The baseline says remote support is disabled. An approved exception permits it until 18:00, but only while logging is enabled. At 16:00 you find remote support on and logging off.

The clock is inside the window. The exception still fails its logging condition.

<details>
<summary>What should the explanation include?</summary>

Compare against the correct baseline version, identify the exception and unmet condition, assess the impact, and coordinate a correction with the responsible owner. Verify the result afterward. Do not edit the reference just to make the comparison pass.

</details>

## What belongs in the reference?

Record the system role, software version, setting, approved value, verification method, and approval information. A shared workstation and an application server can have different requirements. Applying the wrong reference can interrupt work the system is supposed to support.

## Change one fact

Logging is now enabled, but it is 18:30. Does the earlier approval still cover the setting? No: the time condition is no longer satisfied. Check all conditions rather than remembering only that an approval existed.

Try the [configuration-drift exercise](../labs/07-configuration-drift/README.md), then the [exception review](../labs/38-exception-review/README.md). Tell a reviewer which requirement failed and what evidence would demonstrate a correction.

Sources: [NIST baseline configuration](https://csrc.nist.gov/glossary/term/baseline_configuration), [common secure configuration](https://csrc.nist.gov/glossary/term/common_secure_configuration), and [configuration settings](https://csrc.nist.gov/glossary/term/configuration_settings). Scenario values are fictional. Partial SY0-701 1.3 and 4.1 practice.
