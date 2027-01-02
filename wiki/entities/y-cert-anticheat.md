---
title: Y-CERT AntiCheat
kind: entity
topics: [anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/izumi-hyun__Y-CERT_AntiCheat.md
updated: 2027-01-02
confidence: medium
---

# Y-CERT AntiCheat

**Y-CERT AntiCheat** (izumi-hyun/Y-CERT_AntiCheat) is a game security toolkit for verifying the integrity of distributed game files and validating gameplay events on the server. Its main components are written in JavaScript for Node.js. (source: wiki/sources/descriptions/izumi-hyun__Y-CERT_AntiCheat.md)

## Components

| Component | Role |
|-----------|------|
| **Server-side validation** | Checks movement speed, ammunition, firing rate, reloads, hits, and ability cooldowns against configurable rules |
| **Match-log replay** | Command-line tool that replays match logs and flags suspicious players for review |
| **File integrity** | Detects modified, added, or missing game files using SHA-256 hashes in an Ed25519-signed manifest |
| **Session gating** | Blocks gameplay until a session is verified |
| **Signature check** | PowerShell script that checks Authenticode signatures on Windows executables |

(source: wiki/sources/descriptions/izumi-hyun__Y-CERT_AntiCheat.md)

## Earlier Windows prototype

The repository preserves C and C++ code from an earlier Windows anti-cheat prototype. That code demonstrates kernel driver process protection and an injected DLL that detects debuggers, cheat tools, and memory tampering. (source: wiki/sources/descriptions/izumi-hyun__Y-CERT_AntiCheat.md)

## Scope and limits

Interactive labs, examples, and integration guidance target developers who are learning or prototyping anti-cheat protections for their own games. (source: wiki/sources/descriptions/izumi-hyun__Y-CERT_AntiCheat.md)

## Positioning

Listed under **Anti Cheat / Anti-Cheat Programming**, the toolkit sits near other server-side validation projects such as the Node.js service [[guard-game]] and the C99 library [[movecheck]]. Its log replay is comparable to the offline review workflow in [[detect-fps-hackers]], and [[mcace]] is another example of Ed25519-signed anti-cheat data. The preserved Windows prototype overlaps with client-side references such as [[ultimate-anti-cheat]] and [[anti-cheat-integrity-prototype]]. For broader self-study material, see [[anticheat-lab]].

## Links

- Repo: https://github.com/izumi-hyun/Y-CERT_AntiCheat

## Related

[[overviews/anti-cheat]] · [[overviews/windows-kernel]] · [[concepts/cheat-attack-surface]] · [[concepts/detector-operations]] · [[guard-game]] · [[movecheck]] · [[detect-fps-hackers]] · [[mcace]] · [[ultimate-anti-cheat]] · [[anti-cheat-integrity-prototype]] · [[anticheat-lab]]
