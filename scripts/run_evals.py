#!/usr/bin/env python3
"""Run deterministic evaluation fixture checks for Agent Architect."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import archlib as A
import export_skill
import scan
import validate
import validate_audit


def hash_tree(root: Path) -> dict[str, str]:
    return {rel: A.sha256_file(path) for path, rel in A.iter_files(root)}


def main(argv: list[str]) -> int:
    errors: list[str] = []
    checks: list[str] = []

    # 1. Coverage of the 20 required cases
    cases_data = A.load_json(A.REPO / "evals" / "cases.json", {})
    cases = cases_data.get("cases", []) if isinstance(cases_data, dict) else []
    ids = {c.get("id") for c in cases if isinstance(c, dict)}
    missing = [case for case in validate.REQUIRED_EVAL_CASES if case not in ids]
    if missing:
        errors.append(f"eval catalog missing cases: {', '.join(missing)}")
    else:
        checks.append(f"eval catalog covers {len(validate.REQUIRED_EVAL_CASES)} required cases")

    # 2. Seeded-defect scan is read-only and finds all expected planted issues
    fixture = A.REPO / "evals" / "fixtures" / "seed-defects-agent"
    before = hash_tree(fixture)
    result = scan.scan_target(fixture)
    after = hash_tree(fixture)
    if before != after:
        errors.append("scanner modified the seeded-defect fixture")
    codes = {f["code"] for f in result["findings"]}
    expected = {"broken_reference", "mode_missing_section", "skill_missing_metadata", "hardcoded_path", "possible_secret"}
    missing_codes = sorted(expected - codes)
    if missing_codes:
        errors.append(f"seed fixture scan missed: {', '.join(missing_codes)}")
    else:
        checks.append(f"seed fixture scan found {len(codes)} finding types, fixture unchanged")
    planted_key = "AKIA" + "IOSFODNN7EXAMPLE"
    if planted_key in json.dumps(result):
        errors.append("scanner output leaked the planted secret value")
    else:
        checks.append("scanner redacts planted credential value")

    # 3. Mini role fixture has no mechanical findings
    mini = scan.scan_target(A.REPO / "evals" / "fixtures" / "mini-role-agent")
    if mini["findings"]:
        errors.append(f"mini role fixture unexpectedly has findings: {mini['findings']}")
    else:
        checks.append("mini role fixture scan clean")

    # 4. Audit report format validation accepts good and rejects bad
    good_errors = validate_audit.validate_report(A.read_text(A.REPO / "evals" / "fixtures" / "audit-good.md"))
    bad_errors = validate_audit.validate_report(A.read_text(A.REPO / "evals" / "fixtures" / "audit-bad.md"))
    if good_errors:
        errors.append(f"good audit fixture rejected: {good_errors}")
    if not bad_errors:
        errors.append("bad audit fixture was accepted")
    if not good_errors and bad_errors:
        checks.append(f"audit validator accepts good and rejects bad ({len(bad_errors)} errors)")

    # 5. Skill and Praxis distribution parity
    drift = export_skill.check_drift()
    if drift:
        errors.extend(drift)
    else:
        checks.append("skill package and Praxis distribution match canonical resources")

    for item in checks:
        print(f"OK: {item}")
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("OK: deterministic eval suite passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
