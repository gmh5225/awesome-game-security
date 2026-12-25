---
title: frida-mobile-triage
kind: entity
topics: [mobile-security, reverse-engineering]
sources:
  - wiki/sources/descriptions/ndtn3010__frida-mobile-triage.md
updated: 2026-12-25
confidence: medium
---

# frida-mobile-triage

**frida-mobile-triage** (ndtn3010) is a collection of lightweight, single-purpose Frida scripts designed for Android mobile triage and defensive security analysis. Written primarily in JavaScript, the toolkit provides diagnostic utilities to monitor anti-debugging probes, trace native library function exports, log JNI boundary calls, and inspect application memory. (source: wiki/sources/descriptions/ndtn3010__frida-mobile-triage.md)

Unlike many offensive bypass tools, this toolkit focuses entirely on passive observation rather than evasion or state tampering. It serves as a diagnostic utility for security analysts and mobile reverse engineers investigating Android applications.

## Key Features
- **Anti-Debugging Observation:** Monitors anti-debugging probes to see how an application behaves when analyzed.
- **Native Export Tracing:** Traces exported functions in native libraries.
- **JNI Boundary Logging:** Logs calls across the JNI boundary to audit interactions between Java and native layers.
- **Memory Inspection:** Inspects application memory at runtime.
- **Inline Hook Detection:** Detects ARM64 inline hooks on exported functions.
- **Decrypted String Logging:** Logs decrypted string constants at runtime.

## Links
- Repo: https://github.com/ndtn3010/frida-mobile-triage (Frida scripts for Android defensive triage, featuring anti-debug/anti-hook observation, JNI tracing, and inline-hook detection.)

## Related
[[frida]] · [[overviews/mobile-security]] · [[overviews/reverse-engineering]] · [[android-root-audit]] · [[layerlab]] · [[android-tamper-lab]]
