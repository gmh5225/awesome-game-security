---
title: Poor-DMA
kind: entity
topics: [dma-attack, windows-kernel, reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/plisskien__Poor-DMA.md
updated: 2026-12-21
confidence: high
---

# Poor-DMA

Poor-DMA is a remote memory introspection tool that enables hardware-free, DMA-style memory analysis over a local area network (LAN). Written primarily in Rust, the project serves as a software-based alternative to hardware-based PCIe DMA cards (such as those based on [[pcileech]]). (source: wiki/sources/descriptions/plisskien__Poor-DMA.md)

## How it works

The tool achieves remote physical memory introspection through the following mechanism:

1. **Target Server (BYOVD):** A minimal server runs on the target Windows machine, reading raw physical memory by exploiting a Microsoft-signed Windows Defender diagnostic driver (**`KslD.sys`**) using a Bring Your Own Vulnerable Driver (BYOVD) attack vector. (source: wiki/sources/descriptions/plisskien__Poor-DMA.md)
2. **Analysis Client:** A client on a separate analysis machine connects to the target server over the network. It performs x64 page-table walking, virtual-to-physical address translation, process and module parsing, and CR3/PFN recovery entirely in software on the analysis side. (source: wiki/sources/descriptions/plisskien__Poor-DMA.md)

This architecture provides an interactive command-line interface and library designed for reverse engineering, anti-cheat research, and game security analysis without requiring expensive physical FPGA DMA hardware. (source: wiki/sources/descriptions/plisskien__Poor-DMA.md)

## Links

- Repo: https://github.com/plisskien/Poor-DMA

## Related

[[byovd]] · [[dma]] · [[overviews/dma-attack]] · [[overviews/windows-kernel]] · [[overviews/game-hacking]]
