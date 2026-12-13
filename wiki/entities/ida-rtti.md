---
title: ida-rtti
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/RenderPipelineExt__ida-rtti.md
updated: 2026-12-13
confidence: high
---

# ida-rtti

IDA Pro plugin designed to reconstruct C++ classes from run-time type information (RTTI) for both MSVC and Itanium ABIs. Written in C++23, it automatically parses RTTI structures, names classes and virtual tables using their mangled symbols, and identifies class and subobject hierarchies. (source: wiki/sources/descriptions/RenderPipelineExt__ida-rtti.md)

Scoped as RTTI-driven class recovery for IDA Pro 9.5, supporting both MSVC and Itanium ABIs. Complements [[pyclassinformer]] (MSVC-only RTTI classification), [[rtti-parser]] (script-style RTTI parser), and [[ida-vtable-tools]] (vtable annotation).

## Links

- Repo: https://github.com/RenderPipelineExt/ida-rtti

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[pyclassinformer]] · [[rtti-parser]] · [[ida-vtable-tools]] · [[ida-vtable-explorer]] · [[ida-medigate]] · [[classy]]
