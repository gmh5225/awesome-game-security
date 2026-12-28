---
title: Anarchy Checker
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/Verqs000__ANARCHY-CHECKER.md
updated: 2026-12-28
confidence: medium
---

# Anarchy Checker

Offline **Windows client-side anti-cheat and forensic checking tool** (Verqs000/ANARCHY-CHECKER) for **Gorilla Tag** on **SteamVR**. It is intended for competitive league play, where players need to show that their setup follows the rules. (source: wiki/sources/descriptions/Verqs000__ANARCHY-CHECKER.md)

## Components

| Component | Implementation | Role |
|-----------|----------------|------|
| Desktop checker | Native C++20 application with a [[imgui]] interface | Inspects the PC and the game before and during a match |
| In-game guard | C# [[bepinex]] plugin running inside the game | Restores altered game values, undoes play space abuse and pull mods, and rejects impossible tags |

## Checks

- **Game files:** compares installed files against Steam's signed file list (Steam manifest verification).
- **Process and code:** locks the process and verifies code in memory.
- **VR tracking:** monitors SteamVR settings and tracking for extra prediction.
- **Event log:** records events in a hash-chained log.
- **Forensics:** combines Windows artifacts into graded findings, and offers a clean-install option.

(source: wiki/sources/descriptions/Verqs000__ANARCHY-CHECKER.md)

## Reading the results

These points are wiki interpretation:

- **Everything runs on the player's PC.** Both components observe and correct state locally, so their output is client-side evidence. Server-side validation such as [[gtag-anti-enhancement]] covers a different trust boundary.
- **A hash chain shows consistency of the log.** It exposes edits within a recorded chain, while the trustworthiness of the machine that wrote the chain still has to be judged separately.
- **Tracking checks depend on the input path.** Record the SteamVR settings in effect alongside any tracking finding; see [[input-provenance]].
- **Graded forensic findings are review evidence.** Corroborate them before any sanction, as described in [[detector-operations]].

## Links

- Repo: https://github.com/Verqs000/ANARCHY-CHECKER

## Related

[[gtag-anti-enhancement]] · [[sonekk-anticheat]] · [[badscoutwatcher]] · [[elysiass]] · [[windows-forensic-artifacts]] · [[bepinex]] · [[input-provenance]] · [[overviews/anti-cheat]]
