---
title: Locationmask
kind: entity
topics: [mobile-security, game-hacking]
sources:
  - wiki/sources/descriptions/AIR-pixel__Locationmask.md
updated: 2026-12-17
confidence: high
---

# Locationmask

[[locationmask]] is an Android Xposed/LSPosed module designed to spoof location and sensor data directly within the processes of target applications without hooking the system server. By operating in-process, it manipulates GNSS ephemeris, NMEA sentences, Wi-Fi/cell tower details, step counters, and barometric pressure to provide realistic simulation capabilities. It supports point location spoofing, custom route emulation, real-world trace recording/playback, and features a floating virtual joystick. (source: wiki/sources/descriptions/AIR-pixel__Locationmask.md)

This tool is primarily utilized by mobile developers for testing location-aware applications, protecting privacy, and conducting mobile security research. It belongs to the mock-location bypass lane alongside tools like [[anywhere]], [[portal]], [[guise]], and [[locusmimic]].

## Links

- Repo: https://github.com/air-pixel/locationmask

## Related

[[overviews/mobile-security]] · [[concepts/mobile-anti-cheat]] · [[anywhere]] · [[portal]] · [[guise]] · [[locusmimic]]
