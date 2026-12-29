---
title: devmp
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/w1lliam1338__devmp.md
updated: 2026-12-29
confidence: medium
---

# devmp

Windows x64 reverse-engineering tool (w1lliam1338/devmp, C++23) that converts **VMProtect 3.8.1**-virtualized functions back into native x64 code and writes a new PE with the same observable behavior. It traces and emulates protected functions, recovers control flow, loops, calls, and memory accesses without matching a catalog of VM handlers, then recompiles the recovered logic with LLVM. Rebuilt functions are checked against the virtualized originals on hundreds of calls; leftover VM sections can be removed once no remaining code needs them. Built on Unicorn, Zydis, and LLVM, and aimed at reverse engineers and software-protection researchers analyzing unpacked VMProtect-protected binaries, including game clients. (source: wiki/sources/descriptions/w1lliam1338__devmp.md)

Listed under Cheat **Fix VMP** beside emulation-first handler walkers such as [[vmplift]], static VTIL lifts such as [[novmp]], and trace/symbolic LLVM paths such as [[titan]] and [[vmp-devirt]]. Distinctive here is handler-catalog-free recovery plus a rewritten executable whose rebuilt functions are compared with the virtualized originals.

## Pipeline

1. Trace and emulate VMProtect-virtualized functions on Unicorn/Zydis.
2. Recover control flow, loops, calls, and memory accesses without handler-catalog matching.
3. Recompile recovered logic with LLVM into native x64.
4. Check rebuilt functions against virtualized originals on hundreds of calls.
5. Write a rebuilt PE; remove leftover VM sections once no remaining code needs them.

## Links

- Repo: https://github.com/w1lliam1338/devmp

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[vmprotect]] · [[vmplift]] · [[novmp]] · [[titan]] · [[vmp-devirt]] · [[vmprotect-devirtualization]] · [[dragons-vs-vms]]
