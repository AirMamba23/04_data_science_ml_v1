# Data Science, ML & Statistik — Playbook & Wissenschaftliche Basis

**Nicht in `CLAUDE.md`/`AGENTS.md` laden.**

## Studien-Grundlage (2025–2026)
- *Profit Mirage / FinLake-Bench* (arXiv 2025): Backtest-Gewinne durch LLM-Memorization verschwinden **out-of-sample** → strikte Post-Cutoff-/OOS-Prüfung.
- *Benchmark Leakage Trap* (`arXiv:2602.13626`): Trainings-/Evaluations-Kontamination verzerrt Metriken massiv.
- *Evaluation of Data Leakage Risks in Tool-Using LLM Agents* (Singapore & Korea AISI, Jun 2026): Hohe Task-Erfolgsraten treten **gleichzeitig** mit schwerem Over-Fetching/Datenleck auf.
- *AgentLeak* (arXiv Feb 2026): In Multi-Agent-Pipelines erreichte das Leakage über **unüberwachte interne Kanäle** bis zu **68,8%**.
- *LMR-Bench / PaperBench / MLE-bench* (2025): Reproduzierbarkeit erfordert End-to-End-Ausführung mit gepinnten Seeds & Daten-Hashes.

## Startprompts (Copy-Paste)
- **Saubere Pipeline:** `Analysiere [DATASET] für Zielmetrik [METRIC]. Zuerst Spalten minimieren (kein SELECT *), temporalen/grouped Split einfrieren, dann Dumb Baseline + CV-CI loggen.`
- **Leakage-Audit:** `Prüfe Notebook & Pipeline read-only mit leakage-auditor auf Pre-Split-Fitting, Benchmark-Kontamination und gespeicherte PII-Outputs in .ipynb.`
