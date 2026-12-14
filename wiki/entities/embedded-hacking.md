---
title: Embedded-Hacking
kind: entity
topics: [reverse-engineering, game-hacking, mobile-security]
sources:
  - wiki/sources/descriptions/mytechnotalent__Embedded-Hacking.md
  - wiki/sources/descriptions/mytechnotalent__embedded-hacking.md
updated: 2026-12-14
confidence: medium
---

# Embedded-Hacking

Free hands-on embedded hacking course and lab collection for the Raspberry Pi Pico 2 (RP2350): C firmware with the Pico SDK and CMake, progressing from GPIO and data-type exercises to inline ARM assembly and register-level hardware manipulation without SDK abstractions. Weekly lesson modules with slides accompany numbered labs covering sensors and peripherals (DHT11, LCD, servo, IR). A Python firmware patcher demonstrates binary patching of compiled ARM Thumb floating-point instructions to alter sensor readings at the machine-code level. Uses GDB, Ghidra, and OpenOCD for firmware reverse engineering. (source: wiki/sources/descriptions/mytechnotalent__embedded-hacking.md)

Targets embedded security practitioners, firmware reverse engineers, and anyone building low-level hardware-hacking / IoT security skills.

Consumer smart-speaker unlock workflows such as [[firebreak]] (Echo Dot 2nd gen; Fire OS ↔ amonet rooted targets via MediaTek bootrom and USB tooling) complement lab-style RP2350 firmware RE here. (source: wiki/sources/descriptions/bboe__firebreak.md)

Complements the same author's multi-arch RE curriculum [[mytechnotalent-reverse-engineering]], Windows RE guide [[hacking-windows]], language-specific RE courses [[hacking-rust]] and [[go-hacking]], and macOS RE course [[mac-hacking]].

## Links

- Repo: https://github.com/mytechnotalent/embedded-hacking

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[overviews/mobile-security]] · [[mytechnotalent-reverse-engineering]] · [[hacking-windows]] · [[hacking-rust]] · [[go-hacking]] · [[mac-hacking]] · [[mcp-gdb]] · [[sjcam]] · [[firebreak]]
