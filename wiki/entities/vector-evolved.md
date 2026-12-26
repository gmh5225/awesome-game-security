---
title: Vector Evolved
kind: entity
topics: [reverse-engineering, graphics-api, emulation]
sources:
  - wiki/sources/descriptions/rauwman__vector-evolved.md
updated: 2026-12-26
confidence: high
---

# Vector Evolved

**Vector Evolved** (rauwman/vector-evolved) 是 Xbox 360 游戏《Geometry Wars: Retro Evolved 2》的一个非官方原生 PC/Linux 移植及静态重编译项目。该项目使用 **ReXGlue SDK**，在玩家的计算机上静态重编译游戏的原始可执行文件，并提供自定义的 Vulkan 和 Direct3D 12 渲染器，从而完全绕过了传统的控制台模拟。（来源：wiki/sources/descriptions/rauwman__vector-evolved.md）

## 核心特性

- **静态重编译：** 利用 **ReXGlue SDK**，在玩家的本地计算机上将原始的 Xbox 360 可执行文件静态翻译和重编译为现代 PC 原生二进制代码，极大地消除了传统模拟器带来的 CPU 开销。（来源：wiki/sources/descriptions/rauwman__vector-evolved.md）
- **自定义渲染器：** 内置全新的自定义 **Vulkan** 和 **Direct3D 12** 渲染器，绕过了传统的 HLE/LLE 游戏机模拟，提供极高的运行效率和流畅度。（来源：wiki/sources/descriptions/rauwman__vector-evolved.md）
- **现代化增强：** 引入了对高帧率（High Frame Rate）、超宽屏比例（Ultra-Wide Aspect Ratios）以及高动态范围（HDR）渲染的原生支持。（来源：wiki/sources/descriptions/rauwman__vector-evolved.md）
- **社交与竞技功能：** 集成了全球排行榜（Global Leaderboard）与好友系统，并支持录像分享（Replay Sharing）和控制器震动。（来源：wiki/sources/descriptions/rauwman__vector-evolved.md）

## 技术意义与游戏保存

Vector Evolved 作为静态游戏重编译与保存（Game Preservation）领域的杰出范例，向逆向工程研究人员和复古游戏爱好者展示了如何在现代硬件上以极高性能、原生方式运行经典的主机游戏。它在 ReXGlue 静态重编译生态中与 [[entities/any360 | Any360]] 框架驱动的项目（如 [[entities/fable2rewrite | Fable2Rewrite]]、[[entities/tdurewrite | TDURewrite]]、[[entities/giants-rt | Giants RT]] 以及 [[entities/ghwor-ultimate-edition | GHWoR: Ultimate Edition]]）处于相同地位，体现了现代二进制翻译技术的强大实力。（来源：wiki/sources/descriptions/rauwman__vector-evolved.md）

## 链接

- Repo: https://github.com/rauwman/vector-evolved

## 相关链接

[[entities/any360]] · [[entities/tdurewrite]] · [[entities/fable2rewrite]] · [[entities/giants-rt]] · [[entities/ghwor-ultimate-edition]] · [[concepts/xbox]] · [[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]
