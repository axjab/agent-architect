#!/usr/bin/env python3
"""Check Agent Architect environment, repository and optional private data root."""
from __future__ import annotations

import importlib.util
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import archlib as A


def main(argv: list[str]) -> int:
    quiet = "--quiet" in argv
    require_data = "--require-data" in argv
    fails: list[str] = []
    warns: list[str] = []
    oks: list[str] = []

    if sys.version_info < (3, 10, 12):
        fails.append(f"Python 3.10.12+ required; found {sys.version.split()[0]}")
    else:
        oks.append(f"Python {sys.version.split()[0]}")
    if shutil.which("git"):
        oks.append("git available")
    else:
        warns.append("git not found; snapshot/restore unavailable")
    for rel in ("AGENTS.md", "SPEC.md", "skills/agent-architect/SKILL.md", "scripts/validate.py"):
        if not (A.REPO / rel).is_file():
            fails.append(f"missing repository file: {rel}")
    if not fails:
        oks.append("repository layout present")

    data = A.data_dir()
    if data.is_dir():
        if not (data / "CONTEXT.md").is_file():
            warns.append(f"data root exists but CONTEXT.md is missing: {data}")
        if not (data / "projects").is_dir():
            warns.append(f"data root exists but projects/ is missing: {data}")
        oks.append(f"data root: {data}")
    elif require_data:
        fails.append(f"data root missing: {data}; run `just init-data`")
    else:
        warns.append(f"data root not initialized: {data}; run `just init-data` for persistent projects")

    if not quiet:
        for item in oks:
            print(f"OK: {item}")
        for item in warns:
            print(f"WARN: {item}")
        for item in fails:
            print(f"FAIL: {item}", file=sys.stderr)
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
