---
title: PCILeech Free DMA Firmware (mooser1337)
kind: entity
topics: [dma-attack, anti-cheat, reverse-engineering]
sources:
  - wiki/sources/descriptions/mooser1337__PCILeech-Free-DMA-Firmware.md
updated: 2026-12-18
confidence: high
---

# PCILeech Free DMA Firmware (mooser1337)

**[[pcileech]]-class custom FPGA DMA firmware** specifically designed to emulate the **Intel X710 10GBASE-T Ethernet controller** on PCIe. Implemented to bypass anti-cheat systems such as **[[easy-anti-cheat]]** and **[[battleye]]** via full PCIe hardware-level emulation. (source: wiki/sources/descriptions/mooser1337__PCILeech-Free-DMA-Firmware.md)

## Anti-Cheat Context & Features

The project supports high-fidelity hardware-level features required for platform-trust and containment verification:
- **VT-d / SVM / IOMMU** state compatibility.
- Compatibility with **TPM 2.0** and **Secure Boot** environments.

Unlike commercial custom firmware providers that repackage public templates at exorbitant prices, this repository provides a free custom firmware template and includes warning lists warning security researchers against overpriced public-template commercial schemes. It is intended for security researchers and reverse engineers to evaluate hardware-assisted anti-cheat compatibility and endpoint-emulation defenses. (source: wiki/sources/descriptions/mooser1337__PCILeech-Free-DMA-Firmware.md)

## Links

- Repo: https://github.com/mooser1337/PCILeech-Free-DMA-Firmware

## Related

[[pcileech]] · [[pcileech-fpga]] · [[concepts/dma]] · [[iommu]] · [[overviews/dma-attack]] · [[overviews/anti-cheat]] · [[easy-anti-cheat]] · [[battleye]]
