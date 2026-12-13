---
title: FLIRT Loader
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/y637F9QQ2x__flirt-loader.md
updated: 2026-12-13
confidence: high
---

# FLIRT Loader

**FLIRT Loader** is a Binary Ninja plugin written in Python that allows users to match and apply IDA FLIRT signature files (.sig and .pat) directly to binary function views. It parses and matches signatures from both binary `.sig` formats (versions 5 to 10) and text `.pat` formats to automatically identify and name library functions. Key features include:

- **Signatures support:** Parses and matches both binary `.sig` (versions 5 to 10) and text `.pat` formats.
- **C++ Name Demangling:** Fully supports MSVC (`?name@@...`) and Itanium (`_Z...`) mangled names.
- **Reference Verification:** Rejects a module when referenced names differ from the actual symbol the code refers to, helping disambiguate colliding modules.
- **Tagging and Comments:** Generates tags (`FLIRT` and `FLIRT collision`) and function comments to assist during manual review.
- **Scripting & Headless API:** Provides a Python scripting API for automated or headless analysis workflows.
- **Undo capability:** Offers complete integration with Binary Ninja's undo stack to safely revert changes.

This plugin bridges IDA Pro FLIRT technology with Binary Ninja's HLIL/MLIL analysis suite, greatly assisting in reverse engineering stripped game binaries, anti-cheat analysis, and malware triage. (source: wiki/sources/descriptions/y637F9QQ2x__flirt-loader.md)

Unlike [[bndb2pat]], which is designed to *export* `.pat` patterns from Binary Ninja for use in IDA, **flirt-loader** allows Binary Ninja to directly *import* and apply existing IDA FLIRT signatures.

## Workflow

1. Open a stripped or statically linked binary in Binary Ninja.
2. Select an existing `.sig` or `.pat` signature folder or file.
3. Apply signatures via flirt-loader, which will automatically identify, rename, demangle, comment, and tag library functions.
4. Review matches via tags (`FLIRT` / `FLIRT collision`) and comments.

## Links

- Repo: https://github.com/y637F9QQ2x/flirt-loader

## Related

[[bndb2pat]] · [[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[sig-database]] · [[idenlib]] · [[ida-better-information]]
