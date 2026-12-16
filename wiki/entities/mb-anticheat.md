---
title: mb-anticheat
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/lostluben__mb_anticheat.md
updated: 2026-12-16
confidence: high
---

# mb-anticheat

`mb-anticheat` 是一个专为 Garry's Mod 游戏服务器设计的高性能开源反作弊系统，主要采用 Lua 语言编写。该系统结合了强大的服务端行为校验与客户端辅助取证功能，旨在为社区服务器管理员提供灵活且具有高对抗性的反作弊解决方案。 (source: wiki/sources/descriptions/lostluben__mb_anticheat.md)

## 双端核心架构

`mb-anticheat` 采用服务端和客户端深度协同的双端设计架构：
*   **服务端权威校验**：执行高优先级的行为分析逻辑，例如实时进行玩家自瞄（aim）和移动行为（movement）检查。
*   **客户端证据收集**：客户端代码常驻运行，负责持续收集运行期特征、状态报告并向服务端传送潜在违规证据。

## 封禁绕过与备用账号检测

为了对抗通过切换账号规避封禁的行为，该系统集成了多重身份校验与指纹追踪机制：
*   **设备指纹追踪**：生成独特的物理硬件及运行特征指纹，从根本上标记被惩罚用户。
*   **Steam 家庭共享检测**：智能分析账号关联关系，自动识别并拦截试图利用家庭共享漏洞入场的备用小号。
*   **公开资料分析**：通过提取和校验公开 Steam 个人资料信息，辅助多维度评估玩家信誉及账号历史。

## 管理面板与管理取证工具

该系统内置了丰富且交互式的游戏内管理控制台，为服务器管理人员提供了实时的取证与处置手段：
*   **即时屏幕截图**：管理员可触发指令，自动捕获目标玩家的客户端游戏画面以分析透视等视觉作弊。
*   **文件系统浏览**：允许远程审计客户端指定的敏感配置文件和加载目录。
*   **惩罚预设管理**：提供高度可定制的惩罚配置，包括禁言、踢出、本地封禁及全局规则同步。

## 参见

*   [[overviews/anti-cheat|Anti-Cheat Overview]]
*   [[concepts/detector-operations|Detector Operations]]
*   [[concepts/anti-screenshot-capture|Anti-Screenshot Capture]]
