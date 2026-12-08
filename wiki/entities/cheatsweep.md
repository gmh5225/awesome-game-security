---
title: CheatSweep
kind: entity
topics: [anti-cheat, game-hacking, windows-kernel]
sources:
  - wiki/sources/descriptions/GNAO20__scaner-cs-1.6-CheatSweep-0.0.1.1.md
updated: 2026-12-08
confidence: medium
---

# CheatSweep

**CheatSweep** (GNAO20) is a **read-only local Python security scanner** that fingerprints cheat tools, injectors, and unauthorized game modifications on a player or staff machine **without kernel drivers, host writes, or cloud telemetry**. (source: wiki/sources/descriptions/GNAO20__scaner-cs-1.6-CheatSweep-0.0.1.1.md)

It targets multiplayer titles including **Counter-Strike 1.6**, **CS:GO**, **CS2**, and **Minecraft**, matching running processes, loaded game DLLs, file names, **SHA-256 hashes**, and suspicious strings inside executables against a **JSON signature database**. CS 1.6 support is especially deep via **integrity baselines** that flag new or altered game binaries. On Windows it also inspects Prefetch and registry execution traces, window titles, and known **vulnerable drivers** used by cheat loaders; for Minecraft it analyzes mod JARs and client module names. GUI and CLI entry points produce **scored HTML or JSON reports** for players, community moderators, and server operators who need privacy-preserving cheat awareness rather than kernel anti-cheat enforcement.

## Detection surfaces

| Layer | Role |
|-------|------|
| **Live process / modules** | Processes, injected DLLs, loaded game modules |
| **Filesystem & content** | Names, hashes, in-executable string probes |
| **Game integrity** | CS 1.6 binary baselines (new/changed files) |
| **Windows forensics** | Prefetch, registry execution traces, window titles |
| **Loader infrastructure** | Known vulnerable-driver footprints |
| **Minecraft** | Mod JAR and client module name analysis |

## Trust model

Offline, read-only triage aligned with [[detector-operations]]—human reviewers interpret scored findings; the tool does not replace commercial AC or consent-gated remote screenshare workflows.

## Related tooling

Comparable local signature scanners include [[eagle-eye]], [[cheatguard]], [[anticheat-scanner]], [[gprzss]], and [[custos]]; CS 1.6 offensive samples such as [[zodiak]] and [[evelion]] illustrate artifacts this scanner class hunts on legacy Fastcup/community servers.

## Links

- Repo: https://github.com/GNAO20/scaner-cs-1.6-CheatSweep-0.0.1.1

## Related

[[overviews/anti-cheat]] · [[overviews/game-hacking]] · [[detector-operations]] · [[eagle-eye]] · [[cheatguard]] · [[cs2guard]] · [[zodiak]] · [[evelion]]