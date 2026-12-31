---
title: Game Testing
kind: concept
topics: [game-development, anti-cheat]
sources:
  - wiki/sources/README-categories.md
  - wiki/sources/descriptions/tamler__phontrol.md
  - wiki/sources/descriptions/slaviktim13-creator__GPU-Downgrader-RS.md
  - wiki/sources/descriptions/fpgames__zeroframe.md
  - wiki/sources/descriptions/coop-collective__gam3stack.md
  - wiki/sources/descriptions/sparten11740__mc-blockpilot.md
  - wiki/sources/descriptions/luppichristian__GameTest.md
  - wiki/sources/descriptions/shaylanger__Kenshi-Automation-Harness.md
  - wiki/sources/descriptions/CalebFenton__PZ_DevHarness.md
  - wiki/sources/descriptions/bushman74__GTA-SA_Debug_Toolkit.md
updated: 2026-12-31
confidence: medium
---

Game testing is a crucial phase in game development to ensure quality, performance, and stability. From a security standpoint, testing includes identifying vulnerabilities, assessing anti-cheat effectiveness, and verifying the game's resilience against various attacks. The README **Game Testing** section currently lists **29** links. (source: wiki/sources/README-categories.md)

## Key Aspects
*   **Functional Testing:** Verifying that all game features work as intended.
*   **Performance Analysis:** Measuring and optimizing CPU, GPU, and memory usage.
*   **Automation:** Using tools and frameworks to automate repetitive testing tasks, including UI automation and scripted input injection.
*   **Security Testing:** Probing for vulnerabilities, exploits, and anti-cheat bypasses.

## Relevant Tools and Concepts
*   [[zeroframe]]: Rust-based ultra-fast, clean-room desktop and black-box game testing engine for macOS and Windows offering sub-millisecond frame capture (ScreenCaptureKit/WGC), game-ready HID input injection (ScanCodes, 3D mouse deltas), YAML-driven QA test suites with crash/freeze anomaly detection, and pluggable Model Context Protocol (MCP) server integration. (source: wiki/sources/descriptions/fpgames__zeroframe.md)
*   [[phontrol]]: Rust-based lightweight Android automation CLI and MCP server featuring a rolling game dashcam (Unity/Godot), pixel sampling, and template matching for agentic mobile game testing. (source: wiki/sources/descriptions/tamler__phontrol.md)
*   [[entities/gpu-downgrader-rs | GPU Downgrader RS]]: DXGI and DirectX 12 proxy DLL in pure Rust that spoofs GPU adapter identity, clamps hardware capability levels, and restricts/tracks video memory allocations to emulate low-spec hardware (and model GTX 970 split memory pools) for out-of-memory and fallback rendering path testing. (source: wiki/sources/descriptions/slaviktim13-creator__GPU-Downgrader-RS.md)
*   [[entities/gam3stack | gam3stack]]: An open-source toolkit and Model Context Protocol (MCP) server enabling AI coding agents to interact directly with Unreal Engine and Unity pipelines to compile code, run deterministic tests, simulate player inputs with automated bots, profile performance, and generate shader-driven procedural terrain. (source: wiki/sources/descriptions/coop-collective__gam3stack.md)
*   [[entities/mc-blockpilot | MC-Blockpilot]]: A Java-based client-side Minecraft mod supporting Fabric, Forge, and NeoForge that provides an MCP server and CLI for automated playtesting, script-based navigation, and AI research inside the live client. (source: wiki/sources/descriptions/sparten11740__mc-blockpilot.md)
*   `UnityTech/GamesTestAutomationExample`: Ideas on how to do Test Automation in Games (Unity).
*   `UnityAutomatedQAExamples`: Unity Automated QA Guidebook.
*   `Airtest`: UI Automation Framework.
*   `imgui_test_engine`: Dear ImGui automation engine and test suite.
*   `bevy_input_driver`: Bevy plugin for automated playtesting with scripted input injection.
*   [[entities/gametest | GameTest]]: C11 record/replay framework for Windows and Linux games that captures keyboard, mouse, and gamepad input and injects it back for regression tests, with pinned random seeds, tracked values, sync signals, and inline assertions that compile out of production builds. (source: wiki/sources/descriptions/luppichristian__GameTest.md)
*   [[entities/kenshi-automation-harness | Kenshi Automation Harness]]: in-game Kenshi mod test automation. (source: wiki/sources/descriptions/shaylanger__Kenshi-Automation-Harness.md)
*   [[entities/pz-devharness | PZ DevHarness]]: Project Zomboid Build 42 headless in-game mod CI harness. (source: wiki/sources/descriptions/CalebFenton__PZ_DevHarness.md)
*   [[entities/gta-sa-debug-toolkit | GTA-SA Debug Toolkit]]: Automated in-process GTA:SA debug and test harness. A C++17 DLL exposes a loopback JSON command server; Python tools launch instances and run smoke and campaign suites with timed logs and crash evidence. Symbols are resolved at runtime, and control stays on the game thread. Current target is the sa_modern x86-64 build. (source: wiki/sources/descriptions/bushman74__GTA-SA_Debug_Toolkit.md)
*   `perf-ninja`: Performance Analysis tool.
*   `UptimeFaker`: Detecting High PC Uptime.
*   `PresentMon`: Graphics Performance monitoring.
*   `gatling`: Server Testing tool.
*   `btop`: Performance Monitor.
*   `Remotery`: A realtime CPU/GPU profiler.
*   `Push`: Monitor GPU/CPU/RAM performance.
