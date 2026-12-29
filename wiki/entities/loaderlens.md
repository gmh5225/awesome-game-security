---
title: LoaderLens
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/avsr-dev__loaderlens.md
updated: 2026-12-29
confidence: medium
---

# LoaderLens

Python **IDA Pro 8/9** plugin (avsr-dev) that resolves **hashed Windows API imports** offline. It matches constants in a function against precomputed hashes of known export names and writes the API name next to each match as a comment. It is aimed at reverse engineers and malware analysts examining loaders, shellcode, and other binaries that hide their imports through API hashing. (source: wiki/sources/descriptions/avsr-dev__loaderlens.md)

Listed under Cheat **IDA Plugins**. [[hashdb-ida]] covers the same problem through the HashDB lookup service, with bulk module imports and XOR-aware matching; LoaderLens works from a local wordlist instead. [[cryptolens]] also resolves API-name hashes, as one part of a broader crypto and hash scanner.

## How it works

- **In IDA** — Shift+L checks the immediate operands of the function under the cursor and comments the matches.
- **From the command line** — the core is independent of IDA; its CLI looks up hash values or prints every hash of a given name.
- **Wordlist** — 249 built-in exports from 13 DLLs, extendable with a custom wordlist.

| Hash family | Variants |
|-------------|----------|
| ROR13 | ROR13-add |
| FNV-1a | 32-bit and 64-bit |
| CRC32 | CRC32 |
| DJB2 | Two variants |

Names can be hashed either as written or in lowercase. (source: wiki/sources/descriptions/avsr-dev__loaderlens.md)

## Limits

- Hashes read from memory or registers are not resolved; only immediate operands are checked.
- Salted or modified hash algorithms are not supported.
- An export missing from the wordlist cannot match, so an uncommented constant does not show that the function has no hashed imports.

## Links

- Repo: https://github.com/avsr-dev/loaderlens

## Related

[[overviews/reverse-engineering]] · [[concepts/malware-analysis]] · [[hashdb-ida]] · [[cryptolens]] · [[hrtng]] · [[wabm]] · [[rs-ldr]]
