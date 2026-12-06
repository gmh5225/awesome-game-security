---
title: vast-ether-extensions
kind: entity
topics: [reverse-engineering]
sources:
  - wiki/sources/descriptions/dotbinKing__vast-ether-extensions.md
updated: 2026-12-06
confidence: medium
---

# vast-ether-extensions

Official extension catalog for the **VAST ETHER** binary-analysis platform: signed modules and plugins installable in one click from the app’s **Modules** and **Plugins** sources on Windows-hosted VAST ETHER builds. Format modules cover macOS **Mach-O** (x86-64 and arm64) and **raw shellcode** or firmware blobs. Analysis plugins add **IOC extraction** with CSV, JSON, and **STIX 2.1** export; **cross-tool disassembler export** to [[ghidra]], IDA Pro, Binary Ninja, rizin, and [[x64dbg]]; and **CTF-oriented flag discovery** (encoding transforms and XOR brute force). Packages are listed in a SHA-256–verified `index.json` and signed with **Ed25519** for trusted installation. The collection targets reverse engineers, malware analysts, and CTF players who need static-analysis workflows, threat-intelligence handoff, and interoperability with common RE desktops—not game-specific anti-cheat logic. (source: wiki/sources/descriptions/dotbinKing__vast-ether-extensions.md)

Compared with all-in-one workbenches such as [[reverse-this]] or MCP bridges ([[ida-pro-mcp]], [[binary-ninja-mcp]], [[x64dbg-mcp]]), this repo is a **curated, signed plugin pack** for a single host analyzer rather than a standalone debugger or agent integration layer.

## Links

- Repo: https://github.com/dotbinKing/vast-ether-extensions

## Related

[[overviews/reverse-engineering]] · [[ghidra]] · [[x64dbg]] · [[ida-pro-mcp]] · [[binary-ninja-mcp]] · [[radare2-mcp]] · [[reverse-this]] · [[rev-tools-setup]]