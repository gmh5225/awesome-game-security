---
title: Coroq
kind: entity
topics: [emulation, reverse-engineering, graphics-api, xbox]
sources:
  - wiki/sources/descriptions/EternalEXE__coroq.md
updated: 2026-12-23
confidence: high
---

# Coroq

**Coroq** (EternalEXE/coroq) 是一个适用于 Windows x64 的主机兼容性运行环境（compatibility runtime），允许用户直接在 PC 上原生运行他们自己拥有的 Xbox Series 游戏备份文件。该项目主要使用 Rust 和 C++ 编写，并利用 DirectX 12 渲染。它将游戏的原始 x86-64 可执行文件加载到自身进程中，并将主机系统库调用和 GFX10 着色器（shaders）翻译为 DXIL。 (source: wiki/sources/descriptions/EternalEXE__coroq.md)

## 主要特性

- **加载原始可执行文件**：将游戏的原始 x86-64 可执行文件载入自身进程运行。 (source: wiki/sources/descriptions/EternalEXE__coroq.md)
- **指令与着色器翻译**：支持翻译主机系统库调用，并将主机的 GFX10 着色器翻译为 PC 兼容的 DXIL（DirectX Intermediate Language）。 (source: wiki/sources/descriptions/EternalEXE__coroq.md)
- **多功能启动器**：附带详细的启动器（launcher），用于处理各种游戏配置、游戏存档和模组（mods）。 (source: wiki/sources/descriptions/EternalEXE__coroq.md)
- **交互式游戏内覆层**：内置一个交互式的游戏内覆层（overlay），提供丰富的功能。 (source: wiki/sources/descriptions/EternalEXE__coroq.md)
- **命令行接口与 MCP 支持**：提供命令行接口，并支持本地模型上下文协议（Model Context Protocol, MCP）。 (source: wiki/sources/descriptions/EternalEXE__coroq.md)
- **高级现代渲染技术**：完美支持光线追踪（ray tracing）、HDR，以及 DLSS、FSR 和 XeSS 图像超分辨率（upscaling）等前沿画面技术。 (source: wiki/sources/descriptions/EternalEXE__coroq.md)
- **集成诊断与逆向工程**：内置诊断模块，为游戏模拟、图形 API 翻译和系统级逆向工程提供了一个先进的研究平台。 (source: wiki/sources/descriptions/EternalEXE__coroq.md)

## 相关链接

- 仓库地址：https://github.com/EternalEXE/coroq

## 相关主题

[[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]] · [[concepts/xbox]] · [[concepts/compatibility-layer]]
