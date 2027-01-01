---
title: Lilac Panel
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/Ferks-FK__lilac-panel.md
updated: 2027-01-01
confidence: medium
---

# Lilac Panel

**Lilac Panel** ([Ferks-FK/lilac-panel](https://github.com/Ferks-FK/lilac-panel)) is a **web dashboard** that collects and reviews detections reported by game servers running the **Lilac** anti-cheat. It is built with **PHP 8.3** and **Laravel**, with an **Inertia**, **Vue**, and **TypeScript** frontend, and stores events in **SQLite**, **MySQL**, or **MariaDB**. (source: wiki/sources/descriptions/Ferks-FK__lilac-panel.md)

The README lists it as a web panel for collecting and reviewing detections from the Lilac Source-game anti-cheat. The panel is intended for **Source** game-server administrators who need a central place to inspect anti-cheat activity across multiple servers. (source: wiki/sources/descriptions/Ferks-FK__lilac-panel.md)

## Detection ingest

Each connected server authenticates with a **hashed bearer token** and posts cheat events that include player **Steam IDs**, maps, actions, and evidence. Treat a posted detection as review evidence, and keep token, panel, and collector health separate from player misconduct. Pair rollout with [[detector-operations]]. (source: wiki/sources/descriptions/Ferks-FK__lilac-panel.md)

## Operator review

Operators can **filter detections**, inspect dashboard summaries of recent detections and bans, and **flag players who still need review**. Access supports email and password or **Steam OpenID** login, first-account ownership, user administration, and per-server token issue, renewal, and revocation, with rate-limited logins and browser security headers. (source: wiki/sources/descriptions/Ferks-FK__lilac-panel.md)

## Positioning

Sits beside other Source community anti-cheat and review surfaces such as [[little-anti-cheat]], [[sm-plugin-antibhopcheat]], and [[csgo-kevac]], and beside staff review consoles such as [[bye-cheaters]] and [[anticheat-dashboard]].

## Links

- Repo: https://github.com/Ferks-FK/lilac-panel

## Related

[[overviews/anti-cheat]] · [[detector-operations]] · [[little-anti-cheat]] · [[sm-plugin-antibhopcheat]] · [[csgo-kevac]] · [[source-engine]] · [[bye-cheaters]] · [[anticheat-dashboard]]
