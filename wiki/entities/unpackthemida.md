---
title: UnpackThemida
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/TopSoftdeveloper__UnpackThemida.md
updated: 2026-12-16
confidence: medium
---

# UnpackThemida

Python 3 **dynamic unpacker and import fixer** for Windows portable executables protected with **Themida** and **WinLicense** versions 2.x and 3.x. By executing the target binary in a controlled dynamic environment, the utility automatically recovers the original entry point (OEP) and reconstructs the obfuscated import address table (IAT). It supports 32-bit and 64-bit native executables, dynamic link libraries (DLLs), and .NET assemblies, leveraging instrumentation and binary analysis libraries such as **Frida** and **LIEF** to automate the reverse-engineering pipeline. Aimed at security analysts, malware researchers, and reverse engineers analyzing packed game or commercial binaries. (source: wiki/sources/descriptions/TopSoftdeveloper__UnpackThemida.md)

Complements dynamic and static Cheat → Fix Themida tooling ([[unlicense]] Frida dynamic unpacker, [[unmida]] Go-based debugger-driven unpacker, [[unthemidator]] C++20 static emulation unpacker): **Frida-driven dynamic instrumentation** to reconstruct the PE header and IAT, alongside post-unpack deobfuscation helpers ([[themida-unmutate]] static mutation recovery, [[ghidr-orean]] Ghidra Oreans unvirtualizer) and attach assists ([[themidie]] x64dbg plugin).

## Links

- Repo: https://github.com/TopSoftdeveloper/UnpackThemida

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[unlicense]] · [[unmida]] · [[unthemidator]] · [[magicmida-rs]] · [[themida-unmutate]] · [[themida-research]] · [[frida]] · [[dynamic-binary-instrumentation]]
