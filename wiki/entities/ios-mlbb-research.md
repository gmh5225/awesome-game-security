---
title: ios-mlbb-research
kind: entity
topics: [mobile-security, anti-cheat, reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/Leeksov__ios-mlbb-research.md
updated: 2026-12-02
confidence: medium
---

# ios-mlbb-research

Research documentation on reverse engineering **Mobile Legends: Bang Bang** on iOS, focused on Moonton and **ByteDance GSDK** anti-cheat and client integrity. The write-ups map how independent layers cooperate: **OLLVM**-obfuscated native game checks, the Rust **BDGP** probe engine, the **Navi** integrity bytecode virtual machine, managed **IL2CPP** anti-cheat reporters, and encrypted telemetry to GSDK endpoints with **X-Gorgon**-style request signing. Coverage includes the detection matrix, VM delivery and integrity hashing, protobuf schemas, transport crypto, and IL2CPP metadata obfuscation; companion Python scripts reimplement request signing and decrypt GSDK report payloads for offline analysis. The corpus targets game-security researchers and defenders seeking a structured interoperability view—not live bypass or cheat tooling. (source: wiki/sources/descriptions/Leeksov__ios-mlbb-research.md)

Complements other Leeksov iOS defensive maps such as [[roblox-ios-research]] and [[rustsecure-re]], and ByteDance-family iOS integrity RE such as [[bytedance-jb-research]].

## Links

- Repo: https://github.com/Leeksov/ios-mlbb-research [Documented iOS Mobile Legends RE of ByteDance GSDK integrity layers, Navi VM, native/managed AC checks, and transport without distributing bypass tooling]

## Related

[[bytedance-jb-research]] · [[roblox-ios-research]] · [[rustsecure-re]] · [[il2cpp]] · [[control-flow-flattening]] · [[sgame-ace-analysis]] · [[overviews/mobile-security]] · [[overviews/anti-cheat]] · [[concepts/mobile-anti-cheat]] · [[overviews/reverse-engineering]]