---
title: TDL (Turla Driver Loader)
kind: entity
topics: [windows-kernel, anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/hfiref0x__TDL.md
updated: 2026-12-07
confidence: medium
---

# TDL (Turla Driver Loader)

**Turla Driver Loader** — Windows x64 research loader (hfiref0x; C / Visual Studio + WDK) that bypasses **Driver Signature Enforcement (DSE)** by abusing VirtualBox **`VBoxDrv`**’s legitimate kernel-module loading interface to map specially built **driverless** payloads into ring 0. Uses bootstrap shellcode and **DeviceIoControl** handshakes rather than patching kernel globals such as **`g_CiOptions`**, avoiding PatchGuard-sensitive tricks common in simpler DSE toggles. Embeds multiple generations of vulnerable VBoxDrv images, negotiates version-specific ioctl dialects through the pre-3.2 line, and ships sample dummy drivers illustrating user-mode access to kernel-resident buffers not registered like normal loaded modules. Aimed at administrators and kernel security researchers studying signed-driver abuse, DSE evasion, and wild techniques (Turla, AcidBox) relevant to anti-cheat and game-security kernel threat analysis. (source: wiki/sources/descriptions/hfiref0x__TDL.md)

Adjacent to multi-provider mappers such as [[kdu]] and runtime PG+DSE disable tooling such as [[upgdsed]] — here the focus is **VBoxDrv**-mediated driverless mapping without CI global patch, closer to wild Turla-class signed-driver abuse than generic `g_CiOptions` toggles.

## Links

- Repo: https://github.com/hfiref0x/TDL

## Related

[[byovd]] · [[kdu]] · [[upgdsed]] · [[ioctlpus]] · [[patchguard]] · [[known-driver-mappers]] · [[overviews/windows-kernel]]