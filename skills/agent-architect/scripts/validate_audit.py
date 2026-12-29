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
REQUIRED_FIELDS = ("Component", "Evidence", "Reproduction", "Expected", "Observed", "Remediation", "Verification")
SEVERITIES = ("Critical", "High", "Medium", "Low", "Informational")
FINDING_RE = re.compile(r"(?m)^###\s+(F-\d+)\s+—\s+\[(\w+)\]\s+(.*)$")
NEXT_HEADING_RE = re.compile(r"(?m)^#{2,3}\s+")


def validate_report(text: str) -> list[str]:
    errors: list[str] = []
    for heading in (
        "## Executive verdict", "## Area coverage", "## Findings", "## Risks and assumptions",
        "## Recommendations", "## What was not assessed / limitations",
    ):
        if heading not in text:
            errors.append(f"missing section: {heading}")
    matches = list(FINDING_RE.finditer(text))
    if not matches:
        errors.append("no findings in required format `### F-001 — [Severity] Title`")
        return errors
    for index, match in enumerate(matches):
        finding_id = match.group(1)
        severity = match.group(2)
        title = match.group(3).strip()
        if severity not in SEVERITIES:
            errors.append(f"{finding_id}: severity must be one of {', '.join(SEVERITIES)}")
        if not title:
            errors.append(f"{finding_id}: finding title must not be empty")
        block_start = match.end()
        next_heading = NEXT_HEADING_RE.search(text, block_start)
        block_end = next_heading.start() if next_heading else len(text)
        block = text[block_start:block_end]
        for label in REQUIRED_LABELS:
            label_re = (
                r"Consequence(?: and likelihood)?"
                if label == "Consequence"
                else re.escape(label)
            )
            pattern = rf"(?im)^[ \t]*-[ \t]*(?:\*\*)?{label_re}(?:\*\*)?[ \t]*:"
            if not re.search(pattern, block):
                errors.append(f"{finding_id}: missing `- {label}:`")
        for field in REQUIRED_FIELDS:
            field_match = re.search(
                rf"(?im)^[ \t]*-[ \t]*(?:\*\*)?{re.escape(field)}(?:\*\*)?[ \t]*:[ \t]*(.*)$",
                block,
            )
            if not field_match or not field_match.group(1).strip():
                errors.append(f"{finding_id}: `{field}` needs non-empty content")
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
