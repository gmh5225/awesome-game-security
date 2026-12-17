---
title: x64 Game Hacking Field Guide
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/strimpel1__x64-game-hacking-guide.md
updated: 2026-12-17
confidence: high
---

# x64 Game Hacking Field Guide

x64 Game Hacking Field Guide (`strimpel1/x64-game-hacking-guide`) 是一款开源的、结构化的 64 位游戏安全与修改教学指南。该系列教程包含多达 106 课（或 48 个实用章节），系统化地传授现代 64 位游戏中逆向工程、内存编辑和工具开发的基础知识与实战技巧。 (source: wiki/sources/descriptions/strimpel1__x64-game-hacking-guide.md)

本指南针对安全研究人员、游戏开发者以及逆向工程爱好者设计，内容涵盖：
*   **基础概念与汇编语言**：深入浅出地讲解 x64 汇编语言，建立坚实的底层二进制分析基础。
*   **常用工具与工作流**：详尽展示如何使用 [[entities/x64dbg | x64dbg]] 进行动态调试、利用 [[entities/cheat-engine | Cheat Engine]] 寻找关键内存地址及分析指针基址。
*   **自定义工具开发**：一步步教导学员编写自定义的内存修改器、DLL 注入器（DLL Injector）和特征码扫描器（Pattern Scanner）。
*   **高级逆向与功能实现**：演示如何绕过动态内存分配、分析网络数据包，并使用 C++ 和汇编语言实现透视（Wallhacks）、ESP 和自瞄（Aimbots）等核心游戏修改功能。

该项目作为二进制插桩和游戏安全分析的综合教育资源，为读者提供了从零基础到进阶实战的完整学习路径。

## Links

- Repo: https://github.com/strimpel1/x64-game-hacking-guide

## Related

[[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[entities/x64dbg]] · [[entities/cheat-engine]]
