# Rack power challenge

Move equipment between two fictional power feeds and compare normal operation with either feed failing. No Steam purchase, account, installation, or server is needed beyond downloading the files and using a browser.

## Open it

1. Download this repository as a ZIP from GitHub's Code menu, then extract it.
2. Open `tools/rack-power/index.html` from the extracted folder. Keep `app.js` beside it. GitHub's source preview does not run the challenge.
3. Read the rules, predict a change, then choose feeds from the drop-downs. The result table updates automatically.
4. Aim for three passing rows. Explain your reasoning before revealing the solution.

Progress resets when the page reloads. The challenge makes no network requests and stores no learner data. If scripts are unavailable, use the [paper exercise and CSV](../../labs/51-power-failure/README.md).

## What to try

| Round | Try | Explain |
|---|---|---|
| 1 | Keep the starting assignments | Why does putting everything on A fail? |
| 2 | Connect everything to both feeds | Why does normal balance fail to prove failover capacity? |
| 3 | Keep one complete web branch on each feed and dual-feed the database | Which demand moves when one feed fails? |
| 4 | Put both switches on A and both web servers on B | Why can normal operation pass while both failure tests fail? |

The model uses fixed watt demands, equal sharing for dual-fed devices, instantaneous transfer, and independent feeds. A capacity violation fails the scenario; it does not calculate breaker behavior. There is no battery-runtime, startup-current, cooling, generator, or physical-wiring model. The database remains a single service dependency even when it has two feeds.

## Exam connection and review

This author-created exercise supports part of SY0-701 3.4: resilience, capacity, and power dependencies. Domain 3 has an 18% weight in the linked objectives; 18% is not the weight of power questions. See the [concept explanation](../../concepts/shared-power.md), [six review questions](../../practice-tests/power-and-dependencies-28.md), and [three Anki cards](../../anki/power-and-dependencies.txt).

[Official SY0-701 objectives, version 5.0](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/0f9b974d3b1837fe85ab8e6553f4d623/CompTIA-Security-Plus-SY0-701-Exam-Objectives.pdf) · [Optional Steam alternatives](../../resources/steam-data-center-games.md)

## Verify the calculations

With Node.js installed, run from the repository root:

```sh
node tests/test_rack_power.cjs
```

The dependency-free checks cover load sharing, independent failures, exact capacity limits, crossed service paths, database loss, and invalid inputs. They check calculation behavior, not browser appearance or real equipment.
