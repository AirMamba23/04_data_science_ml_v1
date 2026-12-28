# Data Science, ML & Statistics — Playbook & Scientific Basis

**Do not load into `CLAUDE.md`/`AGENTS.md`.**

## Research Basis (2025–2026)
- *Profit Mirage / FinLake-Bench* (arXiv 2025): Backtest gains from LLM memorization vanish **out-of-sample** → strict post-cutoff/OOS validation.
- *Benchmark Leakage Trap* (`arXiv:2602.13626`): Training/evaluation contamination massively distorts metrics.
- *Evaluation of Data Leakage Risks in Tool-Using LLM Agents* (Singapore & Korea AISI, Jun 2026): High task success rates occur **at the same time** as severe over-fetching/data leakage.
- *AgentLeak* (arXiv Feb 2026): In multi-agent pipelines, leakage via **unmonitored internal channels** reached up to **68.8%**.
- *LMR-Bench / PaperBench / MLE-bench* (2025): Reproducibility requires end-to-end execution with pinned seeds & data hashes.

## Starter Prompts (Copy-Paste)
- **Clean pipeline:** `Analyze [DATASET] for target metric [METRIC]. First minimize columns (no SELECT *), freeze the temporal/grouped split, then log a dumb baseline + CV CI.`
- **Leakage audit:** `Check the notebook & pipeline read-only with leakage-auditor for pre-split fitting, benchmark contamination, and saved PII outputs in .ipynb.`
