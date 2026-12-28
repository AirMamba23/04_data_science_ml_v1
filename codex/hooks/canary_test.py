#!/usr/bin/env python3
"""Self-test canary for split_leakage_guard.py (no git repo required)."""
from __future__ import annotations

import split_leakage_guard as g

BAD = [
    ("train.py", "X_tr, X_te = train_test_split(X, y)"),
    ("query.sql", "SELECT * FROM customers WHERE active = 1"),
    ("prep.py", "X_scaled = scaler.fit_transform(df)"),
    ("prep.py", "scaler.fit(X)"),
]
GOOD = [
    ("train.py", "X_tr, X_te = train_test_split(X, y, random_state=42)"),
    ("query.sql", "SELECT age, churn_label FROM anonymized_features"),
    ("prep.py", "X_tr_scaled = scaler.fit_transform(X_train)"),
]

bad_hits = g.scan_text_lines(BAD)
good_hits = g.scan_text_lines(GOOD)
assert len(bad_hits) == 4, f"expected 4 bad hits, got {len(bad_hits)}: {bad_hits}"
assert len(good_hits) == 0, f"expected 0 good hits, got {len(good_hits)}: {good_hits}"
print("CANARY_04_DATA_SCIENCE: PASS (4/4 bad caught, 0 false positives)")
