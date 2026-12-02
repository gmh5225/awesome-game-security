---
title: reverse-tools
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/thanhprty234__reverse-tools.md
  - wiki/sources/README-categories.md
updated: 2026-12-02
confidence: medium
---

# reverse-tools

Windows x64 **reverse engineering toolkit** pairing **Python 3.12 automation** with an installable **AI agent skill** and an optional release archive of third-party binaries. Targets malware analysis, packer/protector research, and game-security workflows (packed clients, protocol RE, license audits). (source: wiki/sources/descriptions/thanhprty234__reverse-tools.md)

## Python core

- **Static triage** — one-shot PE and other formats via LIEF/Capstone.
- **Binary patching** — fail-closed patch workflows with verification and rollback.
- **Headless decompilation** — PyGhidra integration.
- **Trace comparison** — differential execution-trace analysis.
- **VM-oriented helpers** — lift protector-style traces with SLEIGH **pypcode** and check semantics with **Z3** (MBA-oriented proofs).

(source: wiki/sources/descriptions/thanhprty234__reverse-tools.md)

## Binary pack and agents

Optional binary pack bundles Ghidra, Rizin, x64dbg (anti-debug plugins), packer unpackers, JADX, de4dot, and related utilities behind PowerShell installers, WSL bridges for binwalk, and **MCP probes** for agent-driven RE. Documented playbooks and VMP-focused notes cover layered packed-PE flows, web-game protocol analysis, and differential tracing.

Peers [[reverse-this]] (one-click Windows RE workbench) and MCP orchestrators such as [[revenant]] / [[revelix]] in the agent-assisted RE lane on [[overviews/reverse-engineering]]. For Z3-backed MBA simplification context see [[mixed-boolean-arithmetic]] and [[vmp-devirt]].

## Role in the README map

Listed under **Cheat → RE Tools** as a Windows x64 RE toolkit and agent skill (LIEF/Capstone triage, fail-closed patch verify, PyGhidra, trace diffing, SLEIGH/Z3 MBA proofs, VMP/Themida unpack pipelines).

## Links

- Repo: https://github.com/thanhprty234/reverse-tools

## Related

[[research-rigor]] · [[static-runtime-evidence]] · [[binary-evidence]] · [[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[awesome-ai-reverse-engineering]] · [[reverse-this]] · [[revenant]] · [[vmp-devirt]] · [[mixed-boolean-arithmetic]]