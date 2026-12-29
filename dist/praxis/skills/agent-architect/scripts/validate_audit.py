#!/usr/bin/env python3
"""Validate an audit report against Agent Architect's required finding structure."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_LABELS = (
    "Component", "Evidence", "Reproduction", "Expected", "Observed",
    "Consequence", "Remediation", "Verification",
)
SEVERITIES = ("Critical", "High", "Medium", "Low", "Informational")
FINDING_RE = re.compile(r"^###\s+F-\d+\s+—\s+\[(\w+)\]\s+\S", re.M)


def validate_report(text: str) -> list[str]:
    errors: list[str] = []
    for heading in ("## Executive verdict", "## Findings", "## Risks and assumptions", "## Recommendations"):
        if heading not in text:
            errors.append(f"missing section: {heading}")
    blocks = re.split(r"(?m)^###\s+F-\d+\s+—", text)[1:]
    if not blocks:
        errors.append("no findings in required format `### F-001 — [Severity] Title`")
        return errors
    for index, block in enumerate(blocks, start=1):
        heading_line = block.splitlines()[0] if block.splitlines() else ""
        sev_match = re.search(r"\[(\w+)\]", heading_line)
        if not sev_match or sev_match.group(1) not in SEVERITIES:
            errors.append(f"F-{index:03d}: severity must be one of {', '.join(SEVERITIES)}")
        for label in REQUIRED_LABELS:
            if label == "Consequence":
                if not re.search(r"(?im)^\s*-\s*Consequence(?: and likelihood)?\s*:", block):
                    errors.append(f"F-{index:03d}: missing `- Consequence and likelihood:`")
            elif not re.search(rf"(?im)^\s*-\s*{re.escape(label)}\s*:", block):
                errors.append(f"F-{index:03d}: missing `- {label}:`")
        for field in ("Component", "Evidence", "Reproduction", "Expected", "Observed", "Remediation", "Verification"):
            match = re.search(rf"(?im)^[ \t]*-[ \t]*{re.escape(field)}[ \t]*:[ \t]*(.*)$", block)
            if not match or not match.group(1).strip():
                errors.append(f"F-{index:03d}: `{field}` needs non-empty content")
    return errors


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="validate-audit", description="Validate audit report format.")
    parser.add_argument("report", help="Path to audit report Markdown")
    args = parser.parse_args(argv)
    path = Path(args.report)
    if not path.is_file():
        print(f"Report missing: {path}", file=sys.stderr)
        return 2
    errors = validate_report(path.read_text(encoding="utf-8", errors="replace"))
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"OK: audit report format valid: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
