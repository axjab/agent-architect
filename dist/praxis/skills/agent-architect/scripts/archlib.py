"""Shared stdlib helpers for Agent Architect deterministic tools."""
from __future__ import annotations

import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILL_DIR = REPO / "skills" / "agent-architect"
DIST_DIR = REPO / "dist" / "praxis" / "skills" / "agent-architect"
EXPORT_DIRS = ("modes", "references", "templates", "scripts")
SKIP_DIRS = {".git", "__pycache__", ".cache", ".locks", "local", "secrets", "node_modules"}

SECRET_PATTERNS = {
    "aws_access_key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "openai_like_key": re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"),
    "github_pat": re.compile(r"\bghp_[A-Za-z0-9]{20,}\b"),
    "private_key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "google_api_key": re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b"),
}
HARDCODED_PATH_RE = re.compile(r"(?<![A-Za-z0-9_])/(?:home|Users|workspace)/[A-Za-z0-9._-]+")
REF_TOKEN_RE = re.compile(r"`([^`\n]+)`")
PATH_TOKEN_RE = re.compile(r"^(modes|references|templates|scripts|bin|evals|docs|research|skills|dist)/[A-Za-z0-9_./-]+$")


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def data_dir() -> Path:
    raw = os.environ.get("ARCHITECT_DATA_DIR", "").strip()
    return Path(raw).expanduser() if raw else Path.home() / "data" / "agent-architect"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def load_json(path: Path, default=None):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default


def dump_json(path: Path, data) -> None:
    write_text(path, json.dumps(data, indent=2, sort_keys=True) + "\n")


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    return slug or "item"


def iter_files(root: Path, skip_prefixes: tuple[str, ...] = ()):
    root = root.resolve()
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        if any(rel == p.rstrip("/") or rel.startswith(p) for p in skip_prefixes):
            continue
        yield path, rel


def parse_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    raw = text[4:end]
    body = text[end + 5 :]
    meta: dict = {}
    for line in raw.splitlines():
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip().strip('"').strip("'")
    return meta, body


def secret_findings(text: str) -> list[tuple[str, str]]:
    found = []
    for kind, pattern in SECRET_PATTERNS.items():
        match = pattern.search(text)
        if match:
            found.append((kind, match.group(0)[:8] + "…"))
    return found


def hardcoded_path_findings(text: str) -> list[str]:
    return HARDCODED_PATH_RE.findall(text)
