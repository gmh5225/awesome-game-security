---
title: Tencent ACE Anogs Notes
kind: entity
topics: [anti-cheat, mobile-security, reverse-engineering]
sources:
  - wiki/sources/descriptions/shiedless__tencent-ace-anogs-notes.md
  - wiki/sources/README-categories.md
updated: 2027-01-01
confidence: low
---

# Tencent ACE Anogs Notes

**Tencent ACE Anogs Notes** ([shiedless/tencent-ace-anogs-notes](https://github.com/shiedless/tencent-ace-anogs-notes)) is a set of reverse-engineering notes on the **anogs (AnoSDK)** component of Tencent's **ACE** anti-cheat, as shipped in **PUBG Mobile on iOS**. The Markdown writeup uses C-like pseudocode, ARM64 assembly, and architecture diagrams. (source: wiki/sources/descriptions/shiedless__tencent-ace-anogs-notes.md)

The notes are presented as analysis only. Their stated audience is mobile anti-cheat researchers and developers debugging false positives or launch crashes in games that use ACE. (source: wiki/sources/descriptions/shiedless__tencent-ace-anogs-notes.md)

## Coverage

- **Interfaces and obfuscation:** the exported C API, the Objective-C lifecycle layer, encrypted strings, hidden function resolution, and [[control-flow-flattening]].
- **Detection VM:** a custom bytecode virtual machine that runs server-delivered detection scripts over native primitives for memory scanning, module enumeration, and jailbreak and debugger detection.
- **Reporting and self-protection:** the reporting pipeline, plus self-integrity checks, a watchdog that terminates the process, and cross-checked module data. The notes explain how these mechanisms cause common tampering attempts to end in bans or crashes.

(source: wiki/sources/descriptions/shiedless__tencent-ace-anogs-notes.md)

## Provenance

The repository is listed in the README under Cheat / Explore AntiCheat System:ACE. It was briefly listed, removed, and restored on 2027-01-01 (see [[overviews/README-categories]]). (source: wiki/sources/README-categories.md) This page is based only on the description summary, so treat its claims as unverified and specific to the iOS build the notes examine.

## Positioning

It adds an iOS perspective to the mostly Android-focused ACE and anogs material on [[mobile-anti-cheat]], such as [[anticheat-anogs-tencent]], [[ff-ace-anticheat-analysis]], [[sgame-ace-analysis]], and [[ida-plugin-strings-decryptor-anogs]].

## Links

- Repo: https://github.com/shiedless/tencent-ace-anogs-notes

## Related

[[overviews/anti-cheat]] · [[overviews/mobile-security]] · [[overviews/reverse-engineering]] · [[mobile-anti-cheat]] · [[control-flow-flattening]] · [[string-obfuscation]] · [[anticheat-anogs-tencent]] · [[ff-ace-anticheat-analysis]] · [[sgame-ace-analysis]] · [[ida-plugin-strings-decryptor-anogs]] · [[research-rigor]]
