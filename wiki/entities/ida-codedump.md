---
title: ida-codedump
kind: entity
topics: [reverse-engineering, static-analysis]
sources:
  - wiki/sources/descriptions/19h__ida-codedump.md
updated: 2026-12-17
confidence: medium
---

# ida-codedump

`ida-codedump` (Codedump) is an IDA Pro and Hex-Rays decompiler plugin and headless CLI tool designed to export decompiled subroutines, types, call graphs, and cross-references into standalone, self-contained code artifacts. (source: wiki/sources/descriptions/19h__ida-codedump.md)

Written in C++, the tool features:
- **Provenance Tracking Notation (PTN):** A custom notation to trace data and argument origins across decompiled code.
- **Graphviz Compatibility:** Generates call and type graphs for structural visualization.
- **Local Types Export:** Allows exporting Local Types to standalone code artifacts.
- **Structural Fingerprinting:** Enables transferring saved analysis metadata between different database builds without relying on direct address matches.

This makes the tool highly effective for binary analysis, reverse engineering, and tracking security updates across multiple versions of target applications. (source: wiki/sources/descriptions/19h__ida-codedump.md)

It complements annotation porting and binary comparison workflows. Pair with [[concepts/binary-diffing]], [[concepts/static-analysis]], and [[concepts/static-runtime-evidence]] on [[overviews/reverse-engineering]].

## Links

- Repo: https://github.com/19h/ida-codedump

## Related

[[overviews/reverse-engineering]] · [[concepts/static-analysis]] · [[concepts/binary-diffing]] · [[ida-leftovers]] · [[ida-proofmark]] · [[oh-my-dump]]
