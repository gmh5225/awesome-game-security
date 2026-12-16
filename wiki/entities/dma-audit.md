---
title: DMA Audit
kind: entity
topics: [dma-attack, anti-cheat]
sources:
  - wiki/sources/descriptions/expeuser__dma_audit.md
updated: 2026-12-16
confidence: high
---

# DMA Audit

DMA Audit (expeuser/dma_audit) is a Windows user-mode utility written in C++20 designed to verify PCIe devices and Direct Memory Access (DMA) card firmware. The tool assists game security researchers, reverse engineers, and anti-cheat developers in analyzing hardware-based DMA devices, validating their stealth configurations, and auditing firmware against common detection vectors. (source: wiki/sources/descriptions/expeuser__dma_audit.md)

## Core Capabilities

The utility performs deep verification of physical PCIe devices and firmware configurations using a multi-layered detection approach:

*   **Telemetry Acquisition:** Reads live PCIe bus telemetry directly from the host system utilizing Windows APIs, ACPI, and SMBIOS tables. (source: wiki/sources/descriptions/expeuser__dma_audit.md)
*   **Configuration Space Analysis:** Analyzes 256-byte legacy or 4-kilobyte extended PCIe configuration space dumps, conducting byte-by-byte comparisons with authentic hardware donor devices to identify inconsistencies. (source: wiki/sources/descriptions/expeuser__dma_audit.md)
*   **Scoring Engine:** Employs a scoring system to evaluate and flag potential cheat-hardware detection vectors, such as overused donor IDs, invalid or malformed PCI capability chains, and active debugging interfaces (e.g., USB or JTAG). (source: wiki/sources/descriptions/expeuser__dma_audit.md)

This audit tooling allows developers to discover and repair discrepancies in custom firmware (CFW) to improve its fidelity, while helping security researchers benchmark anti-cheat defensive detection strategies. (source: wiki/sources/descriptions/expeuser__dma_audit.md)

## Related

[[concepts/dma]] · [[overviews/dma-attack]] · [[overviews/anti-cheat]]
