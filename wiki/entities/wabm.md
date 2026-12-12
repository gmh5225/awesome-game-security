---
title: WABM
kind: entity
topics: [reverse-engineering, static-analysis, malware-analysis]
sources:
  - wiki/sources/descriptions/Retro-is-here__WABM.md
updated: 2026-12-12
confidence: high
---

# WABM

WABM is an IDA Pro plugin and static analysis tool designed to automatically inspect and categorize Windows API (WinAPI) usage in loaded binaries based on behavioral traits. It analyzes imports and call sites to identify logical combinations of API calls representing known techniques such as process injection, hollowing, keylogging, and persistence. (source: wiki/sources/descriptions/Retro-is-here__WABM.md)

The tool computes a behavior-based risk score, maps relationship structures, and exports comprehensive reports in multiple formats like HTML, JSON, and CSV. Built as a high-performance native C++ plugin with an alternative portable Python script, it serves as an efficient triage solution for reverse engineers and malware analysts inspecting unknown samples. (source: wiki/sources/descriptions/Retro-is-here__WABM.md)

## Key Features

- **WinAPI Behavior Mapping:** Inspects Windows API usage and identifies suspicious logical call patterns.
- **Static Analysis Automation:** Analyzes imports and call sites without executing the binary.
- **Risk Assessment:** Calculates risk scores based on detected behavioral traits (such as process hollowing or persistence methods).
- **Report Generation:** Exports findings into clean HTML, JSON, or CSV formats.
- **Multi-Environment Support:** Available as a high-performance native C++ IDA Pro plugin or an alternative standalone Python script for offline triage.

## Links

- Repo: [Retro-is-here/WABM](https://github.com/Retro-is-here/WABM)

## Related

[[overviews/reverse-engineering]] · [[concepts/static-analysis]] · [[concepts/malware-analysis]] · [[ida-pro-agent]] · [[ida-proofmark]] · [[ida-pro-mcp]]
