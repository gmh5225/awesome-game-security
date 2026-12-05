---
title: Anti-Cheat Detector (Chess)
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/AyanokojiKiyotaka2010__AntiCheatDetector.md
  - wiki/sources/README-categories.md
updated: 2026-12-05
confidence: medium
---

# Anti-Cheat Detector (Chess)

**Anti-Cheat Detector** (AyanokojiKiyotaka2010/AntiCheatDetector) is a **web application** for analyzing chess games and investigating signs of engine or computer assistance. Built with React 19 and TanStack Start, deployed on **Cloudflare Workers**, with **Supabase** authentication and PostgreSQL storage (row-level security for per-user data). It targets chess integrity researchers, community moderators, and analysts who need an evidence-oriented online chess toolkit—not in-game client anti-cheat. (source: wiki/sources/descriptions/AyanokojiKiyotaka2010__AntiCheatDetector.md)

README category: Anti Cheat / Open Source Anti Cheat System.

## Data and analysis

- **PGN ingest** — upload or import PGN files; sync games from Chess.com and Lichess.
- **Engine analysis** — configurable-depth engine-backed move evaluation.
- **Dashboard views** — detector metrics, move tables, think-time charts, phase comparisons, and summary reports.
- **Methodology workflow** — structured logging of falsifiable hypotheses across move selection, timing, historical play, network relationships, consistency, and account behavior; opponent graphs and player trend views support longitudinal review.

## Positioning

Complements federation-scale arbiter platforms such as [[sentinel-anticheat-chess]] and browser Chess.com triage such as [[chess-sentinel]] with a **hosted analyst workbench** for Chess.com/Lichess PGN sync, deep engine replay, and hypothesis-tracked investigations—parallel to [[gomoku-anti-cheat-detector]] post-game engine-replay scoring on casual board sites. Pairs [[detector-operations]] evidence discipline and [[research-rigor]] labeled-session framing; not a substitute for official platform rulings.

## Peers

[[sentinel-anticheat-chess]] · [[chess-sentinel]] · [[chess-anti-cheat]] · [[gomoku-anti-cheat-detector]] · [[chessking]]

## Links

- Repo: https://github.com/AyanokojiKiyotaka2010/AntiCheatDetector

## Related

[[overviews/anti-cheat]] · [[ai-aimbot-detection]] · [[detector-operations]] · [[research-rigor]]