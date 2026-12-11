---
title: TyTon Detector
kind: entity
topics: [dma-attack, anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/TyTonTech__TyTonDetector.md
updated: 2026-12-11
confidence: high
---

# TyTon Detector

TyTyDetector (TyTonTech/TyTonDetector) is a Windows desktop application written in Rust and egui that scans the host operating system to identify traces of DMA cheat hardware, custom cheat drivers, and hardware identification spoofers. (source: wiki/sources/descriptions/TyTonTech__TyTonDetector.md)

## Core Capabilities

TyTon Detector performs deep analysis across multiple layers of the system to compute an itemized risk assessment with a cheat likelihood score:

*   **PCIe & USB Device Analysis:** Audits active PCIe devices and USB connections, and monitors setup history to identify traces of unplugged hardware or physical DMA accessories. (source: wiki/sources/descriptions/TyTonTech__TyTonDetector.md)
*   **System Configuration & Overlay Detection:** Evaluates system configurations and detects unauthorized overlay windows often used by game cheat software. (source: wiki/sources/descriptions/TyTonTech__TyTonDetector.md)
*   **Driver & Kernel Signature Auditing:** Audits kernel signatures and custom cheat drivers to find unauthorized driver residue. (source: wiki/sources/descriptions/TyTonTech__TyTonDetector.md)
*   **Hardware Identifier (HWID) Spotting:** Identifies mismatched hardware identifiers and hardware spoofing traces. (source: wiki/sources/descriptions/TyTonTech__TyTonDetector.md)

Designed for game security researchers, anti-cheat developers, and reverse engineers, TyTon Detector provides a comprehensive diagnostic suite to analyze physical and software-based game modification devices. (source: wiki/sources/descriptions/TyTonTech__TyTonDetector.md)

## Related

[[concepts/dma]] · [[concepts/hwid-spoofing]] · [[concepts/kernel-evidence-baseline]] · [[overviews/dma-attack]] · [[overviews/anti-cheat]]
