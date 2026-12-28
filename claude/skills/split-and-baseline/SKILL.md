---
name: split-and-baseline
description: "Design leakage-free temporal, grouped, or stratified splits and establish mandatory trivial baselines before tuning models. Do NOT use for UI/frontend tasks."
---
# Split Freeze & Baseline Protocol

1. **Respect Structure:** Use chronological splits for time-series, `GroupKFold` for repeated entities/users, and stratified splits for imbalanced labels.
2. **Freeze Before Preprocessing:** Fit scalers, imputers, PCA, and encoders strictly on `train` folds inside a Pipeline.
3. **Record Dumb Baseline First:** Run majority/median/lag-1/simple linear baseline and log it before any hyperparameter search.
