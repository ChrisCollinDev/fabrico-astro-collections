"""Release-boundary tests: portable contents, reproducibility and forbidden local files."""
from __future__ import annotations
import hashlib
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from package_release import build
from repo_lib import distribution_files


class ReleaseTests(unittest.TestCase):
    def test_zip_is_reproducible_and_has_all_skill_assets(self):
        with tempfile.TemporaryDirectory() as temporary:
            out = Path(temporary)
            first, first_hash, _ = build(ROOT, out / "one")
            second, second_hash, _ = build(ROOT, out / "two")
            self.assertEqual(first_hash, second_hash)
            self.assertEqual(hashlib.sha256(first.read_bytes()).hexdigest(), second_hash)
            with zipfile.ZipFile(second) as archive:
                names = archive.namelist()
                self.assertEqual(len([n for n in names if n.endswith("/SKILL.md")]), 7)
                self.assertIn("fabrico-astro-collections/skills/astro-build/assets/starter/package-lock.json", names)
                self.assertIn("fabrico-astro-collections/.github/workflows/ci.yml", names)
                mode = archive.getinfo("fabrico-astro-collections/install.sh").external_attr >> 16
                self.assertTrue(mode & 0o111)
                self.assertIsNone(archive.testzip())

    def test_release_allowlist_omits_secrets_dependencies_and_local_outputs(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for relative in ["README.md", "skills/test/SKILL.md", ".env", "credentials.json",
                             ".git/config", "skills/test/node_modules/dependency/index.js",
                             "skills/test/.env.local", "scripts/__pycache__/x.pyc", "release/old.zip"]:
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("fixture", encoding="utf-8")
            included = [p.relative_to(root).as_posix() for p in distribution_files(root)]
            self.assertEqual(included, ["README.md", "skills/test/SKILL.md"])

    def test_symlink_in_distribution_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "skills").mkdir()
            (root / "external.txt").write_text("private", encoding="utf-8")
            try:
                (root / "skills/link").symlink_to(root / "external.txt")
            except (OSError, NotImplementedError):
                self.skipTest("Host does not permit symlinks")
            with self.assertRaisesRegex(ValueError, "symlink"):
                distribution_files(root)


if __name__ == "__main__":
    unittest.main()
