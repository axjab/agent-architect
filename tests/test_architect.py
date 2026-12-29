from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parent.parent
SCRIPTS = REPO / "scripts"
sys.path.insert(0, str(SCRIPTS))
import archlib as A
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

    def test_scan_redacts_secret_on_hardcoded_path_line(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "AGENTS.md").write_text("# fixture\n", encoding="utf-8")
            script = root / "scripts" / "run.sh"
            script.parent.mkdir()
            key = "AKIAIOSFODNN7EXAMPLE"
            script.write_text(f"cat /home/alice/.secrets/token && export K={key}\n", encoding="utf-8")
            result = scan.scan_target(root)
            codes = {f["code"] for f in result["findings"]}
            self.assertIn("hardcoded_path", codes)
            self.assertIn("possible_secret", codes)
            encoded = json.dumps(result)
            self.assertNotIn(key, encoded)
            for finding in result["findings"]:
                self.assertNotIn(key, finding["evidence"])

    def test_scan_redacts_secret_in_path_component(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "AGENTS.md").write_text("# fixture\n", encoding="utf-8")
            key = "AKIAIOSFODNN7EXAMPLE"
            (root / "run.sh").write_text(f"cp ~/{key} /srv/x\n", encoding="utf-8")
            result = scan.scan_target(root)
            encoded = json.dumps(result)
            self.assertNotIn(key, encoded)
            paths = [p for item in result.get("hardcoded_paths", []) for p in item.get("paths", [])]
            self.assertIn("<redacted-secret-path>", paths)

    def test_scan_reports_secrets_in_secrets_and_local_dirs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "AGENTS.md").write_text("# fixture\n", encoding="utf-8")
            (root / "secrets").mkdir()
            (root / "secrets" / "aws.txt").write_text("AKIAIOSFODNN7EXAMPLE\n", encoding="utf-8")
            (root / "local").mkdir()
            (root / "local" / "key.pem").write_text("-----BEGIN ENCRYPTED PRIVATE KEY-----\n", encoding="utf-8")
            result = scan.scan_target(root)
            codes = [f["code"] for f in result["findings"]]
            self.assertGreaterEqual(codes.count("possible_secret"), 2)

    def test_secret_pattern_coverage(self) -> None:
        probes = [
            "sk-proj-abcdefghijklmnopqrstuvwxyz",
            "sk-ant-abcdefghijklmnopqrstuvwxyz",
            "gho_abcdefghijklmnopqrstuvwxyz",
            "github_pat_abcdefghijklmnopqrstuvwxyz",
            "xoxb-1234567890-abcdefghij",
            "-----BEGIN DSA PRIVATE KEY-----",
            "-----BEGIN ENCRYPTED PRIVATE KEY-----",
        ]
        for probe in probes:
            found = A.secret_findings(probe)
            self.assertTrue(found, f"no secret finding for probe: {probe}")

    def test_audit_report_validator(self) -> None:
        good = (REPO / "evals" / "fixtures" / "audit-good.md").read_text(encoding="utf-8")
        bad = (REPO / "evals" / "fixtures" / "audit-bad.md").read_text(encoding="utf-8")
        self.assertEqual(validate_audit.validate_report(good), [])
        errors = validate_audit.validate_report(bad)
        self.assertTrue(any("severity" in e for e in errors))
        self.assertTrue(any("Evidence" in e for e in errors))

    def test_audit_validator_scopes_last_finding(self) -> None:
        report = """# Audit
## Executive verdict
x
## Area coverage
x
## Findings
### F-003 — [High] Missing fields
- Component: `x`
- Observed: x
- Consequence and likelihood: x
- Remediation: x
## Risks and assumptions
x
## Recommendations
- Evidence: not part of the finding
- Verification: not part of the finding
## What was not assessed / limitations
x
"""
        errors = validate_audit.validate_report(report)
        self.assertTrue(any("F-003" in e and "Evidence" in e for e in errors), errors)
        self.assertTrue(any("F-003" in e and "Verification" in e for e in errors), errors)

    def test_export_skill_check_passes(self) -> None:
        self.assertEqual(export_skill.check_drift(), [])
        result = run_script("export_skill.py", "--check")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_package_isolation_scripts_and_references(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            package = Path(tmp) / "package"
            shutil.copytree(REPO / "skills" / "agent-architect", package)
            self.assertFalse((package / "scripts" / "validate.py").exists())
            for script in ("scan.py", "validate_audit.py", "init_data.py", "snapshot.py", "restore_check.py"):
                result = subprocess.run([sys.executable, str(package / "scripts" / script), "--help"], capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, f"{script}: {result.stderr}")
            self.assertEqual(export_skill.check_package_references(package, "test"), [])

    def test_drift_detection_negative(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "skill"
            dist = Path(tmp) / "dist"
            shutil.copytree(REPO / "skills" / "agent-architect", skill)
            shutil.copytree(REPO / "dist" / "praxis" / "skills" / "agent-architect", dist)
            with mock.patch.object(A, "SKILL_DIR", skill), mock.patch.object(A, "DIST_DIR", dist):
                self.assertEqual(export_skill.check_drift(), [])
                (skill / "references" / "method.md").write_text("drifted\n", encoding="utf-8")
                errors = export_skill.check_drift()
                self.assertTrue(any("drift" in e for e in errors), errors)

    def test_init_data_and_project_scaffold_no_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, ARCHITECT_DATA_DIR=tmp)
            root = run_script("init_data.py", env=env)
            self.assertEqual(root.returncode, 0, root.stderr)
            self.assertTrue(Path(tmp, "CONTEXT.md").is_file())
            self.assertTrue(Path(tmp, "projects").is_dir())
            project = run_script("init_data.py", "--project", "demo-project", "--target", str(REPO), env=env)
            self.assertEqual(project.returncode, 0, project.stderr)
            state = Path(tmp, "projects", "demo-project", "state.md").read_text(encoding="utf-8")
            self.assertNotIn("- Updated: DATE", state)
            self.assertTrue(Path(tmp, "projects", "demo-project", "state.md").is_file())
            again = run_script("init_data.py", "--project", "demo-project", "--target", str(REPO), env=env)
            self.assertNotEqual(again.returncode, 0)
            bad = run_script("init_data.py", "--project", "Demo", "--target", str(REPO), env=env)
            self.assertNotEqual(bad.returncode, 0)

    def test_init_data_refuses_unmarked_nonempty_directory(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "notes.txt").write_text("personal\n", encoding="utf-8")
            env = dict(os.environ, ARCHITECT_DATA_DIR=tmp)
            result = run_script("init_data.py", env=env)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((Path(tmp) / "CONTEXT.md").exists())
            project = run_script("init_data.py", "--project", "demo", "--target", str(REPO), env=env)
            self.assertNotEqual(project.returncode, 0)
            self.assertFalse((Path(tmp) / "projects").exists())

    def test_snapshot_refuses_unmarked_and_handles_nested_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "notes.txt").write_text("personal\n", encoding="utf-8")
            env = dict(os.environ, ARCHITECT_DATA_DIR=tmp)
            result = run_script("snapshot.py", env=env)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((Path(tmp) / ".git").exists())
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, ARCHITECT_DATA_DIR=tmp)
            self.assertEqual(run_script("init_data.py", env=env).returncode, 0)
            nested = Path(tmp) / "nested"
            nested.mkdir()
            subprocess.run(["git", "-C", str(nested), "init", "-q"], check=True)
            result = run_script("snapshot.py", env=env)
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)

    def test_snapshot_restore_private_data(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, ARCHITECT_DATA_DIR=tmp)
            self.assertEqual(run_script("init_data.py", env=env).returncode, 0)
            snap = run_script("snapshot.py", env=env)
            self.assertEqual(snap.returncode, 0, snap.stdout + snap.stderr)
            restore = run_script("restore_check.py", env=env)
            self.assertEqual(restore.returncode, 0, restore.stdout + restore.stderr)
            self.assertIn("OK: restored", restore.stdout)

    def test_doctor_passes_with_initialized_data(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, ARCHITECT_DATA_DIR=tmp)
            self.assertEqual(run_script("init_data.py", env=env).returncode, 0)
            result = run_script("doctor.py", "--require-data", env=env)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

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

    def test_eval_case_template_matches_catalog_contract(self) -> None:
        template = json.loads((REPO / "templates" / "evaluation-case.json").read_text(encoding="utf-8"))
        for key in ("id", "title", "category", "status", "fixture", "prompt", "expected", "must_not", "grader"):
            self.assertIn(key, template)

    def test_run_evals(self) -> None:
        result = run_script("run_evals.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("deterministic eval suite passed", result.stdout)


if __name__ == "__main__":
    unittest.main()
