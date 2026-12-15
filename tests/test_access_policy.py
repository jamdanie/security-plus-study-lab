import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("policy", ROOT / "tools/access-policy/check_requests.py")
policy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(policy)


class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.base = dict(request_id="A", role="operator", device="managed", assigned_rack="R1", requested_rack="R1", action="read", policy_hour="9")

    def test_supplied_answer_key(self):
        rows = policy.load_requests(ROOT / "labs/55-access-policy/requests.csv")
        self.assertEqual([r["request_id"] for r in rows if policy.evaluate(r)[0]], ["A", "C"])

    def test_time_boundaries(self):
        for hour, expected in [("8", False), ("9", True), ("16", True), ("17", False)]:
            self.assertEqual(policy.evaluate(dict(self.base, policy_hour=hour))[0], expected)

    def test_invalid_hours_fail_closed(self):
        for hour in ["", "nine", "9.5", "-1", "24", "NaN"]:
            allowed, reasons = policy.evaluate(dict(self.base, policy_hour=hour))
            self.assertFalse(allowed)
            self.assertTrue(any("whole hour" in reason for reason in reasons))

    def test_each_attribute_can_deny(self):
        for change in [dict(role="visitor"), dict(device="unknown"), dict(requested_rack="R2"), dict(action="write")]:
            self.assertFalse(policy.evaluate(dict(self.base, **change))[0])

    def test_missing_attributes_deny(self):
        self.assertFalse(policy.evaluate({})[0])

    def test_feedback_lists_all_failures(self):
        _, reasons = policy.evaluate(dict(self.base, role="visitor", device="unknown", action="write"))
        self.assertEqual(len(reasons), 3)

    def test_quiz_tracks_missed_ids(self):
        answers = iter(["invalid", "deny"])
        output = []
        missed = policy.run([self.base], quiz=True, ask=lambda _: next(answers), emit=output.append)
        self.assertEqual(missed, ["A"])
        self.assertTrue(any("0/1" in line for line in output))
        self.assertTrue(any("all five" in line for line in output))

    def test_targeted_selection_preserves_requested_order(self):
        rows = [self.base, dict(self.base, request_id="B")]
        self.assertEqual([row["request_id"] for row in policy.select_requests(rows, "B, A")], ["B", "A"])
        self.assertEqual(policy.select_requests(rows), rows)

    def test_targeted_selection_rejects_bad_ids(self):
        for ids in ["", "A,A", "A,", "Z", "a"]:
            with self.assertRaises(ValueError):
                policy.select_requests([self.base], ids)

    def test_selected_quiz_has_selected_denominator(self):
        output = []
        rows = policy.select_requests([self.base, dict(self.base, request_id="B")], "A")
        policy.run(rows, quiz=True, ask=lambda _: "allow", emit=output.append)
        self.assertTrue(any("1/1" in line for line in output))

    def test_retry_keeps_first_score_and_repeats_only_misses(self):
        rows = [self.base, dict(self.base, request_id="B", role="visitor")]
        answers = iter(["deny", "deny", "allow"])
        output, prompts = [], []
        def ask(prompt):
            prompts.append(prompt)
            return next(answers)
        self.assertEqual(policy.run_session(rows, quiz=True, retry=True, ask=ask, emit=output.append), (["A"], []))
        self.assertEqual(len(prompts), 3)
        self.assertIn("First-attempt score: 1/2", output)
        self.assertIn("Retry score: 1/1", output)

    def test_retry_can_still_have_misses(self):
        answers = iter(["deny", "deny"])
        self.assertEqual(policy.run_session([self.base], quiz=True, retry=True, ask=lambda _: next(answers), emit=lambda _: None), (["A"], ["A"]))

    def test_perfect_round_does_not_prompt_retry(self):
        calls, output = [], []
        def ask(prompt):
            calls.append(prompt)
            return "allow"
        policy.run_session([self.base], quiz=True, retry=True, ask=ask, emit=output.append)
        self.assertEqual(len(calls), 1)
        self.assertTrue(any("No retry needed" in line for line in output))

    def test_retry_requires_quiz(self):
        with self.assertRaises(SystemExit) as result:
            policy.main(["--retry-missed"])
        self.assertEqual(result.exception.code, 2)

    def test_shuffle_is_reproducible_without_mutating_source(self):
        rows = [dict(self.base, request_id=str(n)) for n in range(12)]
        before = list(rows)
        one = policy.order_requests(rows, shuffle=True, seed=42)
        two = policy.order_requests(rows, shuffle=True, seed=42)
        self.assertEqual(one, two)
        self.assertEqual(rows, before)
        self.assertCountEqual(one, rows)
        self.assertNotEqual(one, rows)

    def test_no_shuffle_retains_selected_order(self):
        rows = [self.base, dict(self.base, request_id="B")]
        selected = policy.select_requests(rows, "B,A")
        self.assertEqual(policy.order_requests(selected), selected)

    def test_shuffled_quiz_keeps_correct_answers(self):
        rows = [self.base, dict(self.base, request_id="B", role="visitor")]
        ordered = policy.order_requests(rows, shuffle=True, seed=2)
        answers = iter("allow" if policy.evaluate(row)[0] else "deny" for row in ordered)
        self.assertEqual(policy.run(ordered, quiz=True, ask=lambda _: next(answers), emit=lambda _: None), [])

    def test_seed_requires_shuffle(self):
        with self.assertRaises(SystemExit) as result:
            policy.main(["--seed", "42"])
        self.assertEqual(result.exception.code, 2)

    def test_changed_scenario_answer_key(self):
        rows = policy.load_requests(ROOT / "labs/55-access-policy/changed-requests.csv")
        self.assertEqual(len(rows), 12)
        self.assertEqual([r["request_id"] for r in rows if policy.evaluate(r)[0]], ["J1", "K1", "L1", "M1", "N1", "P1"])

    def test_changed_pairs_flip_exactly_one_condition(self):
        rows = policy.load_requests(ROOT / "labs/55-access-policy/changed-requests.csv")
        for index in range(0, len(rows), 2):
            before, after = rows[index:index + 2]
            changes = [key for key in policy.FIELDS[1:] if before[key] != after[key]]
            self.assertEqual(len(changes), 1)
            self.assertTrue(policy.evaluate(before)[0])
            allowed, reasons = policy.evaluate(after)
            self.assertFalse(allowed)
            self.assertEqual(len(reasons), 1)

    def test_report_keeps_first_and_retry_scores_separate(self):
        rows = [self.base, dict(self.base, request_id="B")]
        report = policy.build_report(rows, ["A"], [], True)
        self.assertEqual(report["first_attempt"], {"total": 2, "correct": 1, "missed_ids": ["A"]})
        self.assertEqual(report["retry"], {"total": 1, "correct": 1, "missed_ids": []})
        self.assertEqual(report["request_ids"], ["A", "B"])
        self.assertNotIn("role", str(report))

    def test_report_without_retry_or_misses_has_no_retry_score(self):
        self.assertIsNone(policy.build_report([self.base], ["A"], [], False)["retry"])
        self.assertIsNone(policy.build_report([self.base], [], [], True)["retry"])

    def test_report_round_trip_and_no_overwrite(self):
        import json
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "session.json"
            report = policy.build_report([self.base], ["A"], ["A"], True)
            policy.save_report(path, report)
            original = path.read_text(encoding="utf-8")
            self.assertEqual(json.loads(original), report)
            with self.assertRaises(FileExistsError):
                policy.save_report(path, {})
            self.assertEqual(path.read_text(encoding="utf-8"), original)

    def test_report_requires_quiz(self):
        with self.assertRaises(SystemExit) as result:
            policy.main(["--report", "unused.json"])
        self.assertEqual(result.exception.code, 2)

    def test_reject_malformed_csv(self):
        header = ",".join(policy.FIELDS) + "\n"
        row = "A,operator,managed,R1,R1,read,9\n"
        for content in ["wrong,header\n", header, header + row + row, header + "A,operator\n"]:
            with tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / "cases.csv"
                path.write_text(content, encoding="utf-8")
                with self.assertRaises(ValueError):
                    policy.load_requests(path)


if __name__ == "__main__":
    unittest.main()
