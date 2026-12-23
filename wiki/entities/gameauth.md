---
title: GameAuth
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/altairflyy__GameAuth.md
updated: 2026-12-23
confidence: high
---

# GameAuth

**GameAuth** (altairflyy) 是一个用 Rust 编写的轻量级原生 Windows 运行时，旨在消除或大幅减少运行游戏时第三方重型游戏启动器（如 Epic Games Launcher、Ubisoft Connect 和 Battle.net）带来的系统资源消耗。该运行时通过针对性的启动器优化策略，在保留官方正版授权、多人联机匹配、云存档和反作弊完整性的前提下，实现了极高的性能优化。(source: wiki/sources/descriptions/altairflyy__GameAuth.md)

## 核心技术与架构

GameAuth 在不绕过官方数字版权管理（DRM）或反作弊服务的前提下，通过以下优化技术实现了性能提升：

- **子进程修剪 (Subprocess Pruning)：** 在游戏启动后，自动识别并终止无用的 Chromium 嵌入式框架 (CEF) 和 WebView2 前端子进程，从而回收大量的系统内存与 CPU 资源。
- **协议挂钩 (Protocol Hooking)：** 实现针对每个用户的自定义协议挂钩，拦截启动器特定的协议调用，并将其安全重定向至轻量级的无头运行时。
- **安全凭据存储 (Secure Credential Storage)：** 采用 Windows 数据保护 API (DPAPI) 安全地加密和解密存储用户的官方登录凭证。
- **保留正版功能：** 保持 Steam 深度集成、多人游戏匹配、云存储及反作弊系统（如 Easy Anti-Cheat (EAC) 和 BattlEye (BE)）的正常运行。

## 适用场景

- **性能优化：** 解决由重型启动器 Web 前端子进程导致的后台 CPU 抖动、内存占用高以及游戏内微小卡顿问题。
- **游戏安全与逆向研究：** 协助研究人员在干净、无干扰的无头环境下直接分析游戏主进程及其与反作弊组件/Steam 服务的交互过程。

## 相关链接

- GitHub 仓库: https://github.com/altairflyy/GameAuth

## 相关概念

[[overviews/anti-cheat]] · [[overviews/game-hacking]] · [[overviews/emulation]] · [[fuck-ace]] · [[acethrottle]] · [[easyanticheat-nosystemd]] · [[eac-flake]]
