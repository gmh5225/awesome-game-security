---
title: Knightmare
kind: entity
topics: [game-hacking, anti-cheat]
sources:
  - wiki/sources/descriptions/gyatstian__knightmare.md
updated: 2026-12-28
confidence: medium
---

# Knightmare

**Knightmare** (gyatstian/knightmare) is a Tampermonkey userscript that adds cheats and quality-of-life features to **chess.com**. It runs a [[stockfish]] engine locally in the browser and can either suggest moves or play them itself. It is written in JavaScript with a small Node.js build script. (source: wiki/sources/descriptions/gyatstian__knightmare.md)

## How it works

| Stage | What the source describes |
|-------|---------------------------|
| Position input | Reads the current position from the page's board object |
| Analysis | Stockfish as WebAssembly in a web worker; several engine models, search depths 12 to 20 |
| Display | Sidebar styled to match the site, evaluation bar, best-move arrows drawn with the site's native board markings |
| Move choice | Style presets such as Aggressive, King Safety, and Gambits change which moves are favored |
| Auto-play | Makes the suggested moves by itself |

(source: wiki/sources/descriptions/gyatstian__knightmare.md)

## Humanized auto-play

Auto-play has three features that imitate human play: humanized timing presets, variation between near-equal moves, and optional deliberate inaccuracies. (source: wiki/sources/descriptions/gyatstian__knightmare.md)

## Security relevance

The source presents Knightmare as relevant to research on browser-based engine assistance and on how automated play imitates people. The points below are wiki analysis, not claims from the source:

- Each humanizing feature targets a common fair-play signal: timing presets target move-pacing checks, near-equal variation targets top-move agreement, and deliberate inaccuracies target accuracy and centipawn-loss scores. Detectors such as [[chess-sentinel]] and [[chess-anti-cheat]] use signals of this kind.
- Style presets and varied move choice make a match against one engine's first choice weaker evidence. Comparing many games against a player's rating and history is a sturdier approach than judging one game.
- Because the engine runs locally, a detector should not expect traffic to a remote analysis service.
- Suggestion-only use leaves the human making the moves, so input automation checks do not cover it.

The source gives no detection or evasion results, and does not say how auto-play submits moves.

## Positioning

Closest to [[chess-hacks]], which also runs Stockfish inside chess.com pages. [[chess-cheater]] and [[autochess]] instead read the board from screen captures outside the browser.

## Links

- Repo: https://github.com/gyatstian/knightmare

## Related

[[chess-hacks]] · [[chess-cheater]] · [[autochess]] · [[stockfish]] · [[chess-sentinel]] · [[chess-anti-cheat]] · [[sentinel-anticheat-chess]] · [[ai-aimbot-detection]] · [[overviews/game-hacking]] · [[overviews/anti-cheat]]
