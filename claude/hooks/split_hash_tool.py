#!/usr/bin/env python3
"""Functional Upgrade (Data Science & ML v1): split_hash_tool.py

Verifies train/test CSV integrity before modeling:
- deterministic SHA-256 hashes of both files (reproducibility freeze)
- exact entity/ID overlap detection (group leakage)
- optional temporal leakage check (`max(train.time) > min(test.time)`)
Usage:
  py -3 -B split_hash_tool.py train.csv test.csv [--id-col user_id] [--time-col created_at]
Zero external dependencies.
"""
from __future__ import annotations

import csv
import hashlib
import sys
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def read_column(path: Path, col: str) -> list[str]:
    with path.open("r", encoding="utf-8-sig", errors="replace", newline="") as f:
        reader = csv.DictReader(f)
        return [str(row.get(col, "")).strip() for row in reader if row.get(col) is not None]


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print("Usage: split_hash_tool.py <train.csv> <test.csv> [--id-col COL] [--time-col COL]")
        return 2
    train_p, test_p = Path(argv[1]).resolve(), Path(argv[2]).resolve()
    id_col = argv[argv.index("--id-col") + 1] if "--id-col" in argv else None
    time_col = argv[argv.index("--time-col") + 1] if "--time-col" in argv else None

    issues: list[str] = []
    if id_col:
        overlap = set(read_column(train_p, id_col)) & set(read_column(test_p, id_col))
        overlap.discard("")
        if overlap:
            issues.append(f"ID_OVERLAP ({id_col}): {len(overlap)} shared ID(s)")
    if time_col:
        tr_t = [t for t in read_column(train_p, time_col) if t]
        te_t = [t for t in read_column(test_p, time_col) if t]
        if tr_t and te_t and max(tr_t) > min(te_t):
            issues.append(f"TEMPORAL_LEAKAGE ({time_col}): max_train={max(tr_t)} > min_test={min(te_t)}")

    status = "BLOCK" if issues else "FROZEN"
    print(f"ML_VERIFY: split={status} | train_sha={sha256_file(train_p)} | test_sha={sha256_file(test_p)}")
    for i in issues:
        print(f"  - {i}")
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
