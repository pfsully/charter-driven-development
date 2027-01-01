"""python3 scripts/test_prototype_check.py"""
import importlib.util
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name("prototype-check.py")
STARTER = pathlib.Path(__file__).parent.parent / "templates" / "working-prototype.html"
spec = importlib.util.spec_from_file_location("prototype_check", SCRIPT)
prototype_check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prototype_check)
PAGE = STARTER.read_text(encoding="utf-8")


def found(old="", new=""):
    assert old in PAGE, f"the starter no longer contains {old!r}"
    return "\n".join(prototype_check.check(PAGE.replace(old, new, 1) if old else PAGE))


class TestPrototypeCheck(unittest.TestCase):
    def test_the_starter_passes(self):
        self.assertEqual(found(), "")

    def test_a_control_missing_from_the_facts(self):
        self.assertIn("<button id=extra>", found("</main>", '<button id="extra">Share</button></main>'))

    def test_a_role_or_handler_counts_as_a_control(self):
        self.assertIn("<div>", found("</main>", '<div role="switch"></div></main>'))
        self.assertIn("<span>", found("</main>", '<span onclick="x()">x</span></main>'))

    def test_a_test_helper_is_allowed(self):
        self.assertEqual(found("</main>", "<button data-prototype-tool>Fill in</button></main>"), "")

    def test_a_control_after_a_void_tag_is_still_outside(self):
        self.assertIn("<button>", found("</main>", '<img alt="" data-part="find"><button>x</button></main>'))

    def test_a_fact_with_no_control(self):
        self.assertIn('"bulk" is in the facts but nowhere', found(' data-part="bulk"', " data-prototype-tool"))

    def test_a_part_with_no_fact(self):
        self.assertIn('"share" is on the page but not in the facts', found("</main>", '<p data-part="share"></p></main>'))

    def test_a_stand_in_must_be_explained(self):
        self.assertIn("no note says how", found("Shown here, never sent. The product sends it"))

    def test_every_prototype_has_something_it_cannot_show(self):
        start, end = PAGE.index('"cannot_show": ['), PAGE.index('"try"')
        self.assertIn('"cannot_show" is empty', found(PAGE[start:end], '"cannot_show": [],\n  '))

    def test_the_label_does_not_depend_on_the_script(self):
        self.assertIn("label at the top is missing", found("Prototype, not the product"))

    def test_an_unknown_word_is_refused(self):
        self.assertIn('"first_release" must be one of', found('"first_release": "dimmed"', '"first_release": "soon"'))

    def test_approved_needs_a_record(self):
        self.assertIn('needs "approval"', found('"status": "draft"', '"status": "approved"'))

    def test_reaching_outside_the_page(self):
        self.assertIn("another site", found("</main>", '<img src="https://example.com/a.png" alt=""></main>'))
        self.assertIn("network", found("load('usual');\n}", "load('usual'); fetch('/x');\n}"))

    def test_a_placeholder_left_behind(self):
        self.assertIn("placeholder", found('"name": "Time-off requests"', '"name": "<screen>"'))

    def test_broken_facts(self):
        self.assertIn("missing or broken", found('"version": 1,', '"version": ,'))

    def test_exit_codes(self):
        run = lambda *paths: subprocess.run([sys.executable, str(SCRIPT), *paths], capture_output=True, text=True).returncode
        self.assertEqual((run(str(STARTER)), run(), run("/nonexistent.html")), (0, 2, 2))


if __name__ == "__main__":
    unittest.main()
