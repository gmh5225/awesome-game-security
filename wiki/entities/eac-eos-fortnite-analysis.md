---
title: eac-eos-fortnite-analysis
kind: entity
topics: [anti-cheat, reverse-engineering, windows-kernel, game-hacking]
sources:
  - wiki/sources/descriptions/tylerkenyon__eac-eos-fortnite-analysis.md
updated: 2026-12-02
confidence: medium
---

# eac-eos-fortnite-analysis

**eac-eos-fortnite-analysis** (tylerkenyon) is an educational reverse-engineering study of **Fortnite production (`prod-fn`) Easy Anti-Cheat on Epic Online Services (EOS)**. Documented architecture spans the **usermode service**, **chain-ciphered encrypted runtime module**, **EOS SDK AntiCheat integration**, and **kernel driver**, including boot flow, IPC, ring-0 callbacks, and enforcement paths. Driver obfuscation notes cover an **r12 context cage** and **SplitMix64** dynamic import resolution. Hardware-trust material documents **DMA**, **IOMMU**, **TPM attestation**, and **HWID telemetry** checks. A large **Python** toolchain decrypts the ciphered `easyanticheat` payload, inspects unpacked PEs, **traces and partially devirtualizes** the driver with Unicorn, and catalogs EOS AntiCheat exports and IPC artifacts. Sample configs, certificates, logs, and metadata support local reproduction when paired with **your own game binaries** (not distributed). Target audience: security researchers and reverse engineers mapping modern commercial anti-cheat on Windows—not a live bypass kit. (source: wiki/sources/descriptions/tylerkenyon__eac-eos-fortnite-analysis.md)

Listed under **Cheat → Explore AntiCheat System:EAC** beside Fortnite stack dossiers such as [[fortnite-ac-reversal]] and external-VM kernel forensics such as [[all-about-eac]].

## Links

- Repo: https://github.com/tylerkenyon/eac-eos-fortnite-analysis (Fortnite prod-fn EAC/EOS architecture RE: chain-ciphered runtime, EOS SDK ABI, r12-caged kernel driver, callbacks, DMA/HWID telemetry)

## Related

[[easy-anti-cheat]] · [[fortnite-ac-reversal]] · [[all-about-eac]] · [[eac-reversal]] · [[eac-extractor-utility]] · [[dma]] · [[iommu]] · [[hwid-spoofing]] · [[kernel-callbacks]] · [[overviews/anti-cheat]] · [[overviews/reverse-engineering]] · [[overviews/windows-kernel]]