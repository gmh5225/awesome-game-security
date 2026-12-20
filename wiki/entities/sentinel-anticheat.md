---
title: Sentinel-Anticheat
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/xCh4rL0ttEx__Sentinel-Anticheat.md
updated: 2026-12-17
confidence: medium
---

# Sentinel-Anticheat

**Sentinel-Anticheat** (xCh4rL0ttEx) is an open-source anti-cheat system designed for **Minecraft Bedrock Edition** servers to detect hacked clients and cheating behavior in real-time. Built in JavaScript using the native Bedrock **Scripting API**, it implements a non-intrusive **strike-and-flag mechanism** to monitor player actions. It alerts staff about suspect players for manual review, deliberately avoiding aggressive auto-bans. (source: wiki/sources/descriptions/xCh4rL0ttEx__Sentinel-Anticheat.md)

Distinct from [[sentinel-anti-cheat]] (HEEAAP Windows usermode AC daemon), [[sentinel-anticheat-neoforge]] (NeoForge Minecraft mod), [[sentinel-anticheat-chess]] (chess integrity platform), and [[sentinel-anticheat-paper]] (Fokend lightweight Paper Minecraft plugin).

## Detection

- **Reach Checks**: Actively flags players reaching beyond normal hitting distance.
- **Fast Break Heuristics**: Monitors block-breaking speeds to flag rapid block destruction.
- **Chat Spam**: Mitigates malicious spam messages and chat floods.

## Architecture

- **Bedrock Scripting API**: Utilizes native Minecraft Bedrock JavaScript capabilities for client behavior and gameplay monitoring.
- **Sentinel-Database**: Designed with future integration plans to track repeat offenders across servers.

Sits in the native Bedrock server-operator lane beside behavior-pack addons such as [[paradox-anticheat]] and [[blarion-anticheat]] and MiTM proxies such as [[oomph]], opposite protocol-relay clients such as [[oxclient]], and distinct from Java-server plugins such as [[dakotaac]] and [[minecraft-anti-cheat]].

## Links

- Repo: https://github.com/xCh4rL0ttEx/Sentinel-Anticheat

## Related

[[overviews/anti-cheat]] · [[overviews/game-hacking]] · [[blarion-anticheat]] · [[scythe-anticheat]] · [[safeguard]] · [[paradox-anticheat]] · [[rubedo-revived]] · [[sentinel-anti-cheat]] · [[sentinel-anticheat-neoforge]] · [[sentinel-anticheat-chess]] · [[sentinel-anticheat-paper]]
