"""Filesystem integration tests. All destinations, including global homes, are temporary."""
from __future__ import annotations

import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
from unittest import mock

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts/install.py"
BOOTSTRAP = REPO / "install.sh"
spec = importlib.util.spec_from_file_location("fabrico_installer_tested", SCRIPT)
installer = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = installer
spec.loader.exec_module(installer)


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="fabrico-tests-")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.source = self.root / "source with spaces"
        self.source.mkdir()
        (self.source / "scripts").mkdir()
        shutil.copy2(SCRIPT, self.source / "scripts/install.py")
        shutil.copy2(BOOTSTRAP, self.source / "install.sh")
        self.names = ["astro-marketing-site", "astro-site-qa"]
        for name in self.names:
            folder = self.source / "skills" / name
            (folder / "references").mkdir(parents=True)
            (folder / "SKILL.md").write_text(f"---\nname: {name}\ndescription: Test skill\n---\n# Test\n")
            (folder / "references/guide.md").write_text("original\n")
        self.collection = {"schemaVersion": 1, "name": installer.COLLECTION, "version": "1.0.0",
                           "repository": "example/fixture", "skills": [
                               {"name": n, "path": "skills/" + n} for n in self.names]}
        self.write_collection()
        self.project = self.root / "project with spaces"
        self.project.mkdir()

    def write_collection(self):
        (self.source / "collection.json").write_text(json.dumps(self.collection))

    def run_cli(self, *args, code=0, env=None):
        command = [sys.executable, str(SCRIPT), "--source", str(self.source), "--project", str(self.project), *args]
        result = subprocess.run(command, capture_output=True, text=True, env=env)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result

    def tree(self):
        return installer.snapshot(self.project)

    def target_file(self, agent=".agents"):
        return self.project / agent / "skills" / self.names[0] / "references/guide.md"

    def test_install_both_and_idempotent(self):
        (self.project / "AGENTS.md").write_text("custom rules")
        self.run_cli()
        first = self.tree()
        self.assertEqual(self.target_file().read_text(), "original\n")
        self.assertEqual(self.target_file(".claude").read_text(), "original\n")
        result = self.run_cli()
        self.assertIn("unchanged", result.stdout)
        self.assertEqual(first, self.tree())

    def test_dry_run_has_zero_writes(self):
        before = self.tree()
        self.run_cli("--dry-run")
        self.assertEqual(before, self.tree())

    def test_all_targets_preflight_before_any_install(self):
        collision = self.project / ".claude/skills" / self.names[0]
        collision.mkdir(parents=True)
        (collision / "mine.txt").write_text("keep")
        before = self.tree()
        self.run_cli(code=2)
        self.assertEqual(before, self.tree())
        self.assertFalse((self.project / ".agents").exists())

    def test_update_replaces_owned_files_and_removes_obsolete_files(self):
        self.run_cli()
        src = self.source / "skills" / self.names[0]
        (src / "references/guide.md").unlink()
        (src / "references/new.md").write_text("new version")
        self.collection["version"] = "1.1.0"
        self.write_collection()
        before = self.tree()
        self.run_cli(code=2)
        self.assertEqual(before, self.tree())
        self.run_cli("--update")
        self.assertFalse(self.target_file().exists())
        self.assertEqual(self.target_file().with_name("new.md").read_text(), "new version")

    def test_removed_upstream_skill_is_removed_on_update(self):
        self.run_cli()
        removed = self.names.pop()
        self.collection["skills"].pop()
        self.collection["version"] = "1.1.0"
        self.write_collection()
        self.run_cli("--update")
        self.assertFalse((self.project / ".agents/skills" / removed).exists())
        self.assertFalse((self.project / ".claude/skills" / removed).exists())

    def test_local_changes_block_update_and_uninstall_for_both_targets(self):
        self.run_cli()
        self.target_file(".claude").write_text("my edits")
        before = self.tree()
        for action in ("--update", "--uninstall"):
            self.run_cli(action, code=2)
            self.assertEqual(before, self.tree())

    def test_added_local_file_or_empty_directory_is_protected(self):
        self.run_cli("--target", "codex")
        extra = self.target_file().parent / "notes.txt"
        extra.write_text("my notes")
        self.run_cli("--target", "codex", "--uninstall", code=2)
        extra.unlink()
        extra.mkdir()
        self.run_cli("--target", "codex", "--uninstall", code=2)
        self.assertTrue(extra.is_dir())

    def test_uninstall_preserves_unrelated_skills_and_config(self):
        self.run_cli()
        unrelated = self.project / ".claude/skills/other-skill"
        unrelated.mkdir()
        (unrelated / "SKILL.md").write_text("other")
        config = self.project / ".claude/settings.json"
        config.write_text('{"custom":true}')
        self.run_cli("--uninstall")
        self.assertEqual((unrelated / "SKILL.md").read_text(), "other")
        self.assertEqual(config.read_text(), '{"custom":true}')
        self.assertFalse(self.target_file().exists())
        self.assertFalse((self.project / ".agents" / installer.MANIFEST).exists())
        self.run_cli("--uninstall")

    def test_update_requires_installation(self):
        before = self.tree()
        self.run_cli("--update", code=2)
        self.assertEqual(before, self.tree())

    def test_status_is_read_only(self):
        before = self.tree()
        self.assertIn("not installed", self.run_cli("--status").stdout)
        self.assertEqual(before, self.tree())
        self.run_cli()
        before = self.tree()
        self.assertIn("up to date", self.run_cli("--status").stdout)
        self.assertEqual(before, self.tree())
        self.target_file().write_text("edited")
        self.run_cli("--status", code=2)

    @unittest.skipIf(os.name == "nt", "POSIX symlink test")
    def test_destination_symlink_rejected(self):
        outside = self.root / "outside"
        outside.mkdir()
        (self.project / ".agents").symlink_to(outside, target_is_directory=True)
        self.run_cli(code=2)
        self.assertEqual(list(outside.iterdir()), [])

    @unittest.skipIf(os.name == "nt", "POSIX symlink test")
    def test_source_symlink_rejected(self):
        (self.source / "skills" / self.names[0] / "references/link").symlink_to(self.project, target_is_directory=True)
        self.run_cli(code=2)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_collection_path_traversal_rejected(self):
        self.collection["skills"][0]["path"] = "../elsewhere"
        self.write_collection()
        self.run_cli(code=2)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_manifest_path_traversal_rejected(self):
        self.run_cli()
        ledger = self.project / ".agents" / installer.MANIFEST
        data = json.loads(ledger.read_text())
        data["skills"]["../../victim"] = {}
        ledger.write_text(json.dumps(data))
        before = self.tree()
        self.run_cli("--uninstall", code=2)
        self.assertEqual(before, self.tree())

    def test_unknown_argument_fails_without_writes(self):
        self.run_cli("--force", code=2)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_global_install_uses_isolated_home(self):
        fake_home = self.root / "isolated-home"
        fake_home.mkdir()
        environment = os.environ.copy()
        environment["HOME"] = str(fake_home)
        environment["USERPROFILE"] = str(fake_home)
        result = subprocess.run([sys.executable, str(SCRIPT), "--source", str(self.source), "--global"],
                                env=environment, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((fake_home / ".agents/skills" / self.names[0] / "SKILL.md").is_file())
        self.assertTrue((fake_home / ".claude/skills" / self.names[0] / "SKILL.md").is_file())
        self.assertEqual(list(self.project.iterdir()), [])

    def test_lock_blocks_all_targets_and_is_preserved(self):
        lock = self.project / ".claude" / installer.LOCK
        lock.mkdir(parents=True)
        before = self.tree()
        self.run_cli(code=2)
        self.assertEqual(before, self.tree())

    def test_rollback_after_mid_commit_failure_restores_both_targets(self):
        self.run_cli()
        before = self.tree()
        (self.source / "skills" / self.names[0] / "references/guide.md").write_text("updated")
        package = installer.load_package(self.source)
        plans = [installer.make_plan(package, self.project, target, "update") for target in ("codex", "claude")]
        real_replace = os.replace
        count = 0

        def fail_once(src, dst):
            nonlocal count
            count += 1
            if count == 8:
                raise OSError("Injected failure during second target commit")
            return real_replace(src, dst)

        with mock.patch.object(installer.os, "replace", side_effect=fail_once):
            with self.assertRaises(OSError):
                installer.transact(plans, package)
        self.assertEqual(before, self.tree())

    @unittest.skipUnless(shutil.which("bash"), "Bash unavailable")
    def test_offline_bootstrap_from_unrelated_working_directory(self):
        result = subprocess.run(["bash", str(self.source / "install.sh"), "--project", str(self.project)],
                                cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue(self.target_file().is_file())

    @unittest.skipUnless(shutil.which("bash"), "Bash unavailable")
    def test_piped_bootstrap_with_local_source(self):
        result = subprocess.run(["bash", "-s", "--", "--source", str(self.source), "--project", str(self.project)],
                                input=BOOTSTRAP.read_text(), cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue(self.target_file().is_file())

    def make_archive(self, unsafe=False):
        archive = self.root / "source.tar.gz"
        with tarfile.open(archive, "w:gz") as tar:
            if unsafe:
                info = tarfile.TarInfo("collection/../../escape")
                info.size = 1
                tar.addfile(info, io.BytesIO(b"x"))
            else:
                tar.add(self.source, arcname="collection-main")
        return archive

    def run_fake_remote(self, archive):
        bin_dir = self.root / "bin"
        bin_dir.mkdir(exist_ok=True)
        curl = bin_dir / "curl"
        curl.write_text('#!/usr/bin/env bash\nset -eu\noutput=""\nwhile [ "$#" -gt 0 ]; do\n  if [ "$1" = -o ]; then output=$2; shift 2; else shift; fi\ndone\ncp -- "$FABRICO_TEST_ARCHIVE" "$output"\n')
        curl.chmod(0o755)
        environment = os.environ.copy()
        environment["PATH"] = str(bin_dir) + os.pathsep + environment["PATH"]
        environment["FABRICO_TEST_ARCHIVE"] = str(archive)
        environment["TMPDIR"] = str(self.root)
        return subprocess.run(["bash", "-s", "--", "--repo", "example/fixture", "--ref", "test/branch", "--project", str(self.project)],
                              input=BOOTSTRAP.read_text(), cwd=self.root, env=environment, capture_output=True, text=True)

    @unittest.skipUnless(shutil.which("bash"), "Bash unavailable")
    def test_remote_archive_bootstrap(self):
        result = self.run_fake_remote(self.make_archive())
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue(self.target_file().is_file())
        self.assertFalse(list(self.root.glob("fabrico-astro.*")))

    @unittest.skipUnless(shutil.which("bash"), "Bash unavailable")
    def test_remote_archive_path_traversal_rejected(self):
        result = self.run_fake_remote(self.make_archive(unsafe=True))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Unsafe", result.stderr)
        self.assertEqual(list(self.project.iterdir()), [])
        self.assertFalse((self.root / "escape").exists())
        self.assertFalse(list(self.root.glob("fabrico-astro.*")))


if __name__ == "__main__":
    unittest.main()
