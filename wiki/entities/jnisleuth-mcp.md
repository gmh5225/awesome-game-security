---
title: JNISleuth-MCP
kind: entity
topics: [mobile-security, reverse-engineering]
sources:
  - wiki/sources/descriptions/nighthawkk__JNISleuth-MCP.md
updated: 2026-12-03
confidence: medium
---

# JNISleuth-MCP

Analysis pipeline and **Model Context Protocol (MCP)** server that links Android **DEX** bytecode to stripped **ARM64** native libraries by recovering **RegisterNatives** bindings and mapping Java methods to functions in loaded `.so` files. Static ELF and DEX parsing, **OLLVM** indirect-branch (**BR X8**) resolution and patching, optional Unicorn or built-in micro-emulation of `JNI_OnLoad`, and automated **JNIEnv** vtable typing sync into **Ghidra** and **IDA Pro 9.0** via bundled bridge scripts. A **FastMCP** server exposes cross-boundary slices (Jadx decompilation through JNI bridges to native C), HTML Studio reports, and streamable HTTP MCP for LLM-assisted workflows. Primarily Python with an optional C++ **Dobby**-based collector agent, Docker packaging with Jadx CLI, and sample malware-style APKs for testing—aimed at mobile malware analysts, app-security assessors, and reverse engineers tracing obfuscated JNI without constant context switching between Java and native disassemblers. (source: wiki/sources/descriptions/nighthawkk__JNISleuth-MCP.md)

Narrower than full-device orchestration MCP such as [[android-re-mcp]] (live ADB + static/dynamic/patch/traffic on a connected phone) and complementary to runtime JNI discovery via [[frida-find-jni-native-methods]]—JNISleuth-MCP emphasizes static RegisterNatives recovery, stripped `.so` typing, OLLVM BR patching, and disassembler sync for Java↔native bridge workflows.

## Links

- Repo: https://github.com/nighthawkk/JNISleuth-MCP

## Related

[[overviews/mobile-security]] · [[overviews/reverse-engineering]] · [[android-re-mcp]] · [[frida-find-jni-native-methods]] · [[jadx]] · [[ghidra]] · [[delamain]] · [[apktool-mcp-server]]