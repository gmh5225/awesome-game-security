---
title: Argus Minecraft Anti-Cheat
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/RTSBlood__argus-minecraft-anticheat.md
updated: 2026-12-13
confidence: high
---

# Argus Minecraft Anti-Cheat

**Argus** (RTSBlood/argus-minecraft-anticheat) is a robust **Minecraft Java Edition** server plugin designed for **anti-cheat and chat moderation** on **Folia** servers. Primarily written in Java, it integrates core gameplay validation with local AI technologies and helper tools for server administrators. (source: wiki/sources/descriptions/RTSBlood__argus-minecraft-anticheat.md)

README category: Anti Cheat / Open Source Anti Cheat System / game:minecraft.

## Core Features

- **Gameplay Checks:** Detects common gameplay hacks such as flying, speeding, killaura, and reach checks. (source: wiki/sources/descriptions/RTSBlood__argus-minecraft-anticheat.md)
- **Ollama AI Chat Moderation:** Offers a local AI-powered chat filter utilizing Ollama to flag harassment, threats, and toxic language in real-time. (source: wiki/sources/descriptions/RTSBlood__argus-minecraft-anticheat.md)
- **Model Context Protocol (MCP):** Features an MCP server interface to enable seamless integration with AI assistants, facilitating remote monitoring or configuration. (source: wiki/sources/descriptions/RTSBlood__argus-minecraft-anticheat.md)
- **Event Journaling:** Tracks server events and game infractions chronologically via an event journaling system. (source: wiki/sources/descriptions/RTSBlood__argus-minecraft-anticheat.md)
- **CheatTest companion Fabric Mod:** Includes a companion Fabric client mod named `CheatTest` to safely simulate hacks on localhost for anti-cheat tuning and verification. (source: wiki/sources/descriptions/RTSBlood__argus-minecraft-anticheat.md)

## Positioning

It provides a specialized multi-threaded **Folia-compatible** server-side anti-cheat with locally hosted LLM capabilities. It stands alongside other Paper/Folia plugins like [[powerac]] (embedded CNN rotation ML), [[chaos-anti-cheat]] (raycast FreeCam and invisible bots), and [[bedrockguard]] (GeyserMC Bedrock-specific checks) in the server-side MC security ecosystem.

## Peers

[[powerac]] · [[chaos-anti-cheat]] · [[bedrockguard]] · [[bastion]] · [[argus-ac]] · [[overviews/anti-cheat]]
