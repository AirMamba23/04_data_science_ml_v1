---
name: repro-validation
description: "Validate ML/statistical claims out-of-sample with pinned seeds, confidence intervals, and full experiment logging. Do NOT use for exploratory sketches."
---
# Reproducible Out-of-Sample Validation

1. **Pin Everything:** Seeds (Python/NumPy/framework), dependency lockfile, data hash, and exact CLI command.
2. **Report Uncertainty:** Always include CV fold std or bootstrap 95% CIs, sample size `N`, and post-cutoff OOS results when using historical/LLM data.
3. **Log Negative Results:** Track rejected features/models to prevent selection bias and accidental p-hacking.
