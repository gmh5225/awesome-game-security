---
title: Zazam
kind: entity
topics: [game-hacking, game-engine]
sources:
  - wiki/sources/descriptions/Tinkes-Productions__Zazam.md
updated: 2026-12-16
confidence: high
---

# Zazam

Zazam (Tinkes-Productions/Zazam) 是一款开源、一键式游戏修改器（Game Trainer）和内存修改工具，专为单机及合作（co-op）PC 游戏设计。该应用主要使用 Rust 语言开发，并基于 Tauri 构建用户界面。它利用 C# 载荷直接与游戏环境进行交互。 (source: wiki/sources/descriptions/Tinkes-Productions__Zazam.md)

Zazam 能够自动检测在各大主流游戏平台（如 Steam、Epic 等）上安装的游戏，加载预先配置好的 JSON 格式修改器配置文件。对于 Unity 引擎开发的游戏，它通过注入 [[bepinex]] 插件来进行修改；对于其他引擎开发的游戏，则采用外部内存读写（External Memory Editing）的方式。用户只需一键或通过快捷键即可切换如无限生命、数值调整等修改功能，亦可利用其内置的数值搜索引擎实时查找和修改自定义内存数值。

该项目专为休闲娱乐和单机/合作模式设计，不会在具有在线竞技性或受反作弊系统保护的游戏中运行，具有防滥用检测限制。

## Links

- Repo: https://github.com/Tinkes-Productions/Zazam

## Related

[[overviews/game-hacking]] · [[concepts/game-tools]] · [[bepinex]] · [[concepts/il2cpp]]
