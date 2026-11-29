---
title: inputseal
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/jawaadalah__inputseal.md
updated: 2026-11-29
confidence: high
---

# inputseal

**inputseal** (jawaadalah) is a single-file **Python** CLI that scores whether a game session was driven by a human or an automated script using **only inter-input timing gaps**. It ingests **JSONL** logs of input events with millisecond timestamps, computes deterministic statistics—interval coefficient of variation, **Shannon entropy**, mode dominance, burst rate, lag autocorrelation—and compares them to documented thresholds to emit **HUMAN-LIKE**, **SUSPICIOUS**, **BOT-LIKE**, or **INSUFFICIENT** verdicts with stable exit codes. Stdlib-only: no ML models, no network calls; identical input always yields identical output. Targets play-to-earn titles, competitions, and anti-cheat workflows that need a reproducible timing signal for metronome bots, tight loops, or oddly regular segments inside longer human play. Bundled self-tests cover synthetic human, metronome, loop-bot, and hybrid fixtures. (source: wiki/sources/descriptions/jawaadalah__inputseal.md)

## Workflow

Operators record or export per-session input event streams (key presses, clicks, or analogous events) as JSONL with timestamps, then run the CLI offline. Metrics flag unnaturally low entropy, dominant fixed intervals, or periodic burst patterns typical of scripted input loops—complementary to server-side autoclicker heuristics such as [[tfg-anticheat-serverside]] and broader telemetry ML benches such as [[apex-anticheat-lab]], without requiring labeled training data.

## Links

- Repo: https://github.com/jawaadalah/inputseal

## See also

[[apex-anticheat-lab]] · [[chess-anti-cheat]] · [[concepts/ai-aimbot-detection]] · [[overviews/anti-cheat]] · [[research-rigor]]