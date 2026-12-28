#!/usr/bin/env python3
"""L1 Guard (Data Science & ML v1): split_leakage_guard.py

Scans working diff, staged diff, untracked files, and Jupyter notebooks (.ipynb) for:
- train_test_split without random_state=
- SELECT * over-fetching
- fit_transform / fit_resample / scaler .fit( on full df/data/X
- uncleaned Jupyter notebook cell outputs (PII/data leakage risk)
- hardcoded secrets/tokens
Zero external dependencies.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

COMMENT_PREFIXES = ("#", "//")
CODE_EXTS = {".py", ".sql", ".r", ".yml", ".yaml", ".toml"}
CHECKS = [
    ("UNSEEDED_SPLIT", re.compile(r"train_test_split\((?!.*random_state=)", re.I)),
    ("SQL_SELECT_STAR_OVERFETCH", re.compile(r"\bSELECT\s+\*\s+FROM\b", re.I)),
    ("FULL_DF_FIT_LEAKAGE", re.compile(r"\.(?:fit_transform|fit_resample|fit)\(\s*(?:df|data|X)\s*[,)]")),
    ("POSSIBLE_SECRET_IN_NB", re.compile(r"(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][A-Za-z0-9_./+-]{16,}['\"]", re.I)),
]


def collect_added_lines(repo: Path) -> list[tuple[str, str]]:
    lines: list[tuple[str, str]] = []
    for cmd in (["git", "diff", "-U0"], ["git", "diff", "--cached", "-U0"]):
        try:
            r = subprocess.run(cmd, cwd=repo, capture_output=True, text=True, check=False)
            if r.returncode != 0:
                continue
        except OSError:
            continue
        cur = "<diff>"
        for ln in r.stdout.splitlines():
            if ln.startswith("+++ b/"):
                cur = ln[6:].strip()
            elif ln.startswith("+") and not ln.startswith("+++"):
                lines.append((cur, ln[1:]))
    try:
        u = subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], cwd=repo, capture_output=True, text=True, check=False)
        if u.returncode == 0:
            for rel in u.stdout.splitlines():
                rel = rel.strip()
                p = repo / rel
                if p.is_file() and p.suffix.lower() in CODE_EXTS and p.stat().st_size <= 200_000:
                    for txt in p.read_text(encoding="utf-8", errors="ignore").splitlines():
                        lines.append((rel, txt))
    except OSError:
        pass
    return lines


def check_notebooks(repo: Path) -> list[str]:
    findings: list[str] = []
    changed: set[str] = set()
    for cmd in (["git", "diff", "--name-only"], ["git", "diff", "--cached", "--name-only"], ["git", "ls-files", "--others", "--exclude-standard"]):
        try:
            r = subprocess.run(cmd, cwd=repo, capture_output=True, text=True, check=False)
            if r.returncode == 0:
                changed.update(ln.strip() for ln in r.stdout.splitlines() if ln.strip().endswith(".ipynb"))
        except OSError:
            pass
    for rel in sorted(changed):
        p = repo / rel
        if not p.is_file():
            continue
        try:
            nb = json.loads(p.read_text(encoding="utf-8", errors="replace"))
        except Exception:
            continue
        non_empty = sum(1 for c in nb.get("cells", []) if c.get("outputs"))
        if non_empty:
            findings.append(f"[IPYNB_OUTPUTS] {rel}: {non_empty} cell(s) have saved outputs (clear before commit to prevent PII leakage)")
    return findings


def scan_text_lines(lines: list[tuple[str, str]]) -> list[str]:
    findings: list[str] = []
    for loc, raw in lines:
        if loc.endswith(".md"):
            continue
        s = raw.strip()
        if not s or s.startswith(COMMENT_PREFIXES):
            continue
        for label, rx in CHECKS:
            if rx.search(s):
                findings.append(f"[{label}] {loc}: {s[:100]}")
    return findings


def main(argv: list[str]) -> int:
    repo = Path(argv[1]).resolve() if len(argv) > 1 else Path.cwd().resolve()
    findings = scan_text_lines(collect_added_lines(repo)) + check_notebooks(repo)
    if findings:
        print(f"SPLIT_LEAKAGE_GUARD: CHECK ({len(findings)} finding(s))")
        for f in findings:
            print(f"  - {f}")
        return 1
    print("SPLIT_LEAKAGE_GUARD: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
