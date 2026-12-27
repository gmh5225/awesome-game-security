---
title: macos-cross-action
kind: entity
topics: [game-development]
sources:
  - wiki/sources/descriptions/ShintoKosei__macos-cross-action.md
updated: 2026-12-27
confidence: high
---

# macos-cross-action

[[macos-cross-action]] 是一个 GitHub Action 和本地命令行工具，旨在直接在 Linux 和 Windows 环境下对原生 macOS 应用程序和安装包（installers）进行交叉编译、符号剥离（strip）、签名（sign）、公证（notarize）以及打包（packaging）。该项目特别适用于在成本更低的非 macOS 持续集成（CI）环境中，为游戏、游戏引擎插件或原生应用程序建立完全自动化的 macOS 发布流水线。(source: wiki/sources/descriptions/ShintoKosei__macos-cross-action.md)

## 核心特性

- **纯净 SDK 提取（Clean-room SDK Extraction）：** 能够从非 macOS 环境中安全、干净地提取软件开发工具包。
- **签名与公证能力：** 驱动自 `rcodesign`，实现在 Linux/Windows 上的原生 macOS 应用程序代码签名和 Apple 官方公证。
- **自定义打包器：** 内置支持生成 Flat 格式安装包（.pkg）和磁盘映像（.dmg）。
- **独立二进制验证器：** 提供验证机制以确保生成的二进制文件符合 macOS 运行要求。
- **多语言及引擎支持：** 支持使用 Rust, Go, Kotlin, JVM 和 C/C++ 编写的应用程序，可用于构建跨平台的游戏可执行文件及游戏引擎插件（如 Unity、Unreal 插件等）。

## 应用场景

在游戏开发和逆向安全工具开发中，很多开发者或 CI 平台使用 Linux/Windows 作为主构建节点。通过 [[macos-cross-action]]，开发团队无需购买或租赁昂贵的 macOS 构建机/云服务器，即可在常规 CI 流水线中一键构建并分发经过 Apple 认证（签名与公证）的原生 macOS 客户端或插件，极大地优化了 [[game-ci]] 构建流程。

## 链接

- **GitHub 仓库:** [ShintoKosei/macos-cross-action](https://github.com/ShintoKosei/macos-cross-action)
