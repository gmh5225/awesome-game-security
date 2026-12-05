---
title: PSI
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/cookisx682-dotcom__psi.md
updated: 2026-12-05
confidence: medium
---

# PSI

**PSI** (cookisx682-dotcom/psi) is a **Linux-focused Steam client enhancement** that injects UI and compatibility data into the **live Steam interface** without modifying Steam’s installed files. A **Python** service built on the **standard library** connects to Steam through the **CEF remote-debugging** port and loads companion **JavaScript** on library, store, and community pages. It surfaces **ProtonDB** ratings, **Linux anti-cheat** and **Steam Deck** compatibility panels, hardware-based performance estimates, **price history** with buy-or-wait hints, and automatic **collection** maintenance for titles blocked by anti-cheat on Linux. Additional features include theme editing, Millennium CSS themes, download scheduling, MPRIS-driven visual effects, dock icons for running games, and an optional PIN-protected read-only companion **web app** for playtime and wishlists on the local network. It targets Linux gamers and researchers who want **purchase-time visibility** into Proton fit and anti-cheat behavior alongside a cleaner Steam experience—not multiplayer bypass tooling. (source: wiki/sources/descriptions/cookisx682-dotcom__psi.md)

## Research framing

The CEF debug-port + injected JS pattern is **client-side UI enrichment** over Valve’s Chromium shell: public compatibility corpora ([[are-we-anti-cheat-yet]], ProtonDB, Deck verification) are surfaced in-context beside CLIs such as [[game-compat]] and desktops such as [[rigcheck]], and launch heuristics such as [[steam-auto-profiler]]—none of which replace server-side anti-cheat enforcement on Windows builds.

## Links

- Repo: https://github.com/cookisx682-dotcom/psi [Python Steam client enhancer for Linux: in-library ProtonDB ratings, anti-cheat Linux compatibility panels, collections, and store warnings without patching Steam]

## Related

[[are-we-anti-cheat-yet]] · [[proton]] · [[game-compat]] · [[rigcheck]] · [[steam-auto-profiler]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]