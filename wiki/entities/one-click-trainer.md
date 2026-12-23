---
title: One-click Trainer
kind: entity
topics: [game-hacking, game-engine]
sources:
  - wiki/sources/descriptions/Cheesedigg__one-click-trainer.md
updated: 2026-12-23
confidence: high
---

# One-click Trainer

One-click Trainer (Cheesedigg/one-click-trainer) 是一款引擎级别的开源 Windows 单机游戏修改器生成工具。该工具基于 Node.js、C++ 和 C# 构建，能够自动识别单机 PC 游戏的运行引擎，并将游戏中的生命值、金钱和速度等数值转化为可开关的作弊功能。 (source: wiki/sources/descriptions/Cheesedigg__one-click-trainer.md)

## 工作原理与特性

- **多引擎支持**：支持 Unity、Unreal Engine (虚幻引擎)、Godot 和 GameMaker 等多种主流游戏引擎。
- **自定义桥接与脚本注入**：通过向游戏进程注入自定义的原生桥接（custom native bridges）或直接在游戏进程内执行基于脚本的修改。
- **命令行界面**：提供命令行界面 (CLI)，用于快速构建和运行自定义修改器。
- **导入 Cheat Engine 表**：支持导入现有的 Cheat Engine 表（.CT 文件），从而复用已有的修改逻辑。
- **安全性检查**：内置反作弊与多人游戏检测。工具会自动进行安全检查，防止在开启反作弊保护的在线多人游戏上加载，从而规避在线封号风险。

该项目专为游戏安全研究人员、逆向工程师和游戏 MOD 开发者设计，可用于实验内存操纵、进程注入以及自动化游戏修改（automated game training）技术。 (source: wiki/sources/descriptions/Cheesedigg__one-click-trainer.md)

## Links

- Repo: https://github.com/Cheesedigg/one-click-trainer

## Related

[[overviews/game-hacking]] · [[concepts/game-tools]] · [[entities/zazam]] · [[entities/trainer-lab]]
