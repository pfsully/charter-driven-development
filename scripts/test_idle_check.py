"""python3 scripts/test_idle_check.py"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("idle-check.py")
NOW = 1_800_000_000


class IdleCheck(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = pathlib.Path(folder.name)
        self.history = self.root / "history.jsonl"

    def touch(self, name, minutes_ago, now=NOW):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch()
        for p in [path, *path.parents]:
            if p == self.root:
                break
            os.utime(p, (now - minutes_ago * 60,) * 2)

    def run_check(self, lanes, *options, now=NOW):
        (self.root / "lanes.json").write_text(json.dumps({"lanes": lanes}), encoding="utf-8")
        return subprocess.run([sys.executable, str(SCRIPT), str(self.root / "lanes.json"), "--history", str(self.history),
                               "--now", str(now), *options], capture_output=True, text=True)

    BUILD = {"name": "build", "state": "working", "watch": ["build"]}

    def test_a_lane_that_is_writing_is_quiet(self):
        self.touch("build/src/a.txt", 5)
        self.assertEqual(self.run_check([self.BUILD]).returncode, 0)

    def test_a_lane_that_stopped_writing_is_idle(self):
        self.touch("build/src/a.txt", 45)
        result = self.run_check([self.BUILD])
        self.assertEqual(result.returncode, 1)
        self.assertIn("no change for 45 min", result.stdout)

    def test_the_limit_itself_counts_as_idle(self):
        self.touch("build/a.txt", 30)
        self.assertEqual(self.run_check([self.BUILD]).returncode, 1)

    def test_one_busy_lane_does_not_hide_an_idle_one(self):
        self.touch("build/a.txt", 1)
        self.touch("tests.log", 90)
        result = self.run_check([self.BUILD, {"name": "tests", "state": "working", "watch": ["tests.log"]}])
        self.assertEqual(result.returncode, 1)
        self.assertIn("IDLE    tests", result.stdout)

    def test_waiting_needs_a_reason(self):
        self.touch("build/a.txt", 90)
        lane = {**self.BUILD, "state": "waiting"}
        self.assertEqual(self.run_check([lane]).returncode, 1)
        self.assertEqual(self.run_check([{**lane, "waiting_on": "the owner's approval"}]).returncode, 0)

    def test_a_lane_with_nothing_to_watch_is_not_a_pass(self):
        self.assertEqual(self.run_check([self.BUILD]).returncode, 1)

    def test_a_bad_lanes_file_is_an_error_not_a_pass(self):
        self.assertEqual(self.run_check([]).returncode, 2)
        self.assertEqual(self.run_check([{**self.BUILD, "state": "busy"}]).returncode, 2)

    def test_the_report_counts_one_stretch_once(self):
        self.touch("build/a.txt", 0)
        for minutes in (30, 60, 90):
            self.run_check([self.BUILD], now=NOW + minutes * 60)
        result = self.run_check([self.BUILD], "--report", "1.5", now=NOW + 90 * 60)
        self.assertEqual(result.returncode, 0)
        self.assertIn("build: idle at least 90 min in 1 stretch(es)", result.stdout)
        self.assertNotIn("NOT CHECKED", result.stdout)

    def test_the_report_leaves_out_time_before_its_window(self):
        self.touch("build/a.txt", 300)
        self.run_check([self.BUILD])
        self.assertIn("idle at least 60 min", self.run_check([self.BUILD], "--report", "1").stdout)

    def test_the_report_names_a_stretch_with_no_checks(self):
        self.touch("build/a.txt", 0)
        self.run_check([self.BUILD])
        result = self.run_check([self.BUILD], "--report", "8", now=NOW + 8 * 3600)
        self.assertIn("NOT CHECKED for 480 min", result.stdout)

    def test_the_template_is_a_valid_lanes_file(self):
        template = SCRIPT.parent.parent / "templates" / "lanes.json"
        result = self.run_check(json.loads(template.read_text(encoding="utf-8"))["lanes"])
        self.assertEqual(result.returncode, 1)
        self.assertIn("WAITING design", result.stdout)


if __name__ == "__main__":
    unittest.main()
