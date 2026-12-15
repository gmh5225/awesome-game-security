---
title: hotd0g-files
kind: entity
topics: [mobile-security, reverse-engineering]
sources:
  - wiki/sources/descriptions/joranemla__hotd0g-files.md
updated: 2026-12-15
confidence: high
---

# hotd0g-files

An iOS file browser, application data manager, and local web server built on the `hotd0g` and `worse_query` sandbox escape vulnerabilities. Written in Objective-C and Swift, Hotd0g Files is designed for non-jailbroken devices running iOS 15 to 27. It allows security researchers, reverse engineers, and power users to access application sandboxes (app data containers, app groups, and extension data) without requiring a jailbreak or kernel exploit. (source: wiki/sources/descriptions/joranemla__hotd0g-files.md)

Key capabilities include:
- **Sandbox Escape Integration**: Utilizes the `hotd0g` and `worse_query` vulnerabilities to bypass container isolation on non-jailbroken devices.
- **Data Management**: Supports backing up, restoring, or clearing app data, cleaning system caches, and viewing device crash logs.
- **Integrated Viewers**: Features built-in viewers for plist, SQLite, hex, text, and media.
- **Local Web Server**: Includes an integrated Wi-Fi sharing web server to transfer and inspect files from a local network.

This utility is a vital resource for iOS game-security and application-security researchers studying iOS container isolation and sandbox-boundary behavior under non-jailbroken conditions, serving as a counterpart to userspace tools like [[bad-query]] and [[copyapp]]. (source: wiki/sources/descriptions/joranemla__hotd0g-files.md)

## Links

- Repo: https://github.com/joranemla/hotd0g-files

## Related

[[overviews/mobile-security]] · [[overviews/reverse-engineering]] · [[concepts/mobile-trust-boundaries]] · [[bad-query]] · [[copyapp]]
