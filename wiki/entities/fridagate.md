---
title: Fridagate
kind: entity
topics: [mobile-security, reverse-engineering]
sources:
  - wiki/sources/descriptions/JavierOlmedo__Fridagate.md
updated: 2027-01-02
confidence: medium
---

# Fridagate

**Fridagate** (JavierOlmedo/Fridagate) is an Android penetration testing toolkit for rooted devices. It combines a [[concepts/frida|Frida]] server manager and a traffic interception proxy controller in one on-device app, written in Kotlin with Jetpack Compose and an MVVM architecture. (source: wiki/sources/descriptions/JavierOlmedo__Fridagate.md)

## Capabilities

| Component | Role |
|-----------|------|
| **Frida server manager** | Downloads, installs, starts, and stops `frida-server` directly on the device |
| **Proxy controller** | Routes traffic from the whole device or a single app through Burp Suite, Caido, or mitmproxy, using iptables rules or the Android system proxy |
| **CA certificate install** | Installs the proxy's CA certificate as a system certificate |
| **On-device scripts (experimental)** | Uses `frida-inject` to run bundled JavaScript scripts for bypassing root detection and SSL pinning, plus user-supplied scripts, without a PC |

(source: wiki/sources/descriptions/JavierOlmedo__Fridagate.md)

## Scope and limits

The app is aimed at mobile security researchers and penetration testers who want to set up and diagnose dynamic analysis and traffic inspection sessions with fewer manual ADB commands. It requires a rooted device, and on-device script execution is experimental. (source: wiki/sources/descriptions/JavierOlmedo__Fridagate.md)

When interpreting a capture made with this setup, record the routing method, whether a system CA was installed, and which scripts ran. See [[mobile-network-trust-evidence]].

## Positioning

Listed under **Cheat → Frida**, Fridagate manages `frida-server` from a standalone app, while [[frida-magisk]], [[magisk-frida]], and [[frida-rs]] deliver it through root modules. [[android-frida-bypass-suite]] also pairs Frida hooks with proxying, with a focus on the hooks themselves.

## Links

- Repo: https://github.com/JavierOlmedo/Fridagate

## Related

[[concepts/frida]] · [[mobile-network-trust-evidence]] · [[frida-magisk]] · [[magisk-frida]] · [[frida-rs]] · [[android-frida-bypass-suite]] · [[overviews/mobile-security]]
