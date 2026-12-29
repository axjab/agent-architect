#!/usr/bin/env python3
"""Initialize Agent Architect private data root or a project scaffold without overwriting."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import archlib as A

ROOT_DIRS = ("projects", "research/notes", "decisions", "evals/results", "local", ".cache", ".locks")
PROJECT_DIRS = ("decisions", "research/notes", "evals/results", "local")


def create_root(force: bool = False) -> int:
    data = A.data_dir()
    if data.resolve() == Path.home().resolve() and not force:
        print("Refusing to use $HOME as ARCHITECT_DATA_DIR without --force.", file=sys.stderr)
        return 1
    if data.exists() and any(data.iterdir()) and not (data / "CONTEXT.md").is_file() and not force:
        print(
            f"Refusing to initialize non-empty unmarked directory: {data}. "
            "Use an empty/new data directory or pass --force intentionally.",
            file=sys.stderr,
        )
        return 1
    data.mkdir(parents=True, exist_ok=True)
    for rel in ROOT_DIRS:
        (data / rel).mkdir(parents=True, exist_ok=True)
    gitignore = data / ".gitignore"
    needed = ".cache/\n.locks/\nlocal/\nsecrets/\n.*.lock\n"
    if not gitignore.exists():
        A.write_text(gitignore, needed)
    context = data / "CONTEXT.md"
    if not context.exists():
        A.write_text(context, (
            "# Agent Architect private data root\n\n"
            "Operator-owned state for Agent Architect projects. This directory is not part of the\n"
            "public agent-architect repository. Never store secrets here.\n\n"
            "## Map\n\n"
            "| Path | Contents |\n|---|---|\n"
            "| `projects/` | Per-project state, decisions, research notes and eval results |\n"
            "| `research/notes/` | Reusable private research notes |\n"
            "| `decisions/` | Cross-project decision records |\n"
            "| `evals/results/` | Private evaluation records |\n"
            "| `checkpoint.md` | Current objective, target and next safe action |\n\n"
            "Use `just snapshot` / `just restore-check` for local git backups.\n"
        ))
    checkpoint = data / "checkpoint.md"
    if not checkpoint.exists():
        A.write_text(checkpoint, (
            "# Checkpoint\n\n"
            "- Updated: (set date)\n"
            "- Current objective: none\n"
            "- Active target: none\n"
            "- Next safe action: create a project with `scripts/init_data.py --project <slug> --target <path>`\n"
        ))
    print(f"Data root ready: {data}")
    print("Created or kept: " + ", ".join(ROOT_DIRS))
    return 0


def create_project(slug: str, target: str, force: bool = False) -> int:
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", slug):
        print("Project slug must be lowercase letters, digits and hyphens (max 64).", file=sys.stderr)
        return 2
    data = A.data_dir()
    if not (data / "CONTEXT.md").is_file():
        rc = create_root(force=force)
        if rc != 0:
            return rc
    project = data / "projects" / slug
    if project.exists():
        print(f"Project already exists; refusing to overwrite: {project}", file=sys.stderr)
        return 1
    for rel in PROJECT_DIRS:
        (project / rel).mkdir(parents=True, exist_ok=True)
    template = (A.REPO / "templates" / "project-state.md").read_text(encoding="utf-8")
    text = (
        template.replace("{project slug}", slug)
        .replace("{explicit path; do not assume cwd}", target)
        .replace("{YYYY-MM-DD}", A.utc_now()[:10])
    )
    A.write_text(project / "state.md", text)
    print(f"Project ready: {project}")
    print(f"Target recorded: {target}")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="init-data", description="Initialize Agent Architect private data root.")
    parser.add_argument("--project", default="", help="Create a project scaffold under the data root")
    parser.add_argument("--target", default="", help="Explicit target repository path for the project")
    parser.add_argument("--force", action="store_true", help="Allow initializing an unmarked directory intentionally")
    args = parser.parse_args(argv)
    if args.project:
        if not args.target.strip():
            print("--project requires --target <path> (never assume cwd).", file=sys.stderr)
            return 2
        return create_project(args.project, args.target, force=args.force)
    if args.target:
        print("--target is only for --project; no project was created.", file=sys.stderr)
        return 2
    return create_root(force=args.force)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
