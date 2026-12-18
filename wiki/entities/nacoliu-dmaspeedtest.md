---
title: nacoliu-dmaspeedtest
kind: entity
topics: [dma-attack, reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/NaCoLiu__DMASpeedTest.md
updated: 2026-12-18
confidence: high
---

# nacoliu-dmaspeedtest

Windows-based **Direct Memory Access (DMA) benchmark** application written in Rust (**GPUI** and **Ely Core**) that provides a desktop user interface for device speed and stability testing. It leverages the **LeechCore C API** and **MemProcFS VMM** for hardware discovery and memory operations. The tool runs single-page read tests, scatter throughput measurements, and multi-threaded stress tests, while featuring automated dependency resolution, SHA-256 verification, and Microsoft Symbol Server integration for target kernel PDB downloads. This utility is designed for game security researchers, reverse engineers, and hardware developers seeking to benchmark DMA device performance and connection integrity. (source: wiki/sources/descriptions/NaCoLiu__DMASpeedTest.md)

## Links

- Repo: https://github.com/NaCoLiu/DMASpeedTest

## Related

[[dma]] · [[pcileech]] · [[dma-speedtest-memflow-rs]] · [[overviews/dma-attack]] · [[overviews/reverse-engineering]] · [[overviews/game-hacking]]
