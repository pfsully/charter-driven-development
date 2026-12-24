"""python3 scripts/test_backlog_check.py"""
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("backlog-check.py")


class BacklogCheck(unittest.TestCase):
    def run_check(self, specs, plan, backlog="", done=""):
        with tempfile.TemporaryDirectory() as folder:
            root = pathlib.Path(folder)
            (root / "specs").mkdir()
            for name, text in specs.items():
                (root / "specs" / name).write_text(text, encoding="utf-8")
            for name, text in {"plan.md": plan, "backlog.md": backlog, "done.md": done}.items():
                (root / name).write_text(text, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--specs", "specs", "--plan", "plan.md", "--backlog", "backlog.md", "--done", "done.md",
                 "--today", "2026-02-01"], cwd=root, capture_output=True, text=True)
        sections, name = {}, None
        for line in result.stdout.splitlines():
            if line.startswith("- "):
                sections.setdefault(name, []).append(line)
            elif ": " in line:
                name = line.split(",")[0].split(":")[0]
        return result, sections

    LIVE = "<!-- live -->\n| Mon | {} |\n<!-- /live -->\n"

    def test_an_approval_nobody_scheduled_is_listed(self):
        result, sections = self.run_check({"a.md": "# W1 Export\n**Status: Approved** 2026-01-02\n"}, self.LIVE.format("W2"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("W1", sections["APPROVED"][0])

    def test_a_scheduled_approval_is_quiet(self):
        result, _ = self.run_check({"a.md": "# W1 Export\n**Status: Approved** 2026-01-02\n"}, self.LIVE.format("W1"))
        self.assertEqual(result.returncode, 0)

    def test_a_mention_in_an_old_table_schedules_nothing(self):
        result, _ = self.run_check({"a.md": "# W1 Export\n**Status: Approved** 2026-01-02\n"}, self.LIVE.format("W2") + "Last week: W1\n")
        self.assertEqual(result.returncode, 1)

    def test_a_plan_with_no_live_markers_is_warned_about(self):
        result, _ = self.run_check({"a.md": "# W1 Export\n**Status: Approved** 2026-01-02\n"}, "W1")
        self.assertIn("WARNING", result.stdout)

    def test_a_range_is_checked_item_by_item(self):
        _, sections = self.run_check({"a.md": "# W1–W3 Export\n**Approved** (2026-01-02). Was a draft\n"}, self.LIVE.format("W1, W2"))
        self.assertIn("no place: W3", sections["APPROVED"][0])

    def test_an_open_row_of_its_own_beats_a_closed_row_that_mentions_it(self):
        _, sections = self.run_check(
            {"a.md": "# W1 Templates (CAP-7)\n**Status: Approved** 2026-01-02\n"}, self.LIVE.format("W2"),
            done="| CAP-7 | Open a template | Proposed |\n| CAP-8 | A shelf for W1 | Built |\n")
        self.assertIn("W1", sections["ONLY AN OPEN ROW"][0])

    def test_a_plural_range_places_each_item(self):
        result, _ = self.run_check({"a.md": "# ADR 0051: Storage\n**Status: Accepted** 2026-01-02\n"}, self.LIVE.format("ADRs 0050–0052"))
        self.assertEqual(result.returncode, 0)

    def test_a_partly_built_capability_is_listed_until_the_plan_names_it(self):
        rows = "| CAP-7 | Mix live | Partly built: no solo yet |\n"
        result, sections = self.run_check({}, self.LIVE.format("W2"), done=rows)
        self.assertEqual(result.returncode, 1)
        self.assertIn("CAP-7", sections["PARTLY BUILT"][0])
        result, _ = self.run_check({}, self.LIVE.format("CAP-7"), done=rows)
        self.assertEqual(result.returncode, 0)

    def test_not_built_yet_is_not_done(self):
        _, sections = self.run_check({"a.md": "# W1 Export\n**Status: Approved** 2026-01-02\n"}, self.LIVE.format("W2"),
                                     done="| W1 | Export | not yet built |\n")
        self.assertIn("ONLY AN OPEN ROW", sections)

    def test_a_closed_row_is_a_claim_to_check(self):
        result, sections = self.run_check({"a.md": "# W1 Export\n**Status: Approved** 2026-01-02\n"}, self.LIVE.format("W2"),
                                          done="| W1 | Export | Built |\n")
        self.assertEqual(result.returncode, 0)
        self.assertIn("W1", sections["CLAIMED DONE"][0])

    def test_an_old_draft_is_waiting_and_a_missing_status_is_named(self):
        _, sections = self.run_check({"a.md": "# W1 Export\n**Status: Draft** 2026-01-02\n", "b.md": "# W2 Print\n"}, self.LIVE.format("W9"))
        self.assertIn("W1", sections["WAITING ON AN ANSWER for more than 7 days"][0])
        self.assertIn("b.md", sections["NO READABLE STATUS LINE"][0])

    def test_a_missing_file_is_an_error_not_a_pass(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "--specs", "/nowhere", "--plan", "/nowhere"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
