---
title: CrackdownRewrite
kind: entity
topics: [reverse-engineering, graphics-api, emulation]
sources:
  - wiki/sources/descriptions/GaetanVigner__CrackdownRewrite.md
  - wiki/sources/README-categories.md
updated: 2026-12-25
confidence: medium
---

# CrackdownRewrite

**CrackdownRewrite** (GaetanVigner/CrackdownRewrite) 是 Xbox 360 游戏《除暴战警》(Crackdown, 2007) 的原生 PC 移植和静态重编译（static recompilation）项目。该项目将游戏原始的 PowerPC (PPC) 可执行文件直接重编译为适用于 Windows 和 Linux 的宿主原生机器码，绕过了传统的全系统模拟器运行方式。（来源：wiki/sources/descriptions/GaetanVigner__CrackdownRewrite.md）

## 架构与核心功能

该项目采用 C++ 编写，并紧密结合 **[[entities/any360 | Any360]]** 运行时框架进行开发。其核心技术与特性包括：
- **静态重编译：** 静态编译 Xbox 360 的 PowerPC 代码至 x86-64 原生机器码，消除 JIT 开销，实现原生级别的执行效率。（来源：wiki/sources/descriptions/GaetanVigner__CrackdownRewrite.md）
- **Any360 运行时与 Vulkan：** 基于 [[entities/any360 | Any360]] 运行时，使用高性能 **Vulkan** 图形渲染器替代原生的图形子系统。（来源：wiki/sources/descriptions/GaetanVigner__CrackdownRewrite.md）
- **现代 PC 专属增强特性：** 提供对超宽屏分辨率（ultrawide resolution）的原生支持、原生键盘和鼠标控制支持，以及离线成就系统。（来源：wiki/sources/descriptions/GaetanVigner__CrackdownRewrite.md）

作为一个第七代游戏主机的静态重编译实例，CrackdownRewrite 不仅极大地提升了游戏的运行性能，也为游戏数字化保存、经典游戏逆向工程和跨平台移植研究提供了一个极其宝贵的参考范例。（来源：wiki/sources/descriptions/GaetanVigner__CrackdownRewrite.md）

## 定位与应用

在 README 的 **Xbox** 静态重编译聚类中，CrackdownRewrite 与同为 GaetanVigner 开发的 [[entities/any360 | Any360]] 运行时、[[entities/fable2rewrite | Fable2Rewrite]]（《神鬼寓言 2》重编译）和 [[entities/tdurewrite | TDURewrite]]（《无限试驾》重编译）项目并列。这些项目共同代表了利用静态翻译和 HLE 替换技术将 Xbox 360 独占游戏完美移植至现代 PC 平台的最新技术探索，与依靠 [[xenia]] 等模拟器进行动态模拟的方案形成了鲜明对比。（来源：wiki/sources/README-categories.md）

## 链接

- Repo: https://github.com/GaetanVigner/CrackdownRewrite

## 相关链接

[[entities/any360 | Any360]] · [[entities/fable2rewrite | Fable2Rewrite]] · [[entities/tdurewrite | TDURewrite]] · [[ng2recomp]] · [[wwe12-pc]] · [[wwe-svr2009-recomp]] · [[nhl-legacy-remaster]] · [[futari-recomp]] · [[xenia]] · [[concepts/xbox]] · [[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]
