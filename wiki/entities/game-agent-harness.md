---
title: Game Agent Harness
kind: entity
topics: [game-development, anti-cheat]
sources:
  - wiki/sources/descriptions/bluenight258__game-agent-harness.md
updated: 2026-12-12
confidence: high
---

# Game Agent Harness

**Game Agent Harness** (bluenight258/game-agent-harness) 是一个专为游戏 AI Agent（智能体）设计的跨引擎安全执行沙箱、运行屏障（Guardrail）与评估平台，同时支持 Unreal Engine 5 和 Godot 4。该项目主要基于 Python 开发，旨在提供一个受控、安全的环境，用于运行游戏 AI、进行防作弊（Anti-Cheat）研究以及实施游戏安全测试。(source: wiki/sources/descriptions/bluenight258__game-agent-harness.md)

## 核心功能与技术特性

*   **五层安全防护屏障 (Five-Layer Safety Guardrails)**：内置强大的多级安全检测与沙箱约束，确保 AI Agent 在执行动作、操作系统调用或外部交互时不会越权或造成系统崩溃。
*   **硬件资源限制与熔断器**：
    *   **硬件预算门控 (Hardware Budget Gating)**：限制 AI 进程的 CPU/GPU 和内存开销，防止由于资源耗尽引发宿主机崩溃。
    *   **断路器 (Circuit Breakers)**：当 Agent 执行动作异常、频繁报错或表现异常时触发熔断，保障整个运行环境的稳定性。
*   **主线程串行分发器 (Main-Thread Serial Dispatcher)**：专门设计了串行任务分发器，在游戏引擎的主线程上按顺序调度和执行 Agent 动作，从根本上杜绝了多线程并发导致的游戏执行崩溃。
*   **统一跨引擎场景中间表示 (Unified Cross-Engine Scene IR)**：
    *   **无损坐标系转换**：提供统一的场景 IR（Intermediate Representation），能够对 Unreal Engine 5 和 Godot 4 的不同物理与空间坐标系进行无损且精确的自动转换。
*   **通信与模态优化**：
    *   **读后回显压缩 (Write-After-Readback Compression)**：优化 Agent 与游戏环境之间的数据通信频率和体积。
    *   **视觉附件降采样 (Vision Attachment Downsizing)**：对 Agent 的多模态视觉输入进行动态压缩和降采样，从而显著降低 LLM（大语言模型）通信带宽和 Token 延迟。

## 安全与防作弊应用

在游戏安全与防作弊（Anti-Cheat）领域，[[game-agent-harness]] 是一个非常重要的自动化漏洞发掘与对抗平台：
1.  **AI 作弊/外挂安全性评估**：安全研究人员可以在具备五层防线的受控沙盒中，安全地测试和评估基于 AI 视觉或内存的 AI 游戏外挂/智能体的侵入性行为。
2.  **服务器端验证测试**：可通过该平台模拟大量非合规的 Agent 输入，用于测试游戏服务器端（Server-side）移动与战斗校验逻辑的鲁棒性，检测对非常规操作的防范能力。
3.  **防作弊对抗分析**：研究各种防作弊方案（如输入检测、频率控制、行为建模等）在面对具备完备安全防护的 AI 智能体时的实际捕获率。

有关 AI 辅助检测和游戏环境测试，请参阅 [[concepts/ai]]、[[concepts/game-testing]] 以及 [[overviews/game-engine]]。

## Links

- Repo: https://github.com/bluenight258/game-agent-harness

## Related

[[overviews/game-engine]] · [[concepts/ai]] · [[concepts/game-testing]] · [[game-develop-autopilot]] · [[godot-mcp]] · [[phontrol]]
