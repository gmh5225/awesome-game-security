---
title: Fable2Rewrite
kind: entity
topics: [reverse-engineering, graphics-api, emulation]
sources:
  - wiki/sources/descriptions/GaetanVigner__Fable2Rewrite.md
  - wiki/sources/README-categories.md
updated: 2026-12-22
confidence: medium
---

# Fable2Rewrite

**Fable2Rewrite** (GaetanVigner/Fable2Rewrite) 是 Xbox 360 游戏《神鬼寓言 2》(Fable II) 的原生 PC 移植和静态重编译项目。它将游戏原始的 PowerPC 可执行文件翻译成原生代码，从而可以直接在现代处理器上运行。（来源：wiki/sources/descriptions/GaetanVigner__Fable2Rewrite.md）

## 架构与核心功能

该项目基于 **ReXGlue** 软件开发工具包（SDK）和 **[[entities/any360 | Any360]]** 运行时构建，旨在通过原生 C++ 系统替代模拟器（emulator）的各个组件。其核心特性包括：
- **图形渲染器：** 基于 Vulkan 渲染图形。
- **音频解码：** 包含原生的音频解码器。
- **系统绑定：** 提供宿主（Host）级别的系统绑定，用于处理文件、线程和输入控制。（来源：wiki/sources/descriptions/GaetanVigner__Fable2Rewrite.md）

代码库主要使用 C++，并辅以 Python 和 PowerShell 辅助脚本。该项目为游戏逆向工程、主机到 PC 的静态重编译研究以及游戏数字化保存提供了一个参考和沙盒环境。（来源：wiki/sources/descriptions/GaetanVigner__Fable2Rewrite.md）

## 定位与应用

Fable2Rewrite 是继 [[entities/tdurewrite | TDURewrite]] 之后，又一个紧密集成 **[[entities/any360 | Any360]]** 运行时的具体游戏原生重编译项目。

在 README 的 **Xbox** 静态重编译聚类中，它与 [[entities/any360]]、[[entities/tdurewrite]]、[[ng2recomp]]、[[wwe12-pc]]、[[wwe-svr2009-recomp]]、[[nhl-legacy-remaster]] 以及 [[futari-recomp]] 等项目并列，代表了无须 JIT 开销、跳过传统模拟器（如 [[xenia]]）运行经典主机的最前沿尝试。（来源：wiki/sources/README-categories.md）

## 链接

- Repo: https://github.com/GaetanVigner/Fable2Rewrite

## 相关链接

[[entities/any360 | Any360]] · [[entities/tdurewrite]] · [[ng2recomp]] · [[wwe12-pc]] · [[wwe-svr2009-recomp]] · [[nhl-legacy-remaster]] · [[futari-recomp]] · [[xenia]] · [[concepts/xbox]] · [[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]
