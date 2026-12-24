---
title: pubg-cheater-detection
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/lZXGl__pubg-cheater-detection.md
updated: 2026-12-24
confidence: medium
---

# pubg-cheater-detection

**pubg-cheater-detection** (lZXGl) is an end-to-end machine learning and rule-based pipeline designed to detect physically impossible and behaviorally anomalous gameplay in **PlayerUnknown's Battlegrounds (PUBG)** player match records. Analyzing a dataset of **4.45M match records**, the platform combines an **eight-model machine learning suite** (including decision trees, random forests, XGBoost, and LightGBM) with **fifteen custom domain-specific gameplay rules** to flag potential cheaters. The workflow integrates stratified group cross-validation to prevent match-ID leakage, feature engineering for match-relative telemetry, and **TreeSHAP explainability** to highlight top feature contributions. Additionally, it features a dark-themed interactive **FastAPI** web interface that provides live single-player scanning, model performance comparisons, and bulk CSV validation for game security analysts and anti-cheat triage. (source: wiki/sources/descriptions/lZXGl__pubg-cheater-detection.md)

## Capabilities

- **Hybrid Detection Engine** — Integrates eight machine learning models (XGBoost, LightGBM, Random Forests, Decision Trees, etc.) alongside fifteen custom domain-specific physics and gameplay rules to flag anomalies.
- **Leakage-Free Validation** — Implements stratified group cross-validation utilizing match IDs as groups to ensure robust generalization and prevent evaluation leakage.
- **Explainable AI (XAI)** — Leverages TreeSHAP to compute SHAP values, providing transparent game security analysts with feature-level explanations of model predictions.
- **Interactive Triage Web UI** — A FastAPI-powered dark-themed dashboard supporting bulk CSV validation, live player lookup/scanning, and comparative model performance metrics.

## Positioning

Server-side or offline tabular telemetry analysis on large-scale PUBG player logs. It complements big-data PySpark pipelines like [[pubg-bigdata-analytics]], official match API ingestion utilities like [[pubg-match-pipeline]], and CS2 demo-based behavioral pipelines like [[cs2guard]] or [[ban-hammer]]. Scores and SHAP features are prioritized as triage indicators—pair with [[detector-operations]] and [[research-rigor]] for manual review rather than immediate automated ban waves. (source: wiki/sources/descriptions/lZXGl__pubg-cheater-detection.md)

## Links

- Repo: https://github.com/lZXGl/pubg-cheater-detection [An end-to-end imbalanced binary classification pipeline and machine learning rule-based anomaly flagging system analyzing 4.45M PUBG match records to detect anomalous gameplay]

## Related

[[pubg-bigdata-analytics]] · [[pubg-match-pipeline]] · [[cs2guard]] · [[ban-hammer]] · [[detector-operations]] · [[overviews/anti-cheat]] · [[concepts/ai-aimbot-detection]]
