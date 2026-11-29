---
title: vtguard
kind: entity
topics: [anti-cheat, game-hacking, graphics-api, windows-kernel]
sources:
  - wiki/sources/descriptions/jxeqoz__vtguard.md
updated: 2026-11-29
confidence: medium
---

# vtguard

Header-only C++20 Windows x64 library for anti-cheat and game-client developers who need to **detect and repair** virtual method table (VMT) hooks on MSVC polymorphic objects and COM interfaces. Checks include vptr placement in module read-only data, RTTI validation via `CompleteObjectLocator`, live snapshot versus on-disk PE comparison with relocation replay, and inline prologue comparison—naming hooked slots and restoring them from a trusted snapshot or signed module image. A background watchdog re-verifies under concurrent re-hooking; `PAGE_GUARD` traps attribute writes to the offending module. DXGI helpers target `IDXGISwapChain::Present` hooks with an Authenticode signer allowlist so legitimate overlays are not stripped blindly. Ships in-process victim and attacker examples. (source: wiki/sources/descriptions/jxeqoz__vtguard.md)

## Links

- Repo: https://github.com/jxeqoz/vtguard

## Related

[[present-hook]] · [[present-hook-detection]] · [[hook-buster]] · [[hookhunter]] · [[polyhook]] · [[skiphook]] · [[overviews/anti-cheat]] · [[overviews/graphics-api]] · [[overviews/game-hacking]]