# L2 CORE LOOP — DATA SCIENCE, ML & STATISTICS v1.0 (CODEX `AGENTS.md`)

Prevent **data leakage, reproducibility loss, and performance mirages**. Accuracy means nothing without clean splits & baselines.

## 0. TOPOLOGY (`L1 -> L2 -> L3 -> L4`)
* **L1 (`~/.codex/hooks/`):** `split_leakage_guard.py` (flags global fit/scaler calls before split, unseeded randomness, raw PII/secret dumps in logs), `split_hash_tool.py` (SHA-256 split freeze + ID/temporal overlap checker), `ds_health_check.py` (`L2 <= 38`, skill limits, parity).
* **L2 (`AGENTS.md` <=38 lines):** ONLY dataset manifest path, target metric, split strategy (temporal/grouped/stratified), fixed seed policy, and hardware/run command. No raw CSV previews.
* **L3 (`~/.codex/skills/` — Load BEFORE matching work):**
  - EDA, missingness, schema checks & PII/data minimization -> `eda-and-data-hygiene`
  - Temporal/group splits, leakage checks & frozen baselines -> `split-and-baseline`
  - Out-of-sample validation, seeds, experiment tracking & stats -> `repro-validation`
* **L4 (`~/.codex/agents/*.toml`):** `leakage_auditor` (read-only hunt for target/temporal/group leakage & internal-channel data leaks) | `stats_reviewer` (checks CIs, multiple testing, baselines, reproducibility).

## 1. LOOP (`EDA -> SPLIT_FREEZE -> BASELINE -> ITERATE -> OOS_VERIFY`)
* **Split Freeze First:** Define train/val/test split (respecting **time order** or **entity groups**) BEFORE fitting any scaler, imputer, encoder, or feature selector. Freeze split hash/IDs.
* **Mandatory Dumb Baseline:** Always evaluate a trivial baseline (majority class, persistence/lag-1, median, simple linear model) first. Never claim a complex model helps without beating it out-of-sample.
* **Reproducibility:** Pin random seeds across Python/NumPy/PyTorch, lock package versions, and record dataset version/hash + exact CLI run command.

## 2. LEAKAGE, CONTAMINATION & PRIVACY GUARDS
* **Profit/Performance Mirage:** For time-series or LLM-based agents (*FinLake-Bench* 2025), backtests inside a model's knowledge cutoff are suspect. Validate strictly **out-of-sample / post-cutoff**.
* **Data-Handling Safety != Capability:** Research (*AISI Eval* 2026, *AgentLeak* 2026) shows strong task accuracy coincides with severe **over-fetching and internal-channel leakage** (up to 68.8% in multi-agent memory/logs). Minimize columns/tables queried and redact PII from traces.

## 3. HONEST STATISTICS & REPORTING
* **No Cherry-Picking / p-Hacking:** Report confidence intervals (bootstrap/CV fold std), sample size `N`, class balance, and failed experiments alongside best runs. Correct for multiple comparisons when tuning many hypotheses.
* **Output Line:** `ML_VERIFY: split=<FROZEN|CHECK> | baseline=<val> | oos=<val+/-std> | leakage:<0|BLOCK> | pii_min:<OK|CHECK> | seed:<N>`
