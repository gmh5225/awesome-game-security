---
title: vicerpf
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/0x000NULL__vicerpf.md
updated: 2026-12-18
confidence: high
---

# vicerpf

**vicerpf** is an OpenIV-style tool designed for extracting, searching, mounting, converting, and repacking GTA VI RPF9 archives. Written primarily in Rust, the project features a command-line interface, a desktop application, a core library, and Python bindings, as well as an MCP server. (source: wiki/sources/descriptions/0x000NULL__vicerpf.md)

## Key Features

- **RPF9 Archive Manipulation:** Allows users to list, search, extract, mount, convert, and repack archives.
- **Decryption and Decompression:** Decrypts and decompresses archive tables and file data.
- **Runtime Key Retrieval:** Retrieves cryptographic keys from the GTA VI game executable at runtime.
- **Format Conversion:** Supports converting various game asset types, including PSIN, text tables, textures, AWC (audio), and 3D models.
- **Xbox Compatibility Helper:** Includes a C++ helper to load modified archives under Xbox compatibility layers, enabling modding in console environment emulation contexts.
- **Multiple Interfaces:** Offers a Rust CLI, core crate, Python bindings/module, and an MCP server for integration with LLM-based agent tooling.

## Links

- Repo: https://github.com/0x000NULL/vicerpf

## Related

[[overviews/reverse-engineering]] · [[concepts/xbox]] · [[entities/vicecore]]
