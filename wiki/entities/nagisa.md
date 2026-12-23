---
title: Nagisa
kind: entity
topics: [graphics-api, game-engine, game-hacking]
sources:
  - wiki/sources/descriptions/CLANNAD-O__Nagisa.md
updated: 2026-12-23
confidence: high
---

# Nagisa

Nagisa (CLANNAD-O/Nagisa) 是一个轻量级、原生的 C++23 DirectX 11 绘制层（Overlay）骨架，专为分析和修改运行在 Mono 运行时（Mono runtime）之上的 Unity 游戏而设计。 (source: wiki/sources/descriptions/CLANNAD-O__Nagisa.md)

该项目编译为一个 x64 代理 DLL（proxy DLL，如 `dwmapi.dll`），实现了高效的导出转发（export forwarding），并集成 Win32 输入拦截、DirectX 11 菜单渲染和窗口消息阻塞机制。框架内置了强大的 [[concepts/dynamic-binary-instrumentation | SafetyHook]] 内联钩子（inline hooking）库，并提供了一个专门的 C++ SDK，简化了与 Unity Mono 运行时引导（bootstrap）和反射机制的交互。它作为一个与游戏无关的基础模板，为逆向工程、游戏安全研究以及游戏辅助、自定义检测工具的开发提供了极佳的起点。

## Links

- Repo: https://github.com/CLANNAD-O/Nagisa

## Related

[[overviews/graphics-api]] · [[concepts/present-hook]] · [[overviews/game-engine]] · [[overviews/game-hacking]]
