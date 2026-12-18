---
title: EpicGames-API
kind: entity
topics: [anti-cheat, game-network]
sources:
  - wiki/sources/descriptions/pharos-off__EpicGames-API.md
updated: 2026-12-18
confidence: medium
---

# EpicGames-API

A provider-neutral **Node.js mock API server and interactive console** designed to manage, display, and analyze game data, player profiles, match details, and fair-play signals. Written with native Node.js and containing no external production dependencies, the application serves as an integration bridge and reference model for platform engineers, game security teams, and anti-cheat analysts. (source: wiki/sources/descriptions/pharos-off__EpicGames-API.md)

## Simulated telemetry and integration

For ease of local development, the framework features a simulated telemetry and data provider alongside a flexible integration framework for internal data pipelines and authorization hooks. This allows developers and security analysts to test match ingestion, player ranking adjustments, and telemetry streams under realistic scenarios. (source: wiki/sources/descriptions/pharos-off__EpicGames-API.md)

## Heuristic scoring engine

The project includes a rule-based heuristic analyzer that evaluates player match statistics to compute a suspicious activity score and flag players for manual review. Tracked performance indicators include:
- **Action rates:** Verifying humanly possible actions-per-minute (APM) thresholds.
- **Hit ratios:** Auditing accuracy trends to flag abnormal consistency.
- **Headshot accuracy:** Analyzing outlier headshot-to-kill distributions.

The scoring algorithms can recommend flagged profiles to a manual review queue, showing which telemetry metrics exceeded confidence limits. (source: wiki/sources/descriptions/pharos-off__EpicGames-API.md)

## Security and OpenAPI compliance

Built with security in mind, this OpenAPI-compliant framework features secure endpoint definitions and authorization controls, serving as a secure sandbox model for backend developers designing modern match statistics pipelines. (source: wiki/sources/descriptions/pharos-off__EpicGames-API.md)

## Links

- Repo: https://github.com/pharos-off/EpicGames-API

## Related

[[overviews/anti-cheat]] · [[overviews/game-network]] · [[detect-fps-hackers]] · [[cs2-tracker]] · [[aimguard]] · [[concepts/detector-operations]]
