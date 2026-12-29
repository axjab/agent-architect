#!/usr/bin/env python3
"""Synthetic clean fixture script: append one dated note; check mode is read-only."""
from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--path", default="log.txt")
    parser.add_argument("--note", default="")
    parser.add_argument("--actor", default="fixture")
    args = parser.parse_args(argv)
    path = Path(args.path)
    if args.check:
        if not path.is_file() or not path.read_text(encoding="utf-8").strip():
            print("check failed: log file is missing or empty", file=sys.stderr)
            return 1
        print("check complete: log file exists and is non-empty (synthetic fixture)")
        return 0
    note = args.note.strip()
    if not note:
        print("note must not be empty", file=sys.stderr)
        return 2
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with path.open("a", encoding="utf-8") as handle:
        handle.write(f"{stamp} {args.actor}: {note}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
