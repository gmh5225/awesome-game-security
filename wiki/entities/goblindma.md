---
title: GoblinDMA
kind: entity
topics: [dma-attack, reverse-engineering]
sources:
  - wiki/sources/descriptions/h4rm0n1c__goblindma.md
updated: 2026-12-12
confidence: medium
---

# GoblinDMA

Configurable **PCIe-to-DDR3 FPGA DMA engine and control library** designed for the Intel Stratix V FPGA on Microsoft Catapult v2 hardware. GoblinDMA features SystemVerilog RTL implementing dual-channel memory transfer logic and a DDR line fabric with lease-based security, coupled with a Linux-based C control library that interfaces directly through VFIO without requiring custom kernel drivers. (source: wiki/sources/descriptions/h4rm0n1c__goblindma.md)

Reference stack for custom PCIe DMA FPGA designs and study of DMA attack surfaces relevant to game anti-cheat, driver-less hardware access, and low-level containment research. Sits beside [[cyclone-v-pcie-avmm-dma]], [[litepcie]], [[pcileech-fpga]], and [[learn-fpga-programming]] on [[overviews/dma-attack]].

## Architecture

- **Hardware Platform:** Intel Stratix V FPGA on Microsoft Catapult v2 hardware. (source: wiki/sources/descriptions/h4rm0n1c__goblindma.md)
- **DMA Core:** Dual-channel memory transfer logic implemented in SystemVerilog. (source: wiki/sources/descriptions/h4rm0n1c__goblindma.md)
- **Security Control:** DDR line fabric featuring lease-based security. (source: wiki/sources/descriptions/h4rm0n1c__goblindma.md)
- **Userspace Control:** Linux-based C control library interfacing directly through VFIO, avoiding the need for custom kernel drivers. (source: wiki/sources/descriptions/h4rm0n1c__goblindma.md)
- **Verification:** Detailed simulation models, hardware timing reports, and testing utilities to validate data integrity and timing closure. (source: wiki/sources/descriptions/h4rm0n1c__goblindma.md)

## Research use

GoblinDMA serves as a valuable reference for hardware developers, reverse engineers, and security researchers analyzing FPGA-based direct memory access mechanisms and hardware-assisted memory acquisition techniques. Its driver-less VFIO implementation shows how user-space tools can orchestrate high-performance DMA transactions directly with FPGA devices under Linux-based analysis hosts. (source: wiki/sources/descriptions/h4rm0n1c__goblindma.md)

## Links

- Repo: https://github.com/h4rm0n1c/goblindma

## Related

[[cyclone-v-pcie-avmm-dma]] · [[litepcie]] · [[pcileech-fpga]] · [[pcileech]] · [[memory-acquisition-path]] · [[iommu]] · [[overviews/dma-attack]]
