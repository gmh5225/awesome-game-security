---
title: Fireball
kind: entity
topics: [emulation, reverse-engineering, graphics-api, xbox]
sources:
  - wiki/sources/descriptions/zinpod__Fireball.md
updated: 2026-12-18
confidence: high
---

# Fireball

**Fireball** (zinpod/Fireball) 是一个开源的游戏启动器和兼容层，旨在 Windows 或 Linux PC 上运行 Xbox Series（Scarlett）主机平台的构建。它主要使用 Rust 和 TypeScript 开发，并基于 Tauri 框架构建。该项目通过高位抽象模拟（HLE）来模拟 Xbox 系统 API、内存管理、高速存储系统以及 DirectX 12X 图形接口，使用户能够在没有官方专有开发套件的情况下，在现代 PC 硬件上运行、分析和调试未经修改的 Scarlett PE 二进制文件。 (source: wiki/sources/descriptions/zinpod__Fireball.md)

## 主要特性

- **直接加载 unaltered Scarlett PE 二进制文件**：能够加载并直接运行未经修改的主机可执行文件，具有卓越的系统兼容性。 (source: wiki/sources/descriptions/zinpod__Fireball.md)
- **Direct3D 12X HLE 与着色器翻译**：提供 Direct3D 12X 高位抽象模拟和高级着色器翻译及替换系统，使原本为主机设计的图形指令能够在 PC GPU 上无缝渲染。 (source: wiki/sources/descriptions/zinpod__Fireball.md)
- **现代超分辨率与帧生成集成**：支持集成现代 PC 图形技术，如 DLSS 和帧生成（Frame Generation），极大提升了高分辨率下的流畅度。 (source: wiki/sources/descriptions/zinpod__Fireball.md)
- **画幅与分辨率修正**：支持 ultrawide 宽屏分辨率补丁，改善游戏在宽屏 PC 上的视觉体验。 (source: wiki/sources/descriptions/zinpod__Fireball.md)
- **性能分析与底层遥测**：内置精细的分析遥测（profiling telemetry）系统，方便研究人员和开发者监视运行性能和进行底层行为调试。 (source: wiki/sources/descriptions/zinpod__Fireball.md)
- **游戏保存与逆向工程**：作为 Xbox 游戏保存（game preservation）、控制台模拟（console emulation）和逆向工程（reverse engineering）的高效辅助工具。 (source: wiki/sources/descriptions/zinpod__Fireball.md)

## 相关链接

- 仓库地址：https://github.com/zinpod/Fireball

## 相关主题

[[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]] · [[concepts/xbox]] · [[concepts/compatibility-layer]]
