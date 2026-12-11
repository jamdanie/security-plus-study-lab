"""Fixtures test failures without modifying real cards."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("checker", Path(__file__).resolve().parents[1] / "scripts/check_study_content.py")
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class ContentChecks(unittest.TestCase):
    def run_fixture(self, text, index="[Cards](sample.txt)"):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "anki").mkdir()
            (root / "anki/sample.txt").write_text(text, encoding="utf-8")
            (root / "anki/README.md").write_text(index, encoding="utf-8")
            return checker.check_repository(root)

    @staticmethod
    def valid():
        return "".join(f"Question {n}\tAnswer {n}\ttopic\n" for n in range(3))

    def test_valid_import(self):
        self.assertEqual(self.run_fixture(self.valid()), ([], 1, 3))

    def test_missing_field(self):
        errors, _, _ = self.run_fixture(self.valid().replace("Answer 1", ""))
        self.assertTrue(any("nonempty" in error for error in errors))

    def test_extra_tab(self):
        errors, _, _ = self.run_fixture(self.valid().replace("Answer 1", "Answer\t1"))
        self.assertTrue(any("three nonempty" in error for error in errors))

    def test_duplicate_front(self):
        errors, _, _ = self.run_fixture(self.valid().replace("Question 2", "Question 1"))
        self.assertTrue(any("duplicate front" in error for error in errors))

    def test_wrong_note_count(self):
        errors, _, _ = self.run_fixture("Question\tAnswer\ttag\n")
        self.assertTrue(any("found 1" in error for error in errors))

    def test_missing_and_stale_index(self):
        errors, _, _ = self.run_fixture(self.valid(), "[Cards](absent.txt)")
        self.assertTrue(any("missing from index" in error for error in errors))
        self.assertTrue(any("file missing" in error for error in errors))

    def test_duplicate_index_entry(self):
        errors, _, _ = self.run_fixture(self.valid(), "[A](sample.txt) [B](sample.txt)")
        self.assertTrue(any("Duplicate card-file links" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
