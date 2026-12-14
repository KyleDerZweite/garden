import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from adopt import adopt


class Adoption(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.root = self.base / "plots"

    def test_local_clone_and_repeat_preserve_edits(self):
        repo = self.base / "fixture"
        subprocess.run(["git", "init", "-q", repo], check=True)
        (repo / "README.md").write_text("fixture")
        subprocess.run(["git", "-C", repo, "add", "."], check=True)
        subprocess.run(["git", "-C", repo, "-c", "user.name=Fixture",
                        "-c", "user.email=test@example.org", "commit", "-qm", "Init"],
                       check=True)
        with patch.dict(os.environ, GIT_CONFIG_COUNT="1",
                        GIT_CONFIG_KEY_0=f"url.{repo}.insteadOf",
                        GIT_CONFIG_VALUE_0="https://github.com/org/demo.git"):
            dest = adopt("https://github.com/Org/Demo.git", self.root)
        self.assertEqual(dest, self.root / "plot/demo")
        (dest / "README.md").write_text("local")
        self.assertEqual(adopt("org/demo", self.root), dest)
        self.assertEqual((dest / "README.md").read_text(), "local")
        subprocess.run(["git", "-C", dest, "remote", "set-url", "origin", "other"],
                       check=True)
        with self.assertRaises(ValueError):
            adopt("org/demo", self.root)

    def test_reject_unsafe_paths(self):
        self.root.mkdir()
        (self.root / "plot").symlink_to(self.base)
        for source in ("../repo", "org/..", "org/...git", "link/repo",
                       "https://example.org/org/repo", "org/a/b"):
            with self.subTest(source=source), self.assertRaises(ValueError):
                adopt(source, self.root)
