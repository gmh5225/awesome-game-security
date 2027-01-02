---
title: HRDevHelper
kind: entity
topics: [reverse-engineering]
sources:
  - wiki/sources/descriptions/patois__HRDevHelper.md
updated: 2027-01-02
confidence: medium
---

# HRDevHelper

**HRDevHelper** (patois/HRDevHelper) is an IDAPython plugin for IDA Pro that provides an interactive workbench for exploring the internals of the Hex-Rays decompiler. It is written in Python and built on IDA's Qt binding. (source: wiki/sources/descriptions/patois__HRDevHelper.md)

## Capabilities

| Area | Features |
|------|----------|
| Decompiler inspection | Searchable graph of the ctree behind decompiled pseudocode; inspection of node fields, types, and microcode at different maturity stages |
| Data flow | Tracing of definitions, uses, and propagation paths; dominance trees |
| Comparison | Diffing ctree snapshots or microcode stages |
| Search | Structural pattern search across functions |
| Plugin development | Capture of decompiler notifications, an IDAPython snippet runner, and generation of reusable Python or C++ visitors |

(source: wiki/sources/descriptions/patois__HRDevHelper.md)

## Scope and audience

HRDevHelper is aimed at reverse engineers and developers who build Hex-Rays plugins and analysis scripts. (source: wiki/sources/descriptions/patois__HRDevHelper.md)

## Positioning

Listed under **Cheat → IDA Plugins**. It exposes decompiler internals for [[static-analysis]] inside IDA. [[genmc]], from the same author, and [[idapcode]] focus on displaying Hex-Rays microcode, while HRDevHelper adds ctree exploration, data-flow tracing, and visitor generation. [[d810]] and [[hrtng]] are examples of plugins that work on Hex-Rays microcode to transform decompiler output. [[idacyber]] is another IDA visualization plugin by the same author, focused on raw bytes.

## Links

- Repo: https://github.com/patois/HRDevHelper

## Related

[[concepts/static-analysis]] · [[genmc]] · [[idapcode]] · [[d810]] · [[hrtng]] · [[idacyber]] · [[overviews/reverse-engineering]]
