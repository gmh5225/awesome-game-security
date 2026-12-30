---
title: SwiftLens
kind: entity
topics: [reverse-engineering, mobile-security]
sources:
  - wiki/sources/descriptions/sohsatoh__ida-swiftlens.md
updated: 2026-12-30
confidence: medium
---

# SwiftLens

Python **IDA Pro 9.5+** plugin (sohsatoh) that makes **Hex-Rays** pseudocode for **Swift and Objective-C** binaries readable. It is aimed at reverse engineers and security researchers analyzing iOS apps, which can include mobile games. (source: wiki/sources/descriptions/sohsatoh__ida-swiftlens.md)

Listed under Cheat **IDA Plugins**. [[swift-ida]] fixes Swift calling conventions and multi-value returns, while SwiftLens cleans up the displayed pseudocode. [[workflow-objc]] does similar `objc_msgSend` cleanup in Binary Ninja, and [[malimite]] is a Ghidra-based decompiler for Swift and Objective-C app bundles.

## Pseudocode cleanup

- **Strings** — decodes small and large Swift strings back into text.
- **Calls** — rewrites `objc_msgSend` calls as named methods and properties.
- **Types** — resolves instance variable offsets and type metadata accessors.
- **Patterns** — folds block, `os_log`, and `DispatchQueue` code.
- **Noise** — hides retain/release and access-check code.

A rewrite is applied only when the whole pattern is understood, and it changes only the displayed pseudocode. A Clean Mode toggle switches back to the original output for comparison. (source: wiki/sources/descriptions/sohsatoh__ida-swiftlens.md)

## Other actions

- Scan Swift metadata and import Swift structs into Local Types.
- Add cross-references for `objc_msgSend` calls.
- Summarize endpoints and security APIs in an iOS audit overview.
- Generate [[frida]] hooks for the current function.
- Export the analysis as JSON.

## Limits

- Developed and tested on **arm64 iOS** binaries; the source does not claim testing on other targets.
- Clean Mode hides code by design, so check the original output before drawing conclusions about reference counting or access checks.

## Links

- Repo: https://github.com/sohsatoh/ida-swiftlens

## Related

[[overviews/reverse-engineering]] · [[overviews/mobile-security]] · [[swift-ida]] · [[ida-ios-helper]] · [[workflow-objc]] · [[malimite]] · [[aimachdec]] · [[runtime-viewer]] · [[frida-forge]]
