---
title: IDACyber
kind: entity
topics: [reverse-engineering]
sources:
  - wiki/sources/descriptions/patois__IDACyber.md
updated: 2027-01-02
confidence: medium
---

# IDACyber

**IDACyber** (patois/IDACyber) is an IDA Pro plugin that turns the bytes in a disassembly database into interactive maps and charts. It is written in Python for IDA Pro 9.5 on Windows, Linux, and macOS, using IDAPython 3 and the PySide6 bindings bundled with IDA, with optional OpenGL rendering. (source: wiki/sources/descriptions/patois__IDACyber.md)

## Capabilities

The plugin ships 44 built-in filters, and users can add custom filters in Python. (source: wiki/sources/descriptions/patois__IDACyber.md)

| Area | Filters |
|------|---------|
| Byte statistics | Histograms, entropy, and Hilbert curve layouts |
| Structure and code layout | Structure detection, function maps, and cross-reference maps |
| Data exploration | String, pointer, and XOR exploration |
| Media | Graphics and audio previews |
| Comparison and runtime | Binary diffing and debugging views |

(source: wiki/sources/descriptions/patois__IDACyber.md)

Users can select byte ranges, inspect their statistics, compare views side by side, and synchronize navigation with IDA. (source: wiki/sources/descriptions/patois__IDACyber.md)

## Scope and audience

IDACyber is aimed at reverse engineers who want to spot patterns, hidden data, and changes in binaries visually. (source: wiki/sources/descriptions/patois__IDACyber.md)

## Positioning

Listed under **Cheat → IDA Plugins**. It brings visual triage to [[static-analysis]] inside IDA. [[hexwalk]] offers entropy analysis and file diffing in a standalone hex editor, [[ida-cyberchef]] is a separate Hex-Rays plugin for in-IDA data transformations, and [[diaphora]] and [[turbodiff]] are dedicated IDA tools for [[binary-diffing]]. [[genmc]] is another IDAPython visualization plugin from the same author.

## Links

- Repo: https://github.com/patois/IDACyber

## Related

[[concepts/static-analysis]] · [[concepts/binary-diffing]] · [[hexwalk]] · [[ida-cyberchef]] · [[ida-leftovers]] · [[diaphora]] · [[turbodiff]] · [[genmc]] · [[overviews/reverse-engineering]]
