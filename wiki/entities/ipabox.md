---
title: IpaBox
kind: entity
topics: [mobile-security, graphics-api, reverse-engineering]
sources:
  - wiki/sources/descriptions/wkbin__IpaBox.md
updated: 2026-12-11
confidence: high
---

# IpaBox

An iOS app container for Android devices that enables importing, managing, and running decrypted iOS applications natively. It features a Material 3 launcher, translates Apple Metal graphics APIs to Vulkan to achieve hardware-accelerated rendering on Android GPUs, and provides essential system bridges for cameras, audio, and gesture navigation. The runtime supports app installation via local decrypted IPA packages or OTA manifest URLs, and includes a developer debug bridge for remote logging and deployment over USB or Wi-Fi. For security researchers, reverse engineers, and developers, IpaBox provides an isolated, containerized environment to dynamically analyze, test, and run unencrypted iOS applications on Android hardware. (source: wiki/sources/descriptions/wkbin__IpaBox.md)

## Links

- Repo: https://github.com/wkbin/ipabox

## Related

[[overviews/mobile-security]] · [[overviews/emulation]] · [[overviews/graphics-api]] · [[overviews/reverse-engineering]] · [[darwin-vm]] · [[vphone-windows]] · [[vphone-cli]] · [[vphone-ws]] · [[vphone-aio]] · [[hackios-xnu-kernel]]
