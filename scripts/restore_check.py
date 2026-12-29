#!/usr/bin/env python3
"""Validate that ARCHITECT_DATA_DIR's latest git snapshot restores cleanly."""
from __future__ import annotations

import argparse
import io
import sys
import tarfile
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import archlib as A


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="restore-check", description="Validate a clean restore of private state.")
    parser.parse_args(argv)
    data = A.data_dir()
    if not (data / ".git").is_dir():
        print(f"No data-root git snapshots yet in {data}. Run `just snapshot` first.", file=sys.stderr)
        return 1
    archive = __import__("subprocess").run(
        ["git", "-C", str(data), "archive", "--format=tar", "HEAD"],
        capture_output=True,
    )
    if archive.returncode != 0:
        print(archive.stderr.decode("utf-8", errors="replace") or "git archive failed", file=sys.stderr)
        return 1
    with tempfile.TemporaryDirectory(prefix="agent-architect-restore-") as tmp:
        target = Path(tmp)
        try:
            with tarfile.open(fileobj=io.BytesIO(archive.stdout)) as tf:
                tf.extractall(target, filter="data")
        except (tarfile.TarError, OSError) as exc:
            print(f"Snapshot extraction failed: {exc}", file=sys.stderr)
            return 1
        files = sorted(p for p in target.rglob("*") if p.is_file())
        if not (target / "CONTEXT.md").is_file():
            print("Restored snapshot is missing CONTEXT.md.", file=sys.stderr)
            return 1
        if not (target / "checkpoint.md").is_file():
            print("Restored snapshot is missing checkpoint.md.", file=sys.stderr)
            return 1
        print(f"OK: restored {len(files)} files from HEAD into a clean directory and found required state.")
        return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
