---
title: MultiPlatform
kind: entity
topics: [mobile-security, emulation]
sources:
  - wiki/sources/descriptions/fayzullayev1s__multiplatform.md
updated: 2026-12-14
confidence: high
---

# MultiPlatform

**MultiPlatform** 是一个运行于 macOS 平台的原生 Android 模拟器管理器与图形前端。该应用主要使用 Swift 语言编写，旨在简化谷歌官方 Android 模拟器工具链的部署与多实例管理流程。它支持自动化拉取并安装所需的 Android SDK、JRE 及模拟器组件，并提供对虚拟设备（AVD）进行克隆、高级配置及删除的无缝交互界面 (source: wiki/sources/descriptions/fayzullayev1s__multiplatform.md)。

## 核心特性与安全研究应用

作为移动安全分析与逆向工程的辅助工具，MultiPlatform 提供了两项关键的底层自动化能力：
1. **自动化 Magisk Root 注入**：内置集成 `rootAVD` 工具，能够全自动为 Android 虚拟设备刷入 Magisk 框架以获取超级用户（Superuser）权限。该工具还支持通过自动驱动客户机（Guest）UI 交互，实现对提权申请的无人值守授权。
2. **动态 GSI（通用系统镜像）闪存与补丁**：支持将 LineageOS、Samsung One UI、Xiaomi HyperOS 等 Generic System Image 刷入模拟器。其实现原理是通过在模拟器系统镜像中动态调整（Resize）和修补（Patch）逻辑分区，无需复杂的真机环境即可快速搭建特定的定制 ROM 分析沙盒。

这些特性为安全研究人员、移动端反作弊（Anti-Cheat）评测、游戏逆向分析（如动态调试、内存 Dumping）以及自定义 ROM 安全性探查提供了一个高效、可控且开箱即用的 macOS 模拟器工作站。

## 链接

- Repo: https://github.com/fayzullayev1s/multiplatform

## 相关

[[overviews/mobile-security]] · [[overviews/emulation]] · [[root-module-baseline]] · [[android-root-playbook]] · [[fortnite-linux-vm-m1]]
