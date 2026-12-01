---
title: Poke Alliance Rebuilt Binary
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/Trimethylcyclohexane__PokeAllianceRebuiltBinary.md
updated: 2026-12-01
confidence: medium
---

# Poke Alliance Rebuilt Binary

**Distribution and documentation** of a rebuilt in-memory image of the **Poke Alliance** OpenGL client (`PokeAlliance_gl.exe`) after **Themida** has finished unpacking at runtime. The capture was taken from the live process, then repaired with a **reconstructed PE header** so standard disassemblers and static RE tools can load and analyze the unpacked layout. The README documents verification metadata—size, hashes, image base, entry point, and compile timestamp—comparing the protected shipping build against the rebuilt dump so analysts can confirm they are studying the same code layout. (source: wiki/sources/descriptions/Trimethylcyclohexane__PokeAllianceRebuiltBinary.md)

This is a **pre-built research artifact** for reverse engineers and game-security researchers who need an analyzable view of a Themida-protected client without repeating manual dump-and-rebuild steps. It complements dynamic unpackers such as [[unmida]], [[unlicense]], and [[magicmida-rs]] by shipping a verified static image ready for IDA/Ghidra/Binary Ninja workflows.

## Links

- Repo: https://github.com/trimethylcyclohexane/pokealliancerebuiltbinary

## Related

[[overviews/reverse-engineering]] · [[pokealliance-anti-cheat-analysis]] · [[unmida]] · [[unlicense]] · [[unthemidator]] · [[themida-research]] · [[binary-evidence]]