---
title: Giants RT
kind: entity
topics: [reverse-engineering, graphics-api, emulation]
sources:
  - wiki/sources/descriptions/axtrough__giants-rt.md
updated: 2026-12-24
confidence: high
---

# Giants RT

**Giants RT** (axtrough/giants-rt) 是 Xbox 360 平台游戏《Skylanders: Giants》（《力量之门：巨人》）的一个非官方、原生 PC 移植及静态重编译项目。该项目主要使用 C++ 编写，通过静态二进制重编译、图形现代化和逆向工程技术，为经典主机游戏注入全新活力。（来源：wiki/sources/descriptions/axtrough__giants-rt.md）

## 核心特性

- **静态重编译：** 项目利用了 **ReXGlue** 静态重编译框架，将原本运行在 Xbox 360 (PowerPC) 平台上的二进制机器码静态转换为可在 PC 上执行的原生代码，极大地消除了传统动态模拟（JIT/HLE）带来的性能开销。（来源：wiki/sources/descriptions/axtrough__giants-rt.md）
- **实时光线追踪渲染：** Giants RT 用一个全新的、自定义的 **Direct3D 12** 渲染器完全替代了游戏原本的过时渲染系统。该渲染器支持全实时光线追踪，包括追踪太阳阴影（traced sun shadows）、环境天空照明（ambient sky illumination）以及间接光照/弹射光（bounced light）。（来源：wiki/sources/descriptions/axtrough__giants-rt.md）
- **现代化超分辨率支持：** 完美集成并适配了现代硬件级上采样/超分辨率技术，包括 **NVIDIA DLSS** 和 **AMD FSR**，在开启高负载光线追踪时依然能提供出色的帧率和流畅度。（来源：wiki/sources/descriptions/axtrough__giants-rt.md）
- **虚拟力量之门（Portal of Power）：** 《Skylanders》系列的核心玩法依赖于实体玩具外设。Giants RT 提供了一个虚拟的 **Portal of Power**，支持对各种角色玩偶（Figure）进行虚拟模拟，使玩家无需连接昂贵的实体外设即可游玩完整内容。（来源：wiki/sources/descriptions/axtrough__giants-rt.md）

## 技术意义

Giants RT 为经典游戏保存（Game Preservation）、静态二进制翻译（static binary translation）、旧平台资产迁移及图形管线改造提供了一个高水平的实战范例。它与 [[entities/any360 | Any360]] 框架支持下的其他项目（如 [[entities/fable2rewrite | Fable2Rewrite]]、[[entities/tdurewrite | TDURewrite]] 以及 [[entities/ghwor-ultimate-edition | GHWoR: Ultimate Edition]]）类似，代表了当代游戏逆向工程在静态重编译领域的最新进展。（来源：wiki/sources/descriptions/axtrough__giants-rt.md）

## 链接

- Repo: https://github.com/axtrough/giants-rt

## 相关链接

[[entities/any360]] · [[entities/tdurewrite]] · [[entities/fable2rewrite]] · [[entities/ghwor-ultimate-edition]] · [[concepts/xbox]] · [[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]
