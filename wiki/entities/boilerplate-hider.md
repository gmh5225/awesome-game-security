---
title: Boilerplate Hider
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/y637F9QQ2x__boilerplate-hider.md
updated: 2026-11-30
confidence: medium
---

# Boilerplate Hider

**Binary Ninja plugin** that filters **compiler-inserted security and runtime boilerplate** out of **High Level IL (HLIL)** and pseudo-C views so analysts see program logic more clearly. Implemented primarily in **Python**, with a **stdlib-only analysis core** and a Binary Ninja adapter that applies a **reversible render layer**—it does not alter the database or underlying analysis unless you explicitly run **prototype-fix** actions. Recognized pattern classes include **MSVC `/GS` stack cookies**, **GCC/Clang stack-protector canaries**, **Control Flow Guard (CFG) check calls**, and **stack-probe** routines, plus heuristics for folded canary checks and unnamed failure stubs in stripped binaries. Users can tune which classes are hidden, **export scan results as JSON**, preview cleaned HLIL as text, and optionally correct misleading runtime prototypes so decompilation aligns with hidden boilerplate. Targets reverse engineers and security researchers working through **native game or anti-cheat binaries** who want less clutter while retaining the ability to disable the layer and recover the full listing. (source: wiki/sources/descriptions/y637F9QQ2x__boilerplate-hider.md)

## Links

- Repo: https://github.com/y637f9qq2x/boilerplate-hider

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[binja-d810]] · [[tanto]] · [[seh-helper]] · [[binary-ninja-mcp]] · [[bn]] · [[community-plugins]]