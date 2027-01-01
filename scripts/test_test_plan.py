"""python3 scripts/test_test_plan.py"""
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("test-plan.py")
MAP = pathlib.Path(__file__).parent.parent / "templates" / "test-map.json"


def plan(*paths):
    out = subprocess.run([sys.executable, str(SCRIPT), str(MAP), "--paths", *paths], capture_output=True, text=True, check=True)
    return out.stdout.splitlines()


class TestPlan(unittest.TestCase):
    def test_every_change_gets_the_smoke_check(self):
        self.assertIn("smoke: the product starts, does its core job, and saves", plan("docs/notes.md"))

    def test_a_docs_change_runs_nothing_more(self):
        self.assertEqual(len(plan("docs/notes.md")), 2)

    def test_a_module_change_runs_its_module(self):
        self.assertIn("module tests: billing", plan("src/billing/invoice.py"))

    def test_a_critical_area_gets_its_complete_set(self):
        self.assertIn("complete set: saved data", plan("src/store/save.py"))

    def test_a_critical_area_still_runs_its_module(self):
        self.assertIn("module tests: store", plan("src/store/save.py"))

    def test_an_unmapped_path_runs_everything(self):
        self.assertIn("full suites", plan("tools/odd-script.sh"))

    def test_each_run_is_listed_once(self):
        runs = plan("src/store/a.py", "src/store/b.py")
        self.assertEqual(len(runs), len(set(runs)))

    def test_paths_come_from_standard_input_too(self):
        out = subprocess.run([sys.executable, str(SCRIPT), str(MAP)], input="src/payments/card.py\n", capture_output=True,
                             text=True, check=True)
        self.assertIn("complete set: payments", out.stdout.splitlines())

    def test_an_unreadable_map_says_so(self):
        out = subprocess.run([sys.executable, str(SCRIPT), "/nonexistent/map.json", "--paths", "x"], capture_output=True, text=True)
        self.assertEqual(out.returncode, 2)

    def test_shared_code_runs_everything(self):
        self.assertIn("full suites", plan("src/shared/types.py"))

    def test_a_file_outside_any_module_runs_everything(self):
        self.assertIn("full suites", plan("src/main.py"))

    def test_no_paths_is_an_error_not_a_small_plan(self):
        out = subprocess.run([sys.executable, str(SCRIPT), str(MAP)], input="\n", capture_output=True, text=True)
        self.assertEqual((out.returncode, out.stdout), (2, ""))

    def test_a_misshapen_map_says_so(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json") as f:
            f.write('{"rules": [{"path": ["src/*"]}]}')
            f.flush()
            out = subprocess.run([sys.executable, str(SCRIPT), f.name, "--paths", "src/a/b.py"], capture_output=True, text=True)
        self.assertEqual((out.returncode, out.stdout), (2, ""))


if __name__ == "__main__":
    unittest.main()
