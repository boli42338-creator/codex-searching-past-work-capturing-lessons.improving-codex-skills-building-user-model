#!/usr/bin/env python
"""Search local Codex memory, rollout summaries, sessions, skills, and automations."""

from __future__ import annotations

import argparse
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


TEXT_SUFFIXES = {
    ".md",
    ".markdown",
    ".txt",
    ".json",
    ".jsonl",
    ".toml",
    ".yaml",
    ".yml",
    ".log",
}


@dataclass
class Match:
    score: int
    path: Path
    line_number: int
    line: str


def default_codex_home() -> Path:
    env = os.environ.get("CODEX_HOME")
    if env:
        return Path(env).expanduser()
    return Path.home() / ".codex"


def iter_files(paths: Iterable[Path], max_bytes: int) -> Iterable[Path]:
    for root in paths:
        if not root.exists():
            continue
        candidates = [root] if root.is_file() else root.rglob("*")
        for path in candidates:
            if not path.is_file():
                continue
            if path.suffix.lower() not in TEXT_SUFFIXES:
                continue
            try:
                if path.stat().st_size > max_bytes:
                    continue
            except OSError:
                continue
            yield path


def compile_terms(query: str) -> list[re.Pattern[str]]:
    words = [w for w in re.split(r"\s+", query.strip()) if w]
    if not words:
        raise SystemExit("Query is empty.")
    return [re.compile(re.escape(w), re.IGNORECASE) for w in words]


def score_line(line: str, terms: list[re.Pattern[str]]) -> int:
    score = 0
    for term in terms:
        hits = term.findall(line)
        if hits:
            score += 3 + len(hits)
    lower = line.lower()
    for marker in ("rollout_path", "thread_id", "user preferences", "symptom", "fix", "learnings"):
        if marker in lower:
            score += 1
    return score


def search(paths: list[Path], query: str, max_bytes: int) -> list[Match]:
    terms = compile_terms(query)
    matches: list[Match] = []
    for path in iter_files(paths, max_bytes=max_bytes):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for number, line in enumerate(text.splitlines(), start=1):
            score = score_line(line, terms)
            if score:
                matches.append(Match(score=score, path=path, line_number=number, line=line.strip()))
    matches.sort(key=lambda m: (-m.score, str(m.path), m.line_number))
    return matches


def build_roots(codex_home: Path, include_sessions: bool) -> list[Path]:
    roots = [
        codex_home / "memories" / "MEMORY.md",
        codex_home / "memories" / "memory_summary.md",
        codex_home / "memories" / "rollout_summaries",
        codex_home / "automations",
        codex_home / "skills",
    ]
    if include_sessions:
        roots.append(codex_home / "sessions")
    return roots


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass

    parser = argparse.ArgumentParser(description="Search local Codex memory and session evidence.")
    parser.add_argument("query", help="Search query. Use 2-5 specific words when possible.")
    parser.add_argument("--codex-home", default=str(default_codex_home()), help="Codex home directory.")
    parser.add_argument("--limit", type=int, default=30, help="Maximum matches to print.")
    parser.add_argument("--sessions", action="store_true", help="Also search raw session JSONL files.")
    parser.add_argument("--max-bytes", type=int, default=3_000_000, help="Skip files larger than this size.")
    parser.add_argument("--paths", nargs="*", help="Optional explicit paths to search instead of defaults.")
    args = parser.parse_args()

    codex_home = Path(args.codex_home).expanduser()
    roots = [Path(p).expanduser() for p in args.paths] if args.paths else build_roots(codex_home, args.sessions)
    matches = search(roots, args.query, max_bytes=args.max_bytes)

    if not matches:
        print("No matches.")
        return 1

    for match in matches[: args.limit]:
        rel: Path | str = match.path
        try:
            rel = match.path.relative_to(codex_home)
        except ValueError:
            pass
        print(f"{rel}:{match.line_number}: score={match.score}: {match.line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
