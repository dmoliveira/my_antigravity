import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import doctor

ROOT = Path(__file__).resolve().parents[1]


class IntegrationTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        home = Path(tmp.name)
        self.config = home / ".gemini/config"
        self.repo = home / "my_antigravity"
        self.repo.mkdir()
        for name in ("AGENTS.md", "mcp_config.json", "install.sh"):
            shutil.copy2(ROOT / name, self.repo / name, follow_symlinks=False)
        for name in ("scripts", "skills"):
            shutil.copytree(ROOT / name, self.repo / name, symlinks=True)
        shared = home / "agents_md"
        shared.mkdir()
        (shared / "AGENTS.md").write_text("Shared instructions")
        for name in ("concise-mode", "iterative-testing"):
            directory = shared / ".agents/skills" / name
            directory.mkdir(parents=True)
            (directory / "SKILL.md").write_text(name)
        self.tools = home / ".local/bin"
        self.tools.mkdir(parents=True)
        self.env = {"HOME": str(home), "PATH": os.defpath}
        self.tool("git", "exit 0")
        self.tool("gh", "echo private-account >&2")
        self.tool("oc", "echo fixture-context")

    def tool(self, name, script):
        tool = self.tools / name
        tool.write_text("#!/bin/sh\n" + script + "\n")
        tool.chmod(0o700)

    def command(self, *args, expected=0):
        result = subprocess.run(
            args, cwd=self.repo, env=self.env, stdin=subprocess.DEVNULL,
            capture_output=True, text=True, timeout=15, check=False,
        )
        self.assertEqual(result.returncode, expected, result.stderr)
        self.assertEqual(result.stderr, "")
        return result.stdout

    def check_doctor(self, expected=0):
        return self.command(sys.executable, "-B", "scripts/doctor.py", expected=expected)

    def test_installed_skills_resolve_through_sibling_checkout(self):
        self.command("bash", "install.sh", "--skip-doctor", "--non-interactive")
        for name in ("concise-mode", "iterative-testing"):
            skill = self.config / "skills" / name / "SKILL.md"
            self.assertEqual(skill.read_text(), name)
        report = self.check_doctor()
        self.assertEqual(report.count("[PASS] Skill"), 4)
        self.assertIn("fixture-context", report)
        self.assertNotIn("private-account", report)

    def test_broken_existing_skill_is_reported_and_preserved(self):
        link = self.config / "skills/concise-mode"
        link.parent.mkdir(parents=True)
        link.symlink_to("my-missing-skill")
        output = self.command("bash", "scripts/setup_local_dev_symlinks.sh")
        self.assertIn("[WARN] Missing", output)
        self.assertEqual(os.readlink(link), "my-missing-skill")
        self.assertIn("Skill 'concise-mode' is missing SKILL.md", self.check_doctor(1))

    def test_failed_auth_and_malformed_config_still_give_summary(self):
        self.config.mkdir(parents=True)
        self.tool("gh", "echo private-account >&2\nexit 2")
        for payload in (b"[]", b'{"mcpServers": null}', b"\xff"):
            with self.subTest(payload=payload):
                (self.config / "mcp_config.json").write_bytes(payload)
                report = self.check_doctor(1)
                self.assertNotIn("private-account", report)
                self.assertIn("fixture-context", report)
                self.assertIn("Doctor found 2 critical issue(s)", report)

    def test_probe_timeout_is_reported_without_partial_output(self):
        error = subprocess.TimeoutExpired("gh", 10, output=b"private-account")
        with patch.object(subprocess, "run", side_effect=error):
            ok, detail = doctor.run_probe(self.env, "gh", "auth", "status")
        self.assertFalse(ok)
        self.assertIn("timed out", detail)
        self.assertNotIn("private-account", detail)
