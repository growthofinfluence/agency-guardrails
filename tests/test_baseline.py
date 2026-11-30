import contextlib
import io
import json
import unittest
from collections import Counter

from agency_guardrails import baseline
from agency_guardrails.model import Finding

from tests.helpers import temp_tree
from tests.test_cli import CONFIG, EM, run


def f(path="a.md", rule="GR-STY-001", match=EM, line=1):
    return Finding(rule_id=rule, severity="error", message="m", path=path, line=line, match=match)


class BaselineModuleTest(unittest.TestCase):
    def test_round_trip_ignores_lines_and_counts_repeats(self):
        with temp_tree({}) as root:
            path = root / "b.json"
            path.write_text(baseline.render([f(line=3), f(line=9), f(path="b.md")]))
            data = json.loads(path.read_text())
            self.assertEqual(data["version"], 1)
            self.assertEqual([e["count"] for e in data["findings"]], [2, 1])
            known = baseline.load(str(path))
            new, hidden = baseline.filter_new([f(line=40), f(line=41), f(line=42), f(path="c.md")], known)
            self.assertEqual(hidden, 2)
            self.assertEqual([(x.path, x.line) for x in new], [("a.md", 42), ("c.md", 1)])

    def test_windows_paths_match(self):
        new, hidden = baseline.filter_new([f(path="site\\a.md")], Counter({("site/a.md", "GR-STY-001", EM): 1}))
        self.assertEqual((new, hidden), ([], 1))

    def test_bad_files(self):
        with temp_tree({"x.json": "{\"version\": 9, \"findings\": []}", "y.json": "not json", "z.json": "{\"version\": 1, \"findings\": [{\"rule\": 1}]}"}):
            for name in ("missing.json", "x.json", "y.json", "z.json"):
                with self.assertRaises(baseline.BaselineError):
                    baseline.load(name)


class BaselineCliTest(unittest.TestCase):
    FILES = {
        "guardrails.toml": CONFIG,
        "site/old.md": "# Old\n\nFast %s and cheap.\n" % EM,
    }

    def test_write_then_check_only_new(self):
        with temp_tree(self.FILES) as root:
            code, out, err = run("check", "--write-baseline", "guardrails-baseline.json", "site")
            self.assertEqual((code, out), (0, ""))
            self.assertIn("wrote 1 finding(s)", err)
            code, out, err = run("check", "--no-color", "--baseline", "guardrails-baseline.json", "site")
            self.assertEqual(code, 0, out)
            self.assertIn("1 finding(s) hidden", err)
            # the old line moves down and a new problem appears: only the new one fails
            (root / "site/old.md").write_text("# Old\n\nIntro.\n\nFast %s and cheap.\n" % EM)
            (root / "site/new.md").write_text("# New\n\nNew %s page.\n" % EM)
            code, out, _ = run("check", "--no-color", "--baseline", "guardrails-baseline.json", "site")
            self.assertEqual(code, 1)
            self.assertIn("site/new.md", out)
            self.assertNotIn("site/old.md", out)

    def test_bad_baseline_is_usage_error(self):
        with temp_tree(self.FILES):
            code, _, err = run("check", "--baseline", "nope.json", "site")
            self.assertEqual(code, 2)
            self.assertIn("baseline file not found", err)
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as ctx:
                run("check", "--baseline", "a.json", "--write-baseline", "b.json", "site")
            self.assertEqual(ctx.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
