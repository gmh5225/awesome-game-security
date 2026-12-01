---
title: Verdict
kind: entity
topics: [anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/sayborok__verdict.md
  - wiki/sources/README-categories.md
updated: 2026-12-01
confidence: medium
---

# Verdict

**Verdict** (sayborok/verdict) is a hybrid **open-source Windows x64 anti-cheat** stack that pairs a minimal **WDK kernel driver** with a **.NET 10** user-mode agent, client SDK, and **ASP.NET Core** server backend. The driver registers **object callbacks** plus process, thread, and image-load notifications to strip dangerous handle rights on protected game processes and to collect hardware identifiers; the agent runs memory and module integrity checks, **Authenticode** verification, **BYOVD** blacklist scans, and transparent-overlay detection, with an automatic user-mode fallback when the driver is not loaded. Games integrate through a client library (optional **NativeAOT** exports for native engines) that talks to the agent over **signed named pipes**; the server issues challenge-response heartbeats, maintains **HMAC-based HWID profiles** with fuzzy matching, and can apply instant or wave bans. Bundled demo game and red-team self-test projects exercise handle stripping and blocking of external memory access. Targets game developers, anti-cheat engineers, and authorized Windows desktop security research. (source: wiki/sources/descriptions/sayborok__verdict.md)

## Architecture

| Layer | Mechanism |
|-------|-----------|
| **Kernel driver** | ObCallbacks + process/thread/image notify; handle-right stripping; HWID collection |
| **User-mode agent** | Module/memory integrity, Authenticode, BYOVD denylist, overlay window detection; degrades gracefully without the driver |
| **Client SDK** | Signed named pipes to agent; NativeAOT path for native engines |
| **Server** | ASP.NET Core challenge-response heartbeats; fuzzy HWID ban waves |

## Positioning

End-to-end open **hybrid** reference closer to deployable indie/title-owned AC than ring-3-only teaching repos—more agent/server integration than [[kernel-ac]] or [[mini-anti-cheat-v2]], and less injection-centric than [[peregrine-anticheat]]. Red-team lab artifacts complement [[win-kernel-telemetry]]-style callback teaching.

## Links

- Repo: https://github.com/sayborok/verdict

## Related

[[overviews/anti-cheat]] · [[overviews/windows-kernel]] · [[concepts/kernel-callbacks]] · [[concepts/byovd]] · [[concepts/hwid-spoofing]] · [[peregrine-anticheat]] · [[core-ac]] · [[ringo-ac]] · [[kernel-ac]]