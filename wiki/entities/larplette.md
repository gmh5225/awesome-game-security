---
title: Larplette
kind: entity
topics: [emulation, reverse-engineering, graphics-api, xbox]
sources:
  - wiki/sources/descriptions/realairr__larplette.md
updated: 2026-12-21
confidence: high
---

# Larplette

**Larplette** (realairr/larplette) 是一个纯净、离线的 Xbox Series 兼容层与 Rust 启动器，旨在 Windows x64 系统上运行合法拥有的主机游戏可执行文件。该项目主要使用 Rust 编写，派生自 VODKA，并提供了一个定制的便携式图形用户界面 (GUI)。Larplette 通过高位抽象模拟（HLE）来仿真主机系统模块，并且不含任何遥测或网络依赖。 (source: wiki/sources/descriptions/realairr__larplette.md)

## 主要特性

- **离线 Xbox Series 兼容层**：设计用于在 Windows x64 PC 上安全运行合法拥有的主机游戏可执行文件，不含遥测和网络依赖。 (source: wiki/sources/descriptions/realairr__larplette.md)
- **便携式 Rust 启动器**：集成定制的便携式图形用户界面 (GUI) 启动器，便于游戏管理和运行配置。 (source: wiki/sources/descriptions/realairr__larplette.md)
- **强大的图形翻译与支持**：利用 Direct3D 12 翻译和着色器替换编译（shader replacement compiling）技术，将主机的图形指令顺畅呈现在 PC 硬件上。 (source: wiki/sources/descriptions/realairr__larplette.md)
- **主流超分辨率集成**：集成现代 PC 游戏画质增强技术，支持 DLSS、FSR 和 XeSS 图像超分辨率。 (source: wiki/sources/descriptions/realairr__larplette.md)
- **逆向工程与图形调试**：为逆向工程、图形调试以及 Xbox 主机系统的高层次模拟研究提供了宝贵的开源范例。 (source: wiki/sources/descriptions/realairr__larplette.md)

## 相关链接

- 仓库地址：https://github.com/realairr/larplette

## 相关主题

[[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]] · [[concepts/xbox]] · [[concepts/compatibility-layer]]
