---
title: Aoi
kind: entity
topics: [graphics-api, game-engine, game-hacking]
sources:
  - wiki/sources/descriptions/CLANNAD-O__Aoi.md
updated: 2026-12-23
confidence: high
---

# Aoi

Aoi (CLANNAD-O/Aoi) 是一个轻量级、原生的 C++23 代理 DLL 与 DirectX 绘制层（Overlay）骨架，专为运行在 Mono 或 IL2CPP 运行时之上的 Unity 游戏而设计。 (source: wiki/sources/descriptions/CLANNAD-O__Aoi.md)

该项目采用 SafetyHook 作为中央内联钩子（inline hooking）库，能够自动检测 DirectX 11 和 DirectX 12 图形管道，并集成 Win32 输入拦截以管理光标行为。框架还包含一个用于运行时反射的内置 Unity 桥接（internal Unity bridge），并带有一个使用 DirectWrite 构建的可自定义、本地化的叠加菜单。作为一个与具体游戏无关的项目，Aoi 为安全研究人员、开发者和逆向工程师进行实验或构建诊断工具提供了一个极简的模板。

## Links

- Repo: https://github.com/CLANNAD-O/Aoi

## Related

[[overviews/graphics-api]] · [[concepts/present-hook]] · [[concepts/il2cpp]] · [[overviews/game-engine]] · [[overviews/game-hacking]]
