---
title: vmpeel
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/EGKrb__vmpeel.md
updated: 2026-12-04
confidence: medium
---

# vmpeel

[EGKrb/vmpeel](https://github.com/EGKrb/vmpeel) — unified toolchain for **devirtualizing VMProtect 3.x** and peeling layered packers/obfuscators so analysts can reach protected logic. Combines native **C++ VTIL** backends (NoVmp, thresh reduction, MogVMP via Remill/LLVM) with a **Python** front end that drives automatic devirtualization, emulated unpacking, and multi-layer identification for native PE, .NET, Java, Python, and script targets. A dynamic engine on **Unicorn** and **Triton** extends coverage to newer VMProtect families (roughly 3.0 through 3.11); a **VMENTER** parser classifies VM entry layouts on x86 and x64. Supporting workflows include PE snapshotting, import reconstruction, symbolic replay of traces, and optional integration with the **Fathom** x64dbg-based debugger for in-memory analysis. Aimed at reverse engineers, malware analysts, and game-security researchers recovering logic from VMProtect-protected binaries and similar defenses. (source: wiki/sources/descriptions/EGKrb__vmpeel.md)

Listed under Cheat **Fix VMP** beside static VTIL lifts ([[novmp]]), emulation-first lifters ([[vmplift]]), and integrated research suites ([[vmp-devirt]]).

## Stack

| Layer | Role |
|-------|------|
| C++ VTIL backends | NoVmp, thresh reduction, MogVMP (Remill/LLVM) static lift |
| Python front end | Auto-devirt, emulated unpack, multi-layer packer ID |
| Unicorn + Triton | Dynamic devirt for VMProtect ~3.0–3.11 |
| VMENTER parser | VM entry layout classification (x86/x64) |
| Aux workflows | PE snapshots, IAT rebuild, symbolic trace replay, optional Fathom/x64dbg |

## Links

- Repo: https://github.com/EGKrb/vmpeel

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[vmprotect]] · [[novmp]] · [[novmpy]] · [[vmplift]] · [[vmp-devirt]] · [[triton]]