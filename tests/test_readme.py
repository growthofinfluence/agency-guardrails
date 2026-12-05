"""The README rules table is generated from the registry and must stay in sync."""

import unittest
from pathlib import Path

from agency_guardrails import registry
from agency_guardrails.catalog import readme_rules_table, sync_readme

README = Path(__file__).resolve().parent.parent / "README.md"


class ReadmeTest(unittest.TestCase):
    def test_table_is_current(self):
        text = README.read_text(encoding="utf-8")
        self.assertEqual(text, sync_readme(text), "run python scripts/gen_rules_doc.py")

    def test_every_rule_has_a_row(self):
        table = readme_rules_table()
        for rule in registry.all_rules():
            self.assertIn("`%s`" % rule.id, table)

    def test_missing_markers_raise(self):
        with self.assertRaises(ValueError):
            sync_readme("no markers here")


if __name__ == "__main__":
    unittest.main()
