---
title: PE Unpack Dumper
kind: entity
topics: [reverse-engineering]
sources:
  - wiki/sources/descriptions/nelj14__pe-unpack-dumper.md
updated: 2026-12-21
confidence: high
---

# PE Unpack Dumper

PE Unpack Dumper is a unified, modular runtime unpacking and offline PE rebuilding tool designed to extract and reconstruct executables and DLLs protected by packers like Themida, WinLicense, and VMProtect. Written in C and Python, it leverages a native C core to perform secure in-memory dumping, page accumulation, and process monitoring inside isolated virtual machines. (source: wiki/sources/descriptions/nelj14__pe-unpack-dumper.md)

The system features an offline post-processing suite powered by Unicorn Engine and Capstone to emulate import protection stubs, resolve stolen prologues, append a valid PE import section (IAT reconstruction), and generate IDA Pro annotations. It is primarily used by reverse engineers, malware analysts, and security researchers to analyze heavily obfuscated samples, dropper-spawned payloads, and runtime-injected implants. (source: wiki/sources/descriptions/nelj14__pe-unpack-dumper.md)

## Links

- Repo: https://github.com/nelj14/pe-unpack-dumper

## Related

[[overviews/reverse-engineering]] · [[concepts/vmprotect]] · [[unthemidator]] · [[unpackthemida]] · [[vmprotect-unpacker]] · [[vmprotect-dumper]] · [[vmp-lazy-unpack]] · [[mmallocateindependentpages__vmp-unpacker]]
