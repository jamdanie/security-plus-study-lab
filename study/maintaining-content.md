# Check an update before sharing it

Work from an extracted or cloned copy of the repository. The commands below run locally without credentials or a hosted account. Python 3 and Node.js are required; the scripts use their standard libraries.

## Run the checks

From the repository root:

```sh
python scripts/check_study_content.py
python -m unittest discover -s tests -p test_check_study_content.py
python -m unittest discover -s tests -p test_access_policy.py
node tests/test_rack_power.cjs
node tests/test_rack_power_ui.cjs
```

On a system where the Python command is `python3`, substitute that name. A missing command means the corresponding runtime is unavailable; it is not a failed study result.

| Check | What it establishes | What it does not establish |
|---|---|---|
| Public Anki structure | Three nonempty fields per note, three notes per file, distinct fronts within each file, complete index links | Correct facts, useful distractors, or successful Anki rendering |
| Access-policy tests | Supplied decisions, time boundaries, attribute failures, CSV validation, and missed-ID feedback | Real device trust or enterprise authorization |
| Checker fixture tests | The checker rejects representative malformed files and index errors | Every possible malformed input |
| Rack calculation checks | Expected modeled load, dependency, boundary, and input behavior | Real electrical or service resilience |
| Rack DOM harness | Control events update feedback and reset modeled state | Real browser layout, keyboard behavior, or visual accessibility |

DOM means Document Object Model. The harness is a minimal substitute for checking event logic, not an actual browser.

## Fix a reported card problem

The checker prints a filename and line where possible. Each note must stay on one physical line, with actual tab characters separating Front, Back, and Tags. Use HTML `<br>` for display line breaks. Remove unintended tabs inside fields and check that no field is empty.

Keep each existing three-note set intact unless the change deliberately updates the format and documentation. When adding a new set, add its download link to [the Anki directory](../anki/README.md). Review technical accuracy separately and preview the import before publishing.

## Review the learner route

Open the topic from the [contents](contents.md), follow its explanation and activity, then attempt the related questions without the key. Check that setup, supplied assumptions, expected result, and evidence limits are clear. For a changed scenario, independently work out the answer.

The [study-checks workflow](../.github/workflows/study-checks.yml) runs these commands on pushes and pull requests. A configured workflow is not proof of a passing run; inspect the actual Actions result. No workflow here runs Steam games, live account administration, or real equipment.
