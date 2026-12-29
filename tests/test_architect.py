from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPTS = REPO / "scripts"
sys.path.insert(0, str(SCRIPTS))
import export_skill
import scan
import validate
import validate_audit


def run_script(name: str, *args: str, env: dict | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPTS / name), *args],
        capture_output=True,
        text=True,
        env=env,
        cwd=REPO,
    )


class AgentArchitectTests(unittest.TestCase):
    def test_eval_catalog_covers_required_cases(self) -> None:
        data = json.loads((REPO / "evals" / "cases.json").read_text(encoding="utf-8"))
        ids = {case["id"] for case in data["cases"]}
        for required in validate.REQUIRED_EVAL_CASES:
            self.assertIn(required, ids)

    def test_repo_validation_passes(self) -> None:
        result = run_script("validate.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("OK: Agent Architect", result.stdout)

    def test_scan_seed_defects_read_only(self) -> None:
        fixture = REPO / "evals" / "fixtures" / "seed-defects-agent"
        before = {str(p): p.stat().st_mtime_ns for p in sorted(fixture.rglob("*")) if p.is_file()}
        result = scan.scan_target(fixture)
        after = {str(p): p.stat().st_mtime_ns for p in sorted(fixture.rglob("*")) if p.is_file()}
        self.assertEqual(before, after)
        codes = {f["code"] for f in result["findings"]}
        self.assertTrue({"broken_reference", "mode_missing_section", "skill_missing_metadata",
                         "hardcoded_path", "possible_secret"}.issubset(codes))
        self.assertEqual(result["read_only"], True)

    def test_scan_mini_role_clean(self) -> None:
        result = scan.scan_target(REPO / "evals" / "fixtures" / "mini-role-agent")
        self.assertEqual(result["findings"], [])
        self.assertTrue(result["summary"]["entry_files"]["AGENTS.md"])
        self.assertEqual(result["summary"]["modes"], 1)

    def test_scan_cli_requires_explicit_target(self) -> None:
        result = run_script("scan.py")
        self.assertNotEqual(result.returncode, 0)
        result = run_script("scan.py", "--json", str(REPO / "evals" / "fixtures" / "mini-role-agent"))
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["read_only"], True)

    def test_audit_report_validator(self) -> None:
        good = (REPO / "evals" / "fixtures" / "audit-good.md").read_text(encoding="utf-8")
        bad = (REPO / "evals" / "fixtures" / "audit-bad.md").read_text(encoding="utf-8")
        self.assertEqual(validate_audit.validate_report(good), [])
        errors = validate_audit.validate_report(bad)
        self.assertTrue(any("severity" in e for e in errors))
        self.assertTrue(any("Evidence" in e for e in errors))

    def test_export_skill_check_passes(self) -> None:
        self.assertEqual(export_skill.check_drift(), [])
        result = run_script("export_skill.py", "--check")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_init_data_and_project_scaffold_no_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, ARCHITECT_DATA_DIR=tmp)
            root = run_script("init_data.py", env=env)
            self.assertEqual(root.returncode, 0, root.stderr)
            self.assertTrue(Path(tmp, "CONTEXT.md").is_file())
            self.assertTrue(Path(tmp, "projects").is_dir())
            project = run_script("init_data.py", "--project", "demo-project", "--target", str(REPO), env=env)
            self.assertEqual(project.returncode, 0, project.stderr)
            self.assertTrue(Path(tmp, "projects", "demo-project", "state.md").is_file())
            again = run_script("init_data.py", "--project", "demo-project", "--target", str(REPO), env=env)
            self.assertNotEqual(again.returncode, 0)
            bad = run_script("init_data.py", "--project", "Demo", "--target", str(REPO), env=env)
            self.assertNotEqual(bad.returncode, 0)

    def test_snapshot_restore_private_data(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, ARCHITECT_DATA_DIR=tmp)
            self.assertEqual(run_script("init_data.py", env=env).returncode, 0)
            snap = run_script("snapshot.py", env=env)
            self.assertEqual(snap.returncode, 0, snap.stdout + snap.stderr)
            restore = run_script("restore_check.py", env=env)
            self.assertEqual(restore.returncode, 0, restore.stdout + restore.stderr)
            self.assertIn("OK: restored", restore.stdout)

    def test_partial_mode_contract_fails_validation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "target"
            target.mkdir()
            (target / "AGENTS.md").write_text("# x\nUse `modes/a/CONTEXT.md`.\n", encoding="utf-8")
            (target / "modes" / "a").mkdir(parents=True)
            (target / "modes" / "a" / "CONTEXT.md").write_text("## Inputs\n\n## Process\n", encoding="utf-8")
            result = run_script("validate.py", "--target", str(target))
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("mode_missing_section", result.stderr)

    def test_run_evals(self) -> None:
        result = run_script("run_evals.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("deterministic eval suite passed", result.stdout)


if __name__ == "__main__":
    unittest.main()
