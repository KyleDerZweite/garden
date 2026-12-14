import tempfile
import unittest
from pathlib import Path

from context import inventory, report


class Context(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name) / "plots"

    def note(self, key):
        path = self.root / "context" / (key + ".md")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("A decision", encoding="utf-8")
        return path

    def test_empty_template_and_unknown_project(self):
        self.assertIn("No plots", report(inventory(self.root)))
        with self.assertRaises(ValueError):
            report(inventory(self.root), "../../secret")

    def test_context_survives_without_checkout(self):
        self.note("field/group/member")
        projects = inventory(self.root)
        self.assertEqual(list(projects), ["field/group/member"])
        self.assertIn("absent", report(projects))
        self.assertIn("A decision", report(projects, "member"))
        (self.root / "field/group/member").mkdir(parents=True)
        self.assertIn("present", report(inventory(self.root)))

    def test_ambiguous_names_require_full_key(self):
        self.note("plot/demo")
        (self.root / "bed/demo").mkdir(parents=True)
        projects = inventory(self.root)
        with self.assertRaisesRegex(ValueError, "bed/demo, plot/demo"):
            report(projects, "demo")
        self.assertIn("A decision", report(projects, "plot/demo"))
        self.assertIn("Add context", report(projects, "bed/demo"))

    def test_field_checkout_is_not_a_group_of_projects(self):
        field = self.root / "field/product"
        (field / "src").mkdir(parents=True)
        (field / ".git").touch()
        self.assertEqual(list(inventory(self.root)), ["field/product"])

    def test_symlinks_are_not_context(self):
        path = self.note("pot/demo")
        (path.parent / "other.md").symlink_to(path)
        (self.root / "context/plot").symlink_to(path.parent)
        self.assertEqual(list(inventory(self.root)), ["pot/demo"])
