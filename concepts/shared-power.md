# Two power feeds: what still needs checking?

A spare path helps only if the remaining equipment can carry the required service. Ask what survives, what load moves, and which shared dependencies remain.

## The easy-to-miss calculation

Suppose two feeds share 1,200 W equally. Each supplies 600 W normally. If every device transfers to the surviving feed after a failure, that feed must supply 1,200 W. A 1,000 W usable limit would be exceeded even though normal demand looked comfortable.

The [rack challenge](../tools/rack-power/README.md) lets you compare this with a design that loses one web branch while retaining another. Keeping the required service working can involve retaining a sufficient subset of equipment. The service requirement decides which subset is enough.

| Observation | What it establishes | What still needs checking |
|---|---|---|
| Two power connectors are present | Two connectors exist | Where they lead and whether supplies are independent |
| Demand fits in normal operation | The normal modeled load fits | Demand after transfer or component failure |
| One web server remains powered | That device has power | Its switch, database, and other service dependencies |
| A simplified simulation passes | Its stated conditions were met | Real transfer behavior, runtime, capacity, and functional service checks |

## UPS and generator are different jobs

An uninterruptible power supply (UPS) can bridge a loss of primary power so a system can shut down in an orderly way or transition to a longer-term supply. NIST SP 800-53 control PE-11 describes this purpose. A generator can support longer operation, but its presence alone does not show that power is uninterrupted during startup or transfer. Runtime and transfer behavior need evidence for the actual design.

The challenge does not model a UPS, generator, batteries, cooling, or real wiring. Its feed capacity values are invented study conditions.

## Check your understanding

A normal test shows 600 W on each of two feeds. Is that enough evidence to say either feed can fail safely?

<details>
<summary>Answer</summary>

No. Calculate transferred demand, check the surviving capacity, and verify that a complete service path remains. Normal readings alone do not establish those results.

</details>

## Connect it to the exam

SY0-701 3.4 includes resilience and recovery, including capacity and power topics. This is one small practice area within Domain 3, which has an 18% blueprint weight. That percentage does not say how many questions will mention UPS devices or feeds.

Try the [offline exercise](../labs/51-power-failure/README.md), then [six original questions](../practice-tests/power-and-dependencies-28.md). Explain why a tempting option fails the stated requirement.

Sources: [NIST SP 800-53 Rev. 5, PE-11](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) and [official SY0-701 objectives, version 5.0](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/0f9b974d3b1837fe85ab8e6553f4d623/CompTIA-Security-Plus-SY0-701-Exam-Objectives.pdf). Calculations and challenge scenarios are original examples.
