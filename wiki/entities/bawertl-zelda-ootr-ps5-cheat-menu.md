---
title: bawertl-zelda-ootr-ps5-cheat-menu
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/bawertl__bawertL-Zelda-OoTR-PS5-Cheat-Menu.md
updated: 2026-12-06
confidence: medium
---

# bawertl-zelda-ootr-ps5-cheat-menu

**bawertl/bawertL-Zelda-OoTR-PS5-Cheat-Menu** delivers a **native in-game cheat menu** for *The Legend of Zelda: Ocarina of Time Remake* on **PlayStation 5**, integrated into the **Longshot Oberon** homebrew port rather than shipping a prebuilt binary. A **Python-driven Windows installer** patches Oberon host, input, damage, and Vulkan menu sources with **Prospero-specific** hooks and injects C header and overlay code. Toggles cover infinite rupees, scaled super jump, infinite health, infinite magic, and no fall damage; the menu opens via **DualSense L3+R3** chord input. Batch helpers automate install, **SHA256-based** source verification, local backup, restore, and rebuild of the title executable from the user’s own game tree. (source: wiki/sources/descriptions/bawertl__bawertL-Zelda-OoTR-PS5-Cheat-Menu.md)

README: [Native PS5 in-game cheat menu and patch installer for Zelda OoTR Remake (Longshot Oberon), with documented DualSense controls](https://github.com/bawertl/bawertL-Zelda-OoTR-PS5-Cheat-Menu).

Aimed at researchers and modders studying **console homebrew**, **runtime patching of lifted/decompiled game code**, and practical cheat-menu UX on modern PS5 firmware—complementary to external XML patch libraries and live debug tooling.

## Related

[[gta-vi-ps5-patches]] · [[cheatrunner-patches]] · [[reaperpy]] · [[niak-ps5]] · [[zelda3]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]]

## Links

- Repo: https://github.com/bawertl/bawertL-Zelda-OoTR-PS5-Cheat-Menu