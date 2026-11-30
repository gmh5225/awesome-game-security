---
title: indie-anticheat
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/timurariovic30-sudo__indie-anticheat.md
updated: 2026-11-29
confidence: medium
---

# indie-anticheat

**Claude Code plugin** that generates production-oriented **anti-cheat and client security code** inside the developer’s own **Unity 6** or **Godot 4.7+** project. Four skill-driven workflows cover memory tampering resistance (XOR-obscured values, honeypots, Cheat Engine detection), encrypted saves (AES-256-CBC with HMAC and device-bound keys), server-authoritative netcode validation (Netcode for GameObjects, Mirror, FishNet, Godot multiplayer), and secure time sync against clock manipulation. Templates ship as tested **C#** and **GDScript** modules with no paid assets or third-party DLLs—only standard engine cryptography APIs—and the repository includes a large automated test suite for both engines. Aimed at indie developers and small teams hardening single-player and multiplayer games without commercial AC vendor lock-in. (source: wiki/sources/descriptions/timurariovic30-sudo__indie-anticheat.md)

## Workflows

| Skill lane | Client hardening |
|------------|------------------|
| Memory | XOR-obscured fields, honeypots, Cheat Engine presence checks |
| Saves | AES-256-CBC + HMAC, device-bound keys |
| Netcode | Server-authoritative validation for Unity net stacks and Godot multiplayer |
| Time | Secure time sync mitigating clock manipulation |

## Links

- Repo: https://github.com/timurariovic30-sudo/indie-anticheat

## Related

[[overviews/anti-cheat]] · [[overviews/game-engine]] · [[struct-entropy]] · [[gamespice-anticheat]] · [[dot-server-security]] · [[guard-game]] · [[void-engine]] · [[anticheat-lab-senolbasyigit]] · [[game-release-guard]]