---
title: pabeda1337/vmp-unpacker
kind: entity
topics: [reverse-engineering, malware-analysis, vmprotect]
sources:
  - wiki/sources/descriptions/pabeda1337__vmp-unpacker.md
updated: 2026-12-10
confidence: medium
---

# pabeda1337/vmp-unpacker

This project is a **static unpacker** designed for executables protected with VMProtect, supporting versions 2.0.x through 3.x.x. Developed in C++, it utilizes advanced static analysis to identify VMProtect sections, analyze section characteristics, and match entry-point signatures. The tool performs deep scans and employs LZMA decompression to reconstruct the original executable. It can detect various VMProtect versions and packer layouts, including legacy, v3.9+, and v3.12+ content-matched formats, making it valuable for reverse engineering and security analysis. (source: wiki/sources/descriptions/pabeda1337__vmp-unpacker.md)

This static unpacker complements dynamic unpackers like [[vmp-unpacker]] (by Lucyferek-nunu) by providing a method to analyze VMProtect-protected binaries without execution.

## Links

- Repo: https://github.com/pabeda1337/vmp-unpacker

## Related

[[vmprotect]] · [[reverse-engineering]] · [[malware-analysis]] · [[unpacker]] · [[vmp-unpacker]]
