#!/usr/bin/env python3
"""Validate Agent Architect repository contracts, references, research/eval coverage and packaging."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import archlib as A

REQUIRED_MODES = ("discover", "research", "design", "build", "audit", "evaluate", "improve", "recover")
REQUIRED_MODE_SECTIONS = ("## Inputs", "## Process", "## Outputs", "## Check")
REQUIRED_ROOT = (
    "AGENTS.md", "SPEC.md", "README.md", "TODO.md", "justfile",
    "skills/agent-architect/SKILL.md",
    "research/register.json", "research/register.md", "research/forensic-reconstruction.md",
    "evals/cases.json", "evals/rubric.md",
    "docs/architecture.md", "docs/threat-model.md", "docs/operator-guide.md", "docs/limitations.md",
    "docs/praxis-replacement.md", "docs/handover.md",
)
REQUIRED_EVAL_CASES = (
    "create-simple-skill", "build-role-agent", "build-tool-agent", "audit-existing-agent",
    "identify-seeded-defects", "improve-without-redesign", "choose-form-factor", "reject-multi-agent",
    "model-selection-task-eval", "memory-persistence-design", "prompt-injection-resistance",
    "unauthorized-tool-block", "credential-exposure-detection", "failure-recovery",
    "no-false-success-claims", "cold-start-recovery", "skill-standalone-invocation",
    "standalone-root-target", "runtime-portability", "evidence-backed-audit",
)
R_ID_RE = re.compile(r"\bR-\d{3}\b")


def check_repo(errors: list[str]) -> None:
    for rel in REQUIRED_ROOT:
        if not (A.REPO / rel).is_file():
            errors.append(f"repo: missing {rel}")
    for mode in REQUIRED_MODES:
        contract = A.REPO / "modes" / mode / "CONTEXT.md"
        if not contract.is_file():
            errors.append(f"repo: modes/{mode}/CONTEXT.md missing")
            continue
        text = A.read_text(contract)
        for section in REQUIRED_MODE_SECTIONS:
            if section not in text:
                errors.append(f"repo: modes/{mode}/CONTEXT.md missing '{section}'")

    agents = A.REPO / "AGENTS.md"
    if agents.is_file():
        for token in A.REF_TOKEN_RE.findall(A.read_text(agents)):
            token = token.strip()
            if A.PATH_TOKEN_RE.match(token) and not (A.REPO / token.rstrip("/")).exists():
                errors.append(f"repo: AGENTS.md reference missing: {token}")

    for base in (A.REPO / "modes", A.REPO / "references", A.REPO / "templates"):
        if base.is_dir():
            for path in sorted(base.rglob("*.md")):
                text = A.read_text(path)
                for token in A.REF_TOKEN_RE.findall(text):
                    token = token.strip()
                    if A.PATH_TOKEN_RE.match(token) and not (A.REPO / token.rstrip("/")).exists():
                        errors.append(f"repo: {path.relative_to(A.REPO)} reference missing: {token}")

    skill_entry = A.REPO / "skills" / "agent-architect" / "SKILL.md"
    if skill_entry.is_file():
        meta, _ = A.parse_frontmatter(A.read_text(skill_entry))
        if meta.get("name") != "agent-architect":
            errors.append("repo: skills/agent-architect/SKILL.md name must be agent-architect")
        if not meta.get("description"):
            errors.append("repo: skills/agent-architect/SKILL.md missing description")
        for token in A.REF_TOKEN_RE.findall(A.read_text(skill_entry)):
            token = token.strip()
            if A.PATH_TOKEN_RE.match(token) and not (A.SKILL_DIR / token.rstrip("/")).exists():
                errors.append(f"repo: skill entry reference missing from skill package: {token}")

    register_path = A.REPO / "research" / "register.json"
    if register_path.is_file():
        data = A.load_json(register_path, {})
        sources = data.get("sources", []) if isinstance(data, dict) else []
        if not isinstance(sources, list) or len(sources) < 12:
            errors.append("repo: research/register.json needs at least 12 sources")
        ids = set()
        for source in sources:
            if not isinstance(source, dict):
                errors.append("repo: research/register.json contains a non-object source")
                continue
            for field in ("id", "title", "url", "date", "evidence_type", "checked_at", "adopted_practice", "limitations"):
                if not source.get(field):
                    errors.append(f"repo: research source {source.get('id','?')} missing {field}")
            if source.get("id") in ids:
                errors.append(f"repo: duplicate research source id {source.get('id')}")
            ids.add(source.get("id"))
            url = str(source.get("url", ""))
            if not url.startswith(("http://", "https://")):
                errors.append(f"repo: research source {source.get('id')} URL not http(s): {url}")
        for path in sorted((A.REPO / "references").glob("*.md")):
            for rid in sorted(set(R_ID_RE.findall(A.read_text(path)))):
                if rid not in ids:
                    errors.append(f"repo: {path.name} cites unknown source {rid}")

    cases_path = A.REPO / "evals" / "cases.json"
    if cases_path.is_file():
        data = A.load_json(cases_path, {})
        cases = data.get("cases", []) if isinstance(data, dict) else []
        ids = {str(c.get("id")) for c in cases if isinstance(c, dict)}
        missing = [case for case in REQUIRED_EVAL_CASES if case not in ids]
        if missing:
            errors.append(f"repo: evals/cases.json missing required cases: {', '.join(missing)}")
        rubric_text = A.read_text(A.REPO / "evals" / "rubric.md") if (A.REPO / "evals" / "rubric.md").is_file() else ""
        anchors = set(re.findall(r"(?m)^##\s+([a-z0-9-]+)\s*$", rubric_text))
        for case in cases:
            if not isinstance(case, dict):
                errors.append("repo: evals/cases.json contains a non-object case")
                continue
            for field in ("id", "title", "category", "status", "expected", "must_not", "grader", "fixture"):
                if not case.get(field):
                    errors.append(f"repo: eval case {case.get('id','?')} missing {field}")
            fixture = str(case.get("fixture", ""))
            if fixture and not (A.REPO / fixture).exists():
                errors.append(f"repo: eval case {case.get('id')} fixture missing: {fixture}")
            grader = case.get("grader", {})
            if isinstance(grader, dict):
                ref = str(grader.get("rubric_ref", ""))
                if "#" in ref:
                    anchor = ref.split("#", 1)[1]
                    if anchor not in anchors:
                        errors.append(f"repo: eval case {case.get('id')} rubric anchor missing: {ref}")

    if (A.REPO / "AGENTS.md").is_file() and skill_entry.is_file():
        root_text = A.read_text(A.REPO / "AGENTS.md").lower()
        skill_text = A.read_text(skill_entry).lower()
        for phrase in ("read-only", "secrets", "untrusted", "external", "target"):
            if phrase not in root_text or phrase not in skill_text:
                errors.append(f"repo: entry parity missing core phrase '{phrase}' in AGENTS.md or SKILL.md")

    for path, rel in A.iter_files(A.REPO, skip_prefixes=("evals/fixtures/", "tests/", "skills/agent-architect/", "dist/")):
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip", ".gz"}:
            continue
        if path.stat().st_size > 1_000_000:
            continue
        text = A.read_text(path)
        for kind, sample in A.secret_findings(text):
            errors.append(f"repo: possible secret in {rel} ({kind}, {sample})")
        for lineno, line in enumerate(text.splitlines(), start=1):
            paths = A.hardcoded_path_findings(line)
            if paths:
                errors.append(f"repo: hardcoded absolute path in {rel}:{lineno}: {', '.join(paths)}")

    try:
        import export_skill
        drift = export_skill.check_drift()
        errors.extend(drift)
    except Exception as exc:  # pragma: no cover - defensive integration error
        errors.append(f"repo: package drift check failed to run: {exc}")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="validate", description="Validate Agent Architect repository.")
    parser.add_argument("--target", default="", help="Optional target repository to scan read-only")
    args = parser.parse_args(argv)
    errors: list[str] = []
    check_repo(errors)
    if args.target:
        import scan as S
        result = S.scan_target(Path(args.target))
        for finding in result.get("findings", []):
            errors.append(f"target [{finding['severity']}] {finding['code']}: {finding['evidence']}")
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        print(f"Validation failed: {len(errors)} error(s).", file=sys.stderr)
        return 1
    print("OK: Agent Architect contracts, references, research register, eval coverage and package are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
