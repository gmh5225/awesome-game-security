---
title: Chrysalis
kind: entity
topics: [mobile-security, anti-cheat, reverse-engineering]
sources:
  - wiki/sources/descriptions/Huai-Tian__Chrysalis.md
updated: 2026-12-30
confidence: medium
---

# Chrysalis

**Chrysalis** (Huai-Tian/Chrysalis) is a **Pure-Rust Android APK/AAB protector**. A Rust CLI compiles selected DEX methods into **C11** native libraries, packages a signed APK or unsigned App Bundle, and can encrypt chosen assets. Method selection uses Java annotations and class filters. The project is aimed at developers who own or are authorized to modify an app and who want to raise the cost of reverse engineering and tampering. (source: wiki/sources/descriptions/Huai-Tian__Chrysalis.md)

README lane: Anti Cheat → Binary Packer — Pure-Rust APK/AAB protector with dex2c, CVM virtualization, resource/asset hardening, and v2+v3 signing. Sits beside Android packers [[hyapk]] and [[dex2c]], and smali obfuscators such as [[obfuscapk]].

## Backends

| Backend | Role |
|---------|------|
| dex2c | Selected DEX methods compiled to C11 native libraries |
| CVM | DEX virtual machine for selected methods |
| Hybrid | Combination of dex2c and CVM backends |
| APK-only extract | Method extraction into an offline archive |

Java annotations and class filters choose which methods enter a backend. (source: wiki/sources/descriptions/Huai-Tian__Chrysalis.md)

## Optional hardening

- String encryption and native integer masking
- Resource obfuscation
- AES-256-GCM asset authentication
- APK integrity checks that bind the signing certificate and package digest before JNI registration
- v2+v3 APK signing (README entry)

## Runtime

A C11 and Java runtime loads the generated library per ABI, serves encrypted files, and can intercept trusted offline WebView content. (source: wiki/sources/descriptions/Huai-Tian__Chrysalis.md)

## Links

- Repo: https://github.com/Huai-Tian/Chrysalis

## Related

[[hyapk]] · [[dex2c]] · [[obfuscapk]] · [[mobile-anti-cheat]] · [[overviews/mobile-security]] · [[overviews/anti-cheat]] · [[overviews/reverse-engineering]] · [[jadx]] · [[apktool]]
