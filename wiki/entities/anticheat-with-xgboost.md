---
title: AntiCheat-with-XGBoost
kind: entity
topics: [anti-cheat, game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/PanodManodee__AntiCheat-with-XGBoost.md
updated: 2026-11-29
confidence: medium
---

# AntiCheat-with-XGBoost

**AntiCheat-with-XGBoost** (PanodManodee/AntiCheat-with-XGBoost) is a **server-side network cheat detection** research pipeline for an **Unreal Engine 5** Lyra shooter. Labelled match captures pair **raw UDP pcaps** with **ground-truth server logs**; a Python workflow decodes the UE5 wire protocol, joins packets to trace data, and exports labelled features for modelling. A vendored UE5 network client supports bit-level parsing and handshake handling. Jupyter notebooks train **multi-label XGBoost** classifiers on **sliding-window player aggregates** to flag cheats such as denial-of-service, lag switches, aimbots, wallhacks, and hit redirection. Core tooling is Python with pandas, scapy, protobuf, scikit-learn, and XGBoost. It targets game security researchers and anti-cheat engineers who want a reproducible, **network-traffic-based** approach to detecting common exploit classes **without client instrumentation**. (source: wiki/sources/descriptions/PanodManodee__AntiCheat-with-XGBoost.md)

Contrasts with tabular **match-stat** ML benches such as [[ban-hammer]] and CS2 demo parsers such as [[nullcs]] by grounding labels in **pcap ↔ server-log alignment** and UE5 protocol decode rather than in-game scoreboards or `.dem` kinematics alone.

## Links

- Repo: https://github.com/PanodManodee/AntiCheat-with-XGBoost (Anti Cheat / Machine Learning)

## Related

[[ban-hammer]] · [[cs2-anti-cheat-ml-research]] · [[anticheat-engine]] · [[ai-aimbot-detection]] · [[network-environment-evidence]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]