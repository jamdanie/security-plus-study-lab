# Failure-path traffic game

Use paper tokens to see why a green service indicator does not prove filtering still works.

[Case records and worked answers](../labs/54-failure-paths/README.md) · [Concept explanation](../concepts/failure-modes.md)

## Set up

Draw three areas: guest network, security control, and services. Make two request tokens: “approved web” and “prohibited administration.” Draw a standby control and a bypass on separate pieces of paper so you can swap the active route.

The policy allows only the approved web request. Use the four independent cases in the supplied CSV. No physical network or paid software is required.

## Play four rounds

| Round | Reveal this path | Your task |
|---|---|---|
| A | Primary fails; unfiltered bypass carries requests | Move both tokens and name the lost enforcement |
| B | Primary fails; affected path forwards nothing | Stop the tokens and identify the availability consequence |
| C | Primary fails; standby enforces the supplied policy | Move only the allowed token and identify what to verify |
| D | Passive sensor fails; original filter remains | Keep forwarding decisions and remove the sensor's observation token |

Before opening the exercise key, state the two request outcomes and one consequence. Award one point for each correct request outcome and one for a supported consequence, up to 12 points across four rounds. This is an explanation game score, not an exam readiness measure.

## Add a surprise

For C, replace the standby's policy card with “permits administration.” Ask whether failover happened and whether the security requirement was met. The answers can differ.

For A, add an independent application permission check. Ask what a network bypass proves about application authorization. Don't assume every later control disappears when one component fails.

## Pair with a simulator

During an optional [Steam data center session](steam-data-center-games.md), pause and sketch a service path you can actually observe. Place these fictional policy cards beside the sketch and discuss the failure cases.

The bypass, standby filtering, and passive monitoring behavior come from this paper scenario. This activity does not claim a Steam game implements those features. Do not label a cable animation as evidence that a real firewall policy passed.

For a different interactive exercise, try the repo's [local rack power challenge](../tools/rack-power/README.md). Finish this route with [six failure-mode questions](../practice-tests/failure-modes-31.md). Partial exam connection: SY0-701 3.2.
