---
title: masterthesis-sast
kind: entity
topics: [reverse-engineering, anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/SerbianCharm__masterthesis_sast.md
updated: 2026-12-07
confidence: medium
---

# masterthesis-sast

**Reproducible master-thesis research artifact** (SerbianCharm) for measuring how well **static application security testing (SAST)** tools keep finding **memory-safety bugs** after **semantics-preserving** source transforms. A Docker-based pipeline and Python orchestration build a curated **C** corpus from the **NIST Juliet** suite (**CWE-121** stack buffer overflow, **CWE-415** double free, **CWE-416** use after free), apply four controlled transforms—**identifier renaming**, **opaque predicates**, **local pointer aliasing**, and **neutral sink wrapping**—and validate each variant with **AddressSanitizer** and **UBSan**. The evaluation compares **Joern** code-property-graph queries (frozen **Scala** rules), **Cppcheck**, and **Clang Static Analyzer** (stable and alpha) across hundreds of scans, with bundled analysis tables, figures, and case studies for replication. Primary languages are C for vulnerable samples, Python for orchestration, and Scala for Joern rules. It targets security researchers, SAST authors, and practitioners who need rigorous benchmarks of detector robustness—relevant when hardening native code in game clients, engines, and anti-cheat or kernel components. (source: wiki/sources/descriptions/SerbianCharm__masterthesis_sast.md)

Complements JavaScript-oriented SAST such as [[omega-sast]], IDA pseudocode scanning via [[ida-security-scanner]], LLVM IR analysis via [[static-analyzer-factory]], and Python Unicode-obfuscation detector benchmarking via [[unicode-based-source-code-obsfucation-study-2026]].

## Links

- Repo: https://github.com/SerbianCharm/masterthesis_sast

## Related

[[overviews/reverse-engineering]] · [[overviews/anti-cheat]] · [[research-rigor]] · [[omega-sast]] · [[ida-security-scanner]] · [[static-analyzer-factory]] · [[unicode-based-source-code-obsfucation-study-2026]] · [[drveye]]