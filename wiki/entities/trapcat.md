---
title: Trapcat
kind: entity
topics: [game-network, anti-cheat]
sources:
  - wiki/sources/descriptions/trapcat-net__trapcat.md
updated: 2026-12-22
confidence: high
---

# Trapcat

**Trapcat** is a self-hosted, driverless, and privacy-respecting network security agent written in Go. It is designed to prevent banned users from evading restrictions (such as via VPNs or new IP addresses) across games, APIs, and web servers by leveraging network-level fingerprinting and risk scoring. (source: wiki/sources/descriptions/trapcat-net__trapcat.md)

## Modular Detection Pipeline

Trapcat operates a multi-layered signal analysis pipeline to flag and restrict malicious actors at the network level, before they can establish connections to target applications:
*   **TCP/IP Fingerprinting:** Analyzes passive network-level packet characteristics to identify client machine patterns, which remain consistent even if IP addresses or routing paths change.
*   **VPN and Proxy Range Matching:** Integrates VPN range detection to identify traffic originating from hosting providers, proxies, or anonymizing networks.
*   **Application-Level Telemetry:** Combines raw network-layer signals with application-level identifiers to contextualize client traffic.
*   **Multi-Layered Risk Scoring:** Aggregates network and application signals to compute an overall risk assessment, allowing automated enforcement actions.

## Deployment & Enforcement

Because Trapcat is self-hosted and driverless, it offers a lightweight and privacy-respecting solution for game developers, server operators, and web administrators. The system can automatically flag or drop suspicious connections directly at the network level, protecting downstream game servers and web services from abuse.

## Links

- Repo: https://github.com/trapcat-net/trapcat

## Related

[[overviews/game-network]] · [[concepts/network-environment-evidence]] · [[overviews/anti-cheat]] · [[concepts/detector-operations]]
