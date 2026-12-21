---
title: x3d
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/hohohoh228__x3d.md
updated: 2026-12-21
confidence: high
---

# x3d

[[x3d]] 是一个用 C++ 编写的跨平台 Counter-Strike 2 (CS2) 辅助菜单与注入器，同时支持 Windows 和 Linux 系统。它常被安全研究人员和逆向工程爱好者作为跨平台内存读写、游戏辅助开发及偏移量自动化更新的实用参考实现。(source: wiki/sources/descriptions/hohohoh228__x3d.md)

## 核心功能与技术实现

1. **跨平台图形界面 (UI)**:
   - **Linux**: 采用 GTK3 构建具有终端风格的图形用户界面。
   - **Windows**: 采用 Win32 GDI 构建相同的终端风格界面。

2. **内存访问与注入技术**:
   - **Windows**: 支持 DLL 注入机制 (DLL Injection)。
   - **Linux**: 通过直接内存读取与写入 (Direct Memory Reading and Writing) 实现进程外 (Out-of-Process) 的辅助功能。

3. **自动化偏移更新 (Offsets Updater)**:
   - 整合了公开的 [[cs2-dumper]] 工具，实现了针对 Counter-Strike 2 每次游戏补丁更新后的内存偏移量 (offsets) 自动获取与热更新，减少了因游戏更新导致辅助失效的手动维护工作。

4. **二进制自更新 (Self-Updating)**:
   - 集成了基于 GitHub 的二进制文件自动检测与自我更新功能。

## 安全与逆向研究价值

该项目提供了干净、模块化的跨平台 C++ 内存操作示例，展示了如何在不依赖复杂第三方 UI 库的前提下，使用系统原生 API (Win32 GDI / GTK3) 渲染非侵入式的终端风格菜单。其自动化偏移量更新设计也是逆向工程中实现长期免维护辅助工具的经典范例。

## 关联项目
- [[cs2-dumper]] — 用于自动提取和导出 CS2 最新偏移量的工具
