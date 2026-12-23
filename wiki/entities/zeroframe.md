---
title: ZeroFrame
kind: entity
topics: [game-development, graphics-api]
sources:
  - wiki/sources/descriptions/fpgames__zeroframe.md
updated: 2026-12-23
confidence: high
---

# ZeroFrame

**ZeroFrame** (fpgames/zeroframe) 是一个采用 Rust 开发的超快速、无尘室（clean-room）桌面与黑盒游戏测试引擎，支持在 macOS 和 Windows 平台上实现毫秒级的抓帧与硬件级输入模拟。它旨在帮助游戏工作室、QA 工程师和 AI Agent 执行高性能、自动化的游戏试玩与黑盒质量保障测试，且不依赖任何操作系统辅助功能（Accessibility API）或游戏 SDK。 (source: wiki/sources/descriptions/fpgames__zeroframe.md)

## 核心特性与技术实现

*   **毫秒级高速流式抓帧 (Sub-millisecond Frame Capture)**：
    *   **macOS 平台**：通过 `ScreenCaptureKit` API（使用 ObjC 桥接 `SCStream`）维持持久的流式捕获，在 120 FPS 采集间隔下，温热状态单帧抓取、亮网格下采样（Luma Grid）与 JPEG 编码时间低于 5ms。 (source: wiki/sources/descriptions/fpgames__zeroframe.md)
    *   **Windows 平台**：通过 `Windows.Graphics.Capture` (WGC) API 建立持久的捕获流。它利用 Direct3D11 自由线程帧池（CreateFreeThreaded）进行 D3D11 暂存 readback，在被保护内容或 GDI 下能无缝回退至 GDI `BitBlt` 抓取。同时，利用 `WDA_EXCLUDEFROMCAPTURE` 排除自身测试控制窗口以避免递归画面，并支持 `PerMonitorAwareV2` 屏幕分辨率感知。 (source: wiki/sources/descriptions/fpgames__zeroframe.md)
*   **硬件级输入模拟 (Hardware-level Input Injection)**：
    *   **Windows 平台**：使用 `SendInput` API 发送 `KEYEVENTF_SCANCODE` 格式的扫描码，兼容 Unity、Unreal Engine 等采用 DirectInput 的现代化游戏引擎；使用 `MOUSEEVENTF_MOVE` 模拟 3D 相机的相对鼠标移动，并打上特定的 `dwExtraInfo` 标记以标识测试输入起源。 (source: wiki/sources/descriptions/fpgames__zeroframe.md)
    *   **macOS 平台**：基于 `CGEvent` 进行输入模拟，并在 `CGWarpMouseCursorPosition` 周围将局部事件抑制间隔 (`CGEventSourceSetLocalEventsSuppressionInterval`) 强制设为 `0.0`，彻底消除了 macOS 系统默认的 250ms 后置抑制延迟。鼠标移动内置了基于临界阻尼弹簧（critically damped spring）的平滑缓动算法。 (source: wiki/sources/descriptions/fpgames__zeroframe.md)
*   **YAML 驱动的黑盒 QA 测试套件 (YAML-driven QA Test Suite)**：
    *   提供 `zeroframe suite` 命令行测试套件运行程序，支持配置 `before_each` 钩子、混合 DSL 与 AI 测试用例，以及断言校验和用例失败重试。 (source: wiki/sources/descriptions/fpgames__zeroframe.md)
    *   内置自动**崩溃检测**（通过 PID 存活检查）与游戏画面**冻结/冻帧检测**。
    *   自动统计大模型的 **Token 使用量 (TokenUsage)**（包括文本、视觉输入与输出 Token 流量），支持导出 CI 友好的 JUnit XML。
    *   可生成单文件可视化 HTML 时间线报告（内置 Base64 编码的测试关键帧与 Token 使用率 KPI 数据），便于在 CI 流程中复盘测试链路。 (source: wiki/sources/descriptions/fpgames__zeroframe.md)
*   **流式动作 DSL 与原生实时多模态通道 (Streaming Action DSL & Realtime Channels)**：
    *   内置零延迟动作 DSL 解析器 (`zeroframe-dsl`)，支持在大模型边流式输出的同时逐行实时执行动作，并通过 `WaitBudget` 预算机制自动抵扣网络往返时间（RTT）消耗。 (source: wiki/sources/descriptions/fpgames__zeroframe.md)
    *   支持 `WaitBudget` 与 `wait_change` / `wait_stable` 屏幕自适应沉降判定。
    *   提供原生实时多模态 WebSocket 兼容模块 (`zeroframe-realtime`)，可直连 **OpenAI Realtime**、**Gemini Live**、**豆包 Seed-Realtime** 以及**阿里 Qwen-Omni-Realtime**，直接与实时音频/视觉大模型流连接，实现游戏控制的极速实时反馈。 (source: wiki/sources/descriptions/fpgames__zeroframe.md)
*   **MCP 协议支持与 Agent 集成 (Model Context Protocol Integration)**：
    *   内置高性能 MCP 服务（通过 `zeroframe mcp` 支持标准 I/O 或 HTTP 承载的 Bearer Token 流），提供 12 个核心工具（例如 `desktop_observe`, `desktop_act`, `desktop_inspect`, `desktop_suite`）。 (source: wiki/sources/descriptions/fpgames__zeroframe.md)
    *   可直接无缝接入 Claude Code、Cursor、Codex、Windsurf、OpenClaw 等各种主流 Agent 开发辅助平台，使外部 AI 能够自主观察、操作被测桌面与游戏。 (source: wiki/sources/descriptions/fpgames__zeroframe.md)

## 安全与游戏开发/测试应用

在游戏安全和逆向工程领域，[[zeroframe]] 为自动化黑盒分析与安全测试提供了高性能的外部操作基座（testbed）。与依赖内存注入或 DLL 挂钩（Hooking）的白盒测试方案不同，[[zeroframe]] 运行在游戏进程外部，基于纯黑盒的视觉帧抓取与硬件输入模拟操作游戏。

对于防作弊系统（Anti-Cheat）的研发与评估，[[zeroframe]] 可以作为典型的“AI 视觉外挂 / 自动化脚本”模拟器，用于在受控沙盒环境中测试防作弊系统对各种用户态抓取通道（如 WGC, ScreenCaptureKit）和输入模拟 API 的感知与封禁效能，亦可配合 [[concepts/ai-aimbot-detection | AI 瞄准检测]] 进行多模态行为学指纹的特征提取研究。

欲了解更多关于游戏自动化测试以及图像/渲染安全的背景，请参阅 [[concepts/game-testing]] 与 [[concepts/frame-observation-boundary]]。

## Links

- Repo: https://github.com/fpgames/zeroframe

## Related

[[concepts/game-testing]] · [[concepts/frame-observation-boundary]] · [[overviews/game-development]] · [[entities/phontrol]] · [[game-agent-harness]]
