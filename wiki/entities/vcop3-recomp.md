---
title: Virtua Cop 3 Recompiled
kind: entity
topics: [reverse-engineering, emulation, graphics-api]
sources:
  - wiki/sources/descriptions/KG2G__vcop3-recomp.md
updated: 2026-12-23
confidence: high
---

# vcop3-recomp

这是一个用于将 Sega Chihiro 街机游戏《Virtua Cop 3》静态重编译（Static Recompilation）为原生 x86-64 代码的开源项目。该项目使用 C++ 编写，包含静态重编译器以及模拟各种街机硬件组件（如 NV2A GPU、APU 和 JVS I/O 接口板）的运行时环境。(source: wiki/sources/descriptions/KG2G__vcop3-recomp.md)

## 技术架构与堆栈

- **静态重编译器 (Static Recompiler):** 负责将运行于 Sega Chihiro (基于 Xbox 架构) 的源程序翻译为原生现代 PC 架构 (x86-64) 的机器代码。(source: wiki/sources/descriptions/KG2G__vcop3-recomp.md)
- **硬件高位模拟 (Hardware Emulation):** 提供运行时环境，对 Sega Chihiro 街机的核心硬件进行模拟，包括 NV2A 显卡 (GPU)、音频处理器 (APU) 以及街机专用的 JVS (Japan Amusement Receiver Standard) I/O 板。(source: wiki/sources/descriptions/KG2G__vcop3-recomp.md)
- **现代渲染 API:** 底层图形使用 OpenGL 4.5 与 Vulkan 1.3，以确保游戏可以在主流 PC 显卡上获得极高的渲染表现与原生的运行速度。(source: wiki/sources/descriptions/KG2G__vcop3-recomp.md)
- **底层整合与启动器:** 使用 SDL3 进行跨平台输入监听与窗口生命周期管理，并结合 Dear ImGui 构建直观、现代的用户启动器界面 (Launcher UI)。(source: wiki/sources/descriptions/KG2G__vcop3-recomp.md)

## 意义与价值

作为一个极佳的逆向工程和平台模拟研究用例，本项目大大推进了经典街机游戏的保护工作 (Game Preservation)。研究人员和玩家现在可以直接在 Windows 或 Linux 上以原生性能体验游戏，无需经过耗费大量硬件资源的传统系统级整机模拟。(source: wiki/sources/descriptions/KG2G__vcop3-recomp.md)

## 链接

- GitHub 仓库: https://github.com/KG2G/vcop3-recomp

## 相关页面

[[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]] · [[concepts/xbox]]
