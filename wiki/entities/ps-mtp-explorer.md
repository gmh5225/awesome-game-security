---
title: PS MTP Explorer
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/mathildehighbrow1050__ps-mtp-explorer.md
updated: 2026-12-27
confidence: medium
---

# PS MTP Explorer

**PS MTP Explorer** is a native PlayStation 4 homebrew file manager and PKG installer for jailbroken consoles, written in **C** with the **OpenOrbis PS4 toolchain**. It runs on the console itself and uses USB Media Transfer Protocol (MTP) to reach connected devices such as Android phones. (source: wiki/sources/descriptions/mathildehighbrow1050__ps-mtp-explorer.md)

Key capabilities (same source):

- **File management:** browses, copies, and organizes files on both the console and connected MTP devices.
- **PKG installation:** installs PKG packages directly from an on-screen interface that shows transfer progress.
- **Jailbreak-backed access:** integrates **libjbc** for the file access its console-side operations use, so it depends on an already jailbroken console and is not itself an exploit.
- **LAN pairing:** includes a pairing path based on **SPAKE** (password-authenticated key exchange). The source does not say which operations run over the paired link.

It sits in the README `PlayStation` lane as a storage and package utility for PS4 homebrew and console security research. Its USB-first, on-console design contrasts with [[remote-package-installer-ng]], a desktop app that queues PKG installs over the LAN.

## Links

- Repo: https://github.com/mathildehighbrow1050/ps-mtp-explorer

## Related

[[remote-package-installer-ng]] · [[orbis-web-manager]] · [[psfree-enhanced]] · [[cheatrunner-patches]] · [[drive-cloning-for-ps4-ps5]] · [[overviews/emulation]]
