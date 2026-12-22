---
title: VAC-PRO
kind: entity
topics: [anti-cheat, game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/linn0x__vac-pro.md
updated: 2026-12-22
confidence: high
---

# VAC-PRO

**VAC-PRO** (linn0x/vac-pro) 是一个离线 Counter-Strike 2 (CS2) 演示（.dem）回放分流与枪法力学分析工具包，旨在通过分析演示文件遥测数据来识别玩家异常和潜在的作弊行为。(source: wiki/sources/descriptions/linn0x__vac-pro.md)

## 主要特性

- **三维射线胶囊体几何分析 (3D Ray-Capsule Geometry)**：利用 Source 2 引擎的 3D 射线胶囊体几何体来检测玩家的射击视线、碰撞和可见性判定，帮助识别透视 (wallhacks) 和自瞄 (aimbots) 行为。(source: wiki/sources/descriptions/linn0x__vac-pro.md)
- **子滴答 USB HID 鼠标步进网格校验 (Sub-tick USB Mouse Step-Grid Verification)**：通过分析子滴答（sub-tick）USB 鼠标步进网络日志，检测非自然的鼠标运动微操作，从而识别机械性的自瞄修正或外部硬件输入。(source: wiki/sources/descriptions/linn0x__vac-pro.md)
- **深度学习模型集成**：利用预训练的深度学习模型（如 Syte-80M 和 AntiCheatPT_256），对玩家的动作序列、鼠标轨迹等进行复杂的分类与异常检测。(source: wiki/sources/descriptions/linn0x__vac-pro.md)
- **多维度分流通道**：拥有八个独立且正交的检测通道，可对自瞄、透视、后坐力宏、连跳脚本以及硬件 Snap-Tap 机制等进行综合行为分析。(source: wiki/sources/descriptions/linn0x__vac-pro.md)
- **可视化仪表板**：提供命令行界面 (CLI) 以及基于 Gradio 的交互式 Web 仪表板，使演示回放的遥测分析工作流程更加直观。(source: wiki/sources/descriptions/linn0x__vac-pro.md)

## 主要用途

该工具主要面向游戏安全研究、反作弊开发、以及竞技比赛的离线回放分流，有助于安全人员和裁判快速筛选并优先人工审核疑似作弊的游戏回放。(source: wiki/sources/descriptions/linn0x__vac-pro.md)

## 相关链接

- 仓库地址：https://github.com/linn0x/vac-pro

## 相关主题

[[concepts/ai-aimbot-detection]] · [[concepts/input-provenance]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]
