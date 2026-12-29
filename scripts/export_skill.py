#!/usr/bin/env python3
"""Deterministically export canonical resources to the installable skill and Praxis distribution."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import archlib as A


def exportable(rel: str) -> bool:
    if rel in A.REPO_ONLY_SCRIPTS:
        return False
    if rel.startswith("research/"):
        return rel == "research/register.json"
    if rel.startswith("docs/"):
        return rel in {"docs/operator-guide.md", "docs/threat-model.md"}
    if rel.startswith("evals/"):
        return rel == "evals/rubric.md"
    return True


def canonical_files() -> dict[str, str]:
    files: dict[str, str] = {}
    for dirname in A.EXPORT_DIRS:
        base = A.REPO / dirname
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file() or path.is_symlink():
                continue
            rel = path.relative_to(A.REPO).as_posix()
            if "__pycache__" in path.parts or path.suffix in (".pyc", ".pyo") or not exportable(rel):
                continue
            files[rel] = A.sha256_file(path)
    return files


def package_files(package: Path) -> dict[str, str]:
    files: dict[str, str] = {}
    for dirname in A.EXPORT_DIRS:
        base = package / dirname
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file() or path.is_symlink():
                continue
            rel = path.relative_to(package).as_posix()
            if "__pycache__" in path.parts or path.suffix in (".pyc", ".pyo"):
                continue
            files[rel] = A.sha256_file(path)
    return files


def check_package_references(package: Path, label: str) -> list[str]:
    errors: list[str] = []
    scan_paths = [package / "SKILL.md"]
    for dirname in ("modes", "references", "templates", "docs", "research", "evals"):
        base = package / dirname
        if base.is_dir():
            scan_paths.extend(sorted(base.rglob("*.md")))
    scan_paths = sorted({p for p in scan_paths if p.is_file()})
    for path in scan_paths:
        if not path.is_file():
            continue
        rel = path.relative_to(package).as_posix()
        for token in A.REF_TOKEN_RE.findall(A.read_text(path)):
            token = token.strip()
            if not A.PATH_TOKEN_RE.match(token):
                continue
            if not (package / token.rstrip("/")).exists():
                errors.append(f"package reference: {label}/{rel} references missing `{token}`")
    return errors


def check_drift() -> list[str]:
    errors: list[str] = []
    canonical = canonical_files()
    for package, label in ((A.SKILL_DIR, "skills/agent-architect"),
                           (A.DIST_DIR, "dist/praxis/skills/agent-architect")):
        actual = package_files(package)
        if not (package / "SKILL.md").is_file():
            errors.append(f"package: {label} missing SKILL.md")
        missing = sorted(set(canonical) - set(actual))
        extra = sorted(set(actual) - set(canonical))
        changed = sorted(rel for rel in set(canonical) & set(actual) if canonical[rel] != actual[rel])
        if missing:
            errors.append(f"package drift: {label} missing {', '.join(missing[:8])}")
        if extra:
            errors.append(f"package drift: {label} has unexpected {', '.join(extra[:8])}")
        if changed:
            errors.append(f"package drift: {label} differs from canonical: {', '.join(changed[:8])}")
        errors.extend(check_package_references(package, label))
    if (A.SKILL_DIR / "SKILL.md").is_file() and (A.DIST_DIR / "SKILL.md").is_file():
        if (A.SKILL_DIR / "SKILL.md").read_bytes() != (A.DIST_DIR / "SKILL.md").read_bytes():
            errors.append("package drift: dist SKILL.md differs from skills/agent-architect/SKILL.md")
        for name in ("PACKAGE.json",):
            left, right = A.SKILL_DIR / name, A.DIST_DIR / name
            if not left.is_file() or not right.is_file():
                errors.append(f"package: missing {name} in skill or Praxis distribution")
            elif left.read_bytes() != right.read_bytes():
                errors.append(f"package drift: {name} differs between skill and Praxis distribution")
        manifest = A.load_json(A.SKILL_DIR / "PACKAGE.json", {}) or {}
        if manifest.get("skill_entry_sha256") != A.sha256_file(A.SKILL_DIR / "SKILL.md"):
            errors.append("package: PACKAGE.json skill_entry_sha256 mismatch")
        if manifest.get("files") != canonical:
            errors.append("package: PACKAGE.json file hashes differ from canonical source")
    else:
        errors.append("package: SKILL.md missing in skill or Praxis distribution")
    return errors


def export_all() -> None:
    if not (A.SKILL_DIR / "SKILL.md").is_file():
        raise SystemExit(f"Cannot export: missing {A.SKILL_DIR / 'SKILL.md'}")
    canonical = canonical_files()
    # Remove generated resources while preserving canonical SKILL.md.
    for dirname in A.EXPORT_DIRS:
        target = A.SKILL_DIR / dirname
        if target.exists():
            shutil.rmtree(target)
    for rel in canonical:
        src = A.REPO / rel
        dst = A.SKILL_DIR / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    manifest = {
        "name": "agent-architect",
        "version": "1.0.0",
        "canonical_root": ".",
        "exported_dirs": list(A.EXPORT_DIRS),
        "excluded": sorted(A.REPO_ONLY_SCRIPTS) + ["evals/fixtures/"],
        "files": canonical,
        "skill_entry_sha256": A.sha256_file(A.SKILL_DIR / "SKILL.md"),
        "generated_by": "scripts/export_skill.py",
        "note": "Generated copies of canonical repo resources; edit root source and re-run export.",
    }
    A.dump_json(A.SKILL_DIR / "PACKAGE.json", manifest)
    # Praxis replacement distribution: complete copy of the self-contained skill package.
    if A.DIST_DIR.exists():
        shutil.rmtree(A.DIST_DIR)
    shutil.copytree(A.SKILL_DIR, A.DIST_DIR, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo"))


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="export-skill", description="Export or verify Agent Architect skill packages.")
    parser.add_argument("--check", action="store_true", help="Verify generated packages match canonical source")
    args = parser.parse_args(argv)
    if args.check:
        errors = check_drift()
        if errors:
            for error in errors:
                print(f"FAIL: {error}", file=sys.stderr)
            return 1
        print("OK: skill and Praxis packages match canonical resources and resolve all package references.")
        return 0
    export_all()
    print("Exported skills/agent-architect/ and dist/praxis/skills/agent-architect/ from canonical resources.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
