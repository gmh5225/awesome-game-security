---
title: Guise
kind: entity
topics: [mobile-security, game-hacking, anti-cheat]
sources:
  - wiki/sources/descriptions/Lecheeel__Guise.md
updated: 2026-12-07
confidence: medium
---

# Guise

Open-source **Android** app (Lecheeel; **Kotlin** + **Jetpack Compose**) for **per-app or device-wide** spoofing of device identity and environmental signals on **LSPosed**, **Vector**, or similar **libxposed** frameworks. Targets **Android 10–17**. (source: wiki/sources/descriptions/Lecheeel__Guise.md)

**Hook surface:** build fingerprint and hardware/brand metadata; **Android ID**, **IMEI**, advertising IDs, and **MAC** addresses; carrier and **SIM** settings; **virtual camera** output; custom **system properties** from JSON. Can **capture and replay** GPS/GNSS, Wi-Fi scans, **BLE** beacons, and cellular observations. Ships large offline **device and carrier catalogs** for realistic profile templates.

Primary audiences include privacy researchers and **game-security practitioners** who need scoped control over the fingerprint and sensor APIs that mobile games and anti-fraud stacks consume—complementing location-focused [[portal]] and identifier-only modules such as [[android-faker]] or Magisk profile packs like [[spoofing-collection]].

## Links

- Repo: https://github.com/Lecheeel/Guise

## Related

[[portal]] · [[android-faker]] · [[hidemyandroid]] · [[spoofing-collection]] · [[easypixel]] · [[xcam-enhanced]] · [[locusmimic]] · [[xposed-module-kit]] · [[overviews/mobile-security]] · [[concepts/mobile-anti-cheat]]