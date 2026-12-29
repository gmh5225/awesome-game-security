---
title: IDA ClassSurveyor
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/uzunn__IDA-ClassSurveyor.md
updated: 2026-12-29
confidence: medium
---

# IDA ClassSurveyor

IDA Pro plugin (uzunn/IDA-ClassSurveyor) for exploring C++ inheritance, virtual methods, and object layouts inside a loaded database. Written in Python with a Qt interface, it reconstructs hierarchies from MSVC RTTI in PE files, Itanium RTTI and DWARF in ELF and Mach-O images, and supporting metadata from Delphi, Qt, Rust, JVM, Android DEX, .NET, and WebAssembly inputs. Analysts can browse classes, virtual tables, constructors and destructors, member accesses, and recovered layouts; annotate verified tables; compare scans with IDA local types; and emit C++ header sketches for selected classes. Reverse engineers use it to recover object models from game binaries and other native applications. (source: wiki/sources/descriptions/uzunn__IDA-ClassSurveyor.md)

Scoped as interactive C++ class/vtable/layout survey in IDA—not a full SDK generator. Complements [[ida-rtti]] (MSVC/Itanium RTTI class recovery), [[pyclassinformer]] (MSVC RTTI classification and rename), [[ida-vtable-explorer]] / [[ida-vtable-tools]] (vtable analysis and skeleton export), and [[rtti-parser]] (script-style RTTI parse).

## Links

- Repo: https://github.com/uzunn/IDA-ClassSurveyor

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[concepts/static-analysis]] · [[ida-rtti]] · [[pyclassinformer]] · [[ida-vtable-explorer]] · [[ida-vtable-tools]] · [[rtti-parser]] · [[classy]] · [[ida-medigate]]
