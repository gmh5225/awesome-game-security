---
title: Steam Ban Checker
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/neomorrison__Steam-Ban-Checker.md
updated: 2026-11-29
confidence: medium
---

# Steam Ban Checker

**Windows** desktop tool (**C#** / **.NET Framework 4.8**, **WinForms**) that watches a list of **SteamID64** values and reports whether each account has **VAC** or **game** bans on the public record. (source: wiki/sources/descriptions/neomorrison__Steam-Ban-Checker.md)

## API workflow

Calls the **Steam Web API** **`GetPlayerSummaries`** and **`GetPlayerBans`** endpoints (via **Newtonsoft.Json**) for profile names, avatars, and ban counts. Users supply comma-separated SteamIDs, persist the watch list in **local JSON**, and can store a personal API key so saved accounts are rechecked on each launch.

## Use cases

Players, community moderators, and security-minded reviewers who want to track suspected cheaters or validate ban status without manually refreshing Steam community profiles—complementary to VAC architecture notes such as [[como-funciona-vac]] and live forensic stacks, not an in-game AC.

## Links

- Repo: https://github.com/neomorrison/steam-ban-checker

## Related

[[como-funciona-vac]] · [[vac]] · [[steam-ai-reporter]] · [[overviews/anti-cheat]]