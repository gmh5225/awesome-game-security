---
title: ZeroHookHUD
kind: entity
topics: [graphics-api, game-hacking, anti-cheat]
sources:
  - wiki/sources/descriptions/Flann3l__ZeroHookHUD.md
updated: 2026-12-23
confidence: high
---

# ZeroHookHUD

**ZeroHookHUD** (`Flann3l/ZeroHookHUD`) 是一个适用于 Windows 的防反作弊安全、零注入（zero-injection）帧率（FPS）计数器与仅报警（alert-only）硬件看门狗监视叠加层（watchdog overlay）。(source: wiki/sources/descriptions/Flann3l__ZeroHookHUD.md) 该工具专为需要零占用、不与严格的内核级反作弊系统产生冲突的玩家和安全研究人员设计，用于实时显示游戏性能与硬件健康指标。(source: wiki/sources/descriptions/Flann3l__ZeroHookHUD.md)

## 核心架构与防检测机制

传统的游戏帧率监视器或性能叠加层（如 RivaTuner Statistics Server、Discord 叠加层等）通常需要向游戏进程注入动态链接库（DLL），或者挂钩（hooking）图形 API 的 Present/EndScene 方法。这些操作会触碰反作弊系统的高危检测面（参见 [[concepts/present-hook | Present Hook]]）。

ZeroHookHUD 采用了一种完全不同的零注入、无挂钩方案：
- **ETW 性能捕获：** 利用 Windows 内核级别的事件跟踪机制（Event Tracing for Windows, ETW）来跨多种图形 API（如 DirectX, Vulkan 等）测量游戏帧率，不需要向游戏进程注入任何 DLL，也无需挂钩游戏渲染流程。(source: wiki/sources/descriptions/Flann3l__ZeroHookHUD.md)
- **非侵入式叠加窗口：** 渲染一个半透明的非侵入式磨砂玻璃效果 heads-up 窗口（HUD），仅作为独立的透明点击穿透窗口存在，避免被反作弊检测为游戏内篡改或注入。(source: wiki/sources/descriptions/Flann3l__ZeroHookHUD.md)

## 硬件看门狗监视

除了基础的 FPS 显示外，ZeroHookHUD 具备智能的硬件瓶颈报警机制：
- **低能耗常驻：** 在平时保持隐藏或最小化状态，最大程度减少系统开销。(source: wiki/sources/descriptions/Flann3l__ZeroHookHUD.md)
- **异常报警：** 只有在检测到实际的硬件瓶颈——例如显存饱和（VRAM saturation）、GPU 温度过热降频（GPU thermal throttling）或 CPU 主频骤降（CPU clock drops）时，才会主动呼出或显示警告信息，充当硬件看门狗角色。(source: wiki/sources/descriptions/Flann3l__ZeroHookHUD.md)

## 链接

- GitHub 仓库: https://github.com/Flann3l/ZeroHookHUD

## 相关页面

[[concepts/present-hook]] · [[overviews/graphics-api]] · [[entities/frameglass]] · [[entities/zerohair]] · [[overviews/game-hacking]]
