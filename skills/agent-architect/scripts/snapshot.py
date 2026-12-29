#!/usr/bin/env python3
"""Commit a local git snapshot of ARCHITECT_DATA_DIR (private state only)."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import archlib as A


def git(data: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(data), *args], capture_output=True, text=True, check=check)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="snapshot", description="Commit a local git snapshot of private state.")
    parser.parse_args(argv)
    data = A.data_dir()
    if not data.is_dir():
        print(f"Data root missing: {data}. Run `just init-data`.", file=sys.stderr)
        return 1
    if not (data / "CONTEXT.md").is_file():
        print(f"Refusing to snapshot an unmarked directory (missing CONTEXT.md): {data}", file=sys.stderr)
        return 1
    if not (data / ".git").is_dir():
        git(data, "init", "-q")
    ignore = data / ".gitignore"
    needed = [".cache/", ".locks/", "local/", "secrets/", ".*.lock"]
    existing = ignore.read_text(encoding="utf-8") if ignore.is_file() else ""
    missing = [item for item in needed if item not in existing.splitlines()]
    if missing:
        A.write_text(ignore, existing.rstrip("\n") + ("\n" if existing.strip() else "") + "\n".join(missing) + "\n")
    added = git(data, "add", "-A", check=False)
    if added.returncode != 0:
        print(added.stderr.strip() or "git add failed (nested repo or unreadable file)", file=sys.stderr)
        return 1
    staged = git(data, "diff", "--cached", "--quiet", check=False)
    if staged.returncode == 0:
        print("No changes to snapshot.")
        return 0
    result = git(
        data, "-c", "user.name=agent-architect", "-c", "user.email=agent-architect@local",
        "commit", "-q", "-m", f"snapshot: {A.utc_now()}",
        check=False,
    )
    if result.returncode != 0:
        print(result.stderr.strip() or "git commit failed", file=sys.stderr)
        return 1
    rev = git(data, "rev-parse", "--short", "HEAD").stdout.strip()
    print(f"Snapshot {rev} recorded in {data}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
