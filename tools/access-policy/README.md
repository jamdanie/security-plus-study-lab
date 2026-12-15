# Access-policy feedback tool

Run the existing [eight-request worksheet](../../labs/55-access-policy/README.md) as a small offline Python exercise. It uses fictional records and makes no network calls or account changes.

## Setup and first run

Download and extract the repository, then open a terminal in its root folder. Use Python 3. No additional packages are required.

```sh
python tools/access-policy/check_requests.py
python tools/access-policy/check_requests.py --quiz
```

Use `python3` if that is your system's Python command. The first command prints each decision and its reasons. Quiz mode shows a request, accepts your prediction, and then explains the decision. It reports missed request IDs and a first-attempt score. By default it does not save progress, and no score predicts an exam result.

The unchanged supplied data allows **A and C**. The other requests fail different conditions. All identities are assumed authenticated; the exercise evaluates authorization only.

## Practice selected requests

Use the missed IDs printed by a quiz to choose a smaller drill:

```sh
python tools/access-policy/check_requests.py --quiz --ids D,F,H
```

IDs are case-sensitive, must exist in the loaded CSV, and must not repeat. The tool follows your requested order and scores only the selected requests. For another CSV, combine `--data my-requests.csv` with `--ids`. Unknown, blank, or duplicate IDs produce an input error instead of silently changing the drill.

## Retry misses in the same session

```sh
python tools/access-policy/check_requests.py --quiz --retry-missed
python tools/access-policy/check_requests.py --quiz --ids A,D,F --retry-missed
```

After the first round, the tool repeats only missed requests once. The original score stays unchanged; the retry has its own denominator and score. A perfect first round skips the retry. If you still miss a request, its ID remains in the retry review list.

The retry repeats the same cases after showing explanations, so a better score may reflect answer memory. Change one fact in a working CSV afterward and explain the new result. Neither score predicts exam readiness, and progress is saved only when you request a session report.

## Shuffle the practice order

```sh
python tools/access-policy/check_requests.py --quiz --shuffle
python tools/access-policy/check_requests.py --quiz --ids A,D,F --shuffle --seed 42 --retry-missed
```

Selection happens first; shuffling changes the order of the selected requests without changing their attributes or answers. An integer seed repeats the order for the same input and Python environment. Omit the seed for a fresh randomized order; a random order can occasionally match an earlier one.

`--seed` requires `--shuffle`. Retry still contains only first-attempt misses. Shuffling reduces reliance on case order but does not create new questions or establish exam readiness.

## Try fresh paired scenarios

Use the [12 changed requests and worked pair key](../../labs/55-access-policy/README.md#practice-changed-scenarios) after the original set. Each pair changes one condition while retaining the same policy. This gives you new inputs without requiring a new account or live system.

## Save a completed session for later review

```sh
python tools/access-policy/check_requests.py --quiz --retry-missed --report session-01.json
```

This optional local JSON file records the request IDs in practice order, first-attempt total and correct count, missed IDs, and a separately scored retry if one occurred. A skipped retry is null, not a fabricated perfect score. Format version 1 identifies the report layout.

The report does not copy request attributes or credentials. Custom request IDs can still contain personal information: keep reports local and do not publish identifying IDs. The export makes no network calls.

Use the saved missed IDs with `--ids A,D,F` in a later session using the same CSV. IDs refer to that dataset and can describe different requests if you edit it; the report is not a snapshot of the CSV. Keep your study input consistent when comparing results.

Choose a new filename for every export. Existing reports are never overwritten. The parent folder must already exist. If a session is interrupted, no new report is saved. Delete reports when you no longer need them; there is no account or service to clean up.

## Change one fact

Copy `labs/55-access-policy/requests.csv` to your own working file. Change C's requested rack to R2 and predict its new decision.

```sh
python tools/access-policy/check_requests.py --data my-requests.csv --quiz
```

C should now be denied for the rack mismatch. Restore the original value in your working copy and change only its action to write; it should be denied for the action. Multiple failing conditions produce multiple reasons.

The policy requires operator role, managed device, matching nonempty rack assignment, read action, and a whole policy-clock hour from 9 through 16. Unknown attributes are denied. This is a fixed author-created policy, not an implementation of an enterprise identity service.

## Troubleshooting and cleanup

- A missing Python command means the runtime is unavailable; use the paper worksheet if you cannot install it.
- A file-not-found error means the path or extracted directory is wrong. Run from the repository root or provide the correct data path.
- A CSV header error means the seven columns must match the supplied file, including order.
- Use unknown rather than leaving a required CSV field blank. The loader rejects malformed records; the evaluator denies unknown required values.
- Press Ctrl+C to end a quiz. No learner progress is saved.
- Delete your temporary working CSV when finished. No accounts, permissions, or services need restoring.

The program trusts the supplied attributes as exercise facts. It does not validate device enrollment, revoke sessions, model competing policies, or prove a real service enforces access.

Partial exam connection: existing **SY0-701 4.6** study. This mapping is not a claim of SY0-801 objective coverage. [Concept and sources](../../concepts/access-policy-decisions.md) · [Six original review questions](../../practice-tests/access-policy-32.md) · [Paper game](../../resources/access-policy-game.md)
