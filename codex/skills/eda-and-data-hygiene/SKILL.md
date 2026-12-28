---
name: eda-and-data-hygiene
description: "Explore datasets safely with schema validation, missingness/outlier profiling, and strict PII/column minimization. Do NOT use for final model deployment."
---
# EDA & Data Hygiene

1. **Minimize Columns & Tables:** Never run `SELECT *` on sensitive tables; request only columns needed for the hypothesis (prevents *AISI* over-fetch leakage).
2. **Profile Before Modeling:** Report row counts, duplicates, missingness per column, units, time coverage, and class imbalance.
3. **Redact Internal Channels:** Never dump raw PII/user records into shared agent memory, prompts, or commit logs (*AgentLeak* 2026).
