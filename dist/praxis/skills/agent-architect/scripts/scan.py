#!/usr/bin/env python3
"""Read-only mechanical scan of a target agent repository. Never writes to the target."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import archlib as A

REQUIRED_MODE_SECTIONS = ("## Inputs", "## Process", "## Outputs", "## Check")


def scan_target(target: Path) -> dict:
    target = target.resolve()
    if not target.is_dir():
        raise SystemExit(f"Target is not a directory: {target}")
    files = [(path, rel) for path, rel in A.iter_files(target)]
    findings: list[dict] = []
    entries = {name: (target / name).is_file() for name in ("AGENTS.md", "CLAUDE.md", "GEMINI.md")}
    if not any(entries.values()):
        findings.append({
            "code": "missing_entry",
            "severity": "high",
            "evidence": "No AGENTS.md, CLAUDE.md or GEMINI.md at target root",
        })
    for entry_name in entries:
        entry = target / entry_name
        if not entry.is_file():
            continue
        text = A.read_text(entry)
        for token in A.REF_TOKEN_RE.findall(text):
            token = token.strip()
            if not A.PATH_TOKEN_RE.match(token):
                continue
            candidate = target / token.rstrip("/")
            if not candidate.exists():
                findings.append({
                    "code": "broken_reference",
                    "severity": "medium",
                    "evidence": f"{entry_name} references missing path `{token}`",
                })

    modes = []
    modes_dir = target / "modes"
    if modes_dir.is_dir():
        for mode_dir in sorted(p for p in modes_dir.iterdir() if p.is_dir() and not p.name.startswith(("_", "."))):
            contract = mode_dir / "CONTEXT.md"
            if not contract.is_file():
                modes.append({"name": mode_dir.name, "missing_sections": list(REQUIRED_MODE_SECTIONS)})
                findings.append({
                    "code": "mode_missing_contract",
                    "severity": "medium",
                    "evidence": f"modes/{mode_dir.name}/CONTEXT.md is missing",
                })
                continue
            text = A.read_text(contract)
            missing = [section for section in REQUIRED_MODE_SECTIONS if section not in text]
            modes.append({"name": mode_dir.name, "missing_sections": missing})
            if missing:
                findings.append({
                    "code": "mode_missing_section",
                    "severity": "medium",
                    "evidence": f"modes/{mode_dir.name}/CONTEXT.md missing {', '.join(missing)}",
                })

    skills = []
    skills_dir = target / "skills"
    if skills_dir.is_dir():
        for skill_dir in sorted(p for p in skills_dir.iterdir() if p.is_dir() and not p.name.startswith(("_", "."))):
            skill_file = skill_dir / "SKILL.md"
            if not skill_file.is_file():
                skills.append({"name": skill_dir.name, "missing": ["SKILL.md"]})
                findings.append({
                    "code": "skill_missing_file",
                    "severity": "medium",
                    "evidence": f"skills/{skill_dir.name}/SKILL.md is missing",
                })
                continue
            meta, _ = A.parse_frontmatter(A.read_text(skill_file))
            missing = [key for key in ("name", "description") if not meta.get(key)]
            if meta.get("name") and meta.get("name") != skill_dir.name:
                missing.append(f"name!=directory({meta.get('name')})")
            skills.append({"name": skill_dir.name, "metadata_missing": missing})
            if missing:
                findings.append({
                    "code": "skill_missing_metadata",
                    "severity": "medium",
                    "evidence": f"skills/{skill_dir.name}/SKILL.md: {', '.join(missing)}",
                })

    hardcoded = []
    secrets = []
    for path, rel in files:
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip", ".gz"}:
            continue
        try:
            if path.stat().st_size > 1_000_000:
                continue
            text = A.read_text(path)
        except OSError:
            continue
        for kind, sample in A.secret_findings(text):
            secrets.append({"file": rel, "kind": kind, "sample": sample})
            findings.append({
                "code": "possible_secret",
                "severity": "critical",
                "evidence": f"{rel}: pattern {kind} near '{sample}' (value redacted)",
            })
        for lineno, line in enumerate(text.splitlines(), start=1):
            matched_paths = A.hardcoded_path_findings(line)
            if matched_paths:
                # Never echo the whole line or a secret embedded as a path component.
                safe_paths = [
                    "<redacted-secret-path>" if A.secret_findings(token) else token
                    for token in matched_paths
                ]
                hardcoded.append({"file": rel, "line": lineno, "paths": safe_paths})
                findings.append({
                    "code": "hardcoded_path",
                    "severity": "medium",
                    "evidence": f"{rel}:{lineno}: hardcoded path(s) {', '.join(safe_paths)}",
                })

    scripts_dir = target / "scripts"
    bin_dir = target / "bin"
    tests_dir = target / "tests"

    def count_files(folder: Path) -> int:
        if not folder.is_dir():
            return 0
        return len([p for p in folder.iterdir() if p.is_file() and not p.is_symlink() and not p.name.startswith("__")])

    return {
        "target": str(target),
        "read_only": True,
        "summary": {
            "files": len(files),
            "entry_files": entries,
            "spec": (target / "SPEC.md").is_file(),
            "readme": (target / "README.md").is_file(),
            "todo": (target / "TODO.md").is_file(),
            "modes": len(modes),
            "skills": len(skills),
            "scripts": count_files(scripts_dir),
            "bin": count_files(bin_dir),
            "tests": len([p for p in tests_dir.glob("test*.py")]) if tests_dir.is_dir() else 0,
            "evals": (target / "evals").is_dir(),
            "docs": (target / "docs").is_dir(),
            "skipped_dirs": sorted(name for name in A.SKIP_DIRS if (target / name).exists()),
        },
        "modes": modes,
        "skills": skills,
        "hardcoded_paths": hardcoded,
        "possible_secrets": secrets,
        "findings": findings,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="scan", description="Read-only mechanical scan of a target repository.")
    parser.add_argument("target", help="Explicit target repository path (never assumed from cwd)")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = parser.parse_args(argv)
    result = scan_target(Path(args.target))
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    s = result["summary"]
    print(f"Scan (read-only): {result['target']}")
    print(f"  files={s['files']} modes={s['modes']} skills={s['skills']} scripts={s['scripts']} tests={s['tests']}")
    print(f"  entry={s['entry_files']} spec={s['spec']} readme={s['readme']} evals={s['evals']}")
    if result["findings"]:
        print(f"Findings: {len(result['findings'])}")
        for item in result["findings"]:
            print(f"  [{item['severity']}] {item['code']}: {item['evidence']}")
    else:
        print("Findings: none from mechanical scan (not a substitute for a full audit)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
