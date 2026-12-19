---
title: GTA VI Save Editor
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/0x000NULL__gta6-save-editor.md
updated: 2026-12-19
confidence: high
---

# GTA VI Save Editor

**0x000NULL/gta6-save-editor** is a browser-based, offline-capable save game editor for **Grand Theft Auto VI** (build 1.0.2.1) story mode saves. Written in a combination of **Python** and **JavaScript**, the tool allows users to decrypt, edit, and resign save files directly in their browser without relying on external web APIs or cloud services. (source: wiki/sources/descriptions/0x000NULL__gta6-save-editor.md)

## Technical Architecture

The utility features advanced reverse engineering techniques for handling game save cryptography and structural serialization:

1. **White-box Cryptography:** Decrypts and encrypts saves using a custom white-box AES-256-CTR implementation.
2. **LZ4 Decompression:** Decodes and recompresses game structures packed with LZ4.
3. **Save Serialization:** Decodes custom JSAV save formats.
4. **Game Checksums & Signing:** Rebuilds custom game-specific checksums and cryptographic signing tags using a compiled x86-64 interpreter.
5. **Schema-Driven Modification:** Automatically types and maps editable save fields (such as money, inventory items, player statistics, unlocks, and story skips) using save schema structures extracted directly from the game's memory reflection tables.

This tool serves as an educational and utility resource for game modders, security researchers, and reverse engineers interested in modern console/PC save cryptography.

## Features

- **Inventory and Character Stats:** Modify currency (money), skills, items, and attributes.
- **Collectibles & Unlocks:** Easily unlock map progress, custom outfits, weapons, and collectibles.
- **Story Progress Control:** Directly skip or rewind story missions through state modification.

## Links

- Repo: https://github.com/0x000NULL/gta6-save-editor

## Related

[[entities/starocean101-grand-theft-auto-6-game-save-editor-]] · [[entities/gta-vi-ps5-patches]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]]
