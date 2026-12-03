# 51. Power failure without losing the whole service

Two power feeds look reassuring. Now check what happens when one disappears. This fictional offline exercise supports partial SY0-701 3.4 study.

[Interactive version](../../tools/rack-power/README.md) · [Concept explanation](../../concepts/shared-power.md) · [Questions 28](../../practice-tests/power-and-dependencies-28.md)

## Supplied conditions

Use [devices.csv](devices.csv). Each feed, A and B, has a fictional usable capacity of 1,000 W. These capacities are exercise rules, not electrical sizing guidance. A device can use A, B, both, or neither. Dual-fed devices split their fixed demand equally in normal operation; after one feed fails, their full demand moves to the surviving feed instantly.

Service requires the database and at least one complete branch: sw1 with web1, or sw2 with web2. The two feeds are independent here. Treat a capacity violation as a failed scenario, without calculating trips. Test each feed failure separately, starting from the normal design each time.

```mermaid
flowchart TD
  S["Service available"] --> D["Database must be powered"]
  S --> E["At least one complete branch"]
  E --> P["Switch 1 and Web 1"]
  E --> Q["Switch 2 and Web 2"]
```

## Make a prediction

1. Put every device on both feeds. Calculate A and B demand normally and after A fails. Does the design meet all three scenarios?
2. Keep sw1/web1 on A, sw2/web2 on B, and db on both. Repeat the calculations for normal operation and each failure.
3. Move both switches to A and both web servers to B; keep db on both. Why can this fail even with enough surviving power capacity?
4. Identify a service dependency the passing design still has. Explain how a shared upstream power source would change the independence assumption.

Write each demand as a sum. A diagram alone does not show whether the surviving feed has room for the transferred load.

<details>
<summary>Worked answer</summary>

1. Total demand is 1,200 W. Normal dual-feed sharing gives 600 W per feed. With A failed, B must supply 1,200 W, exceeding 1,000 W. B failing gives the same result on A.
2. Each branch is 100 + 300 = 400 W. Normally each feed supplies one branch plus half the database: 400 + 200 = 600 W. After either failure, the surviving feed supplies its branch and the full database: 400 + 400 = 800 W. A complete branch and db remain powered.
3. After A fails, both switches lose power. After B fails, both web servers lose power. Neither outcome leaves a complete branch, even though the remaining demand fits.
4. There is still only one database. Its internal failure can stop the service despite both feeds working. A shared upstream supply could also disable both feeds in one incident; that failure is outside the independent-feed assumption.

</details>

## Change one fact

Reduce the fictional per-feed capacity to 750 W. The second design still works normally at 600 W per feed, but its 800 W failure demand now fails. The same wiring has a different result because the constraint changed.

Record this as paper or simulator work in your [learning notes](../../study/hands-on-notes.md). Don't label it a tested facility design.
