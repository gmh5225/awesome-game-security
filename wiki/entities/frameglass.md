---
title: FrameGlass
kind: entity
topics: [game-hacking, graphics-api, windows-kernel]
sources:
  - wiki/sources/descriptions/h2mCoreAi__FrameGlass.md
updated: 2026-12-20
confidence: high
---

# FrameGlass

**FrameGlass** (`h2mCoreAi/FrameGlass`) is an open-source, anti-cheat-safe hardware telemetry and FPS overlay for Windows 11. (source: wiki/sources/descriptions/h2mCoreAi__FrameGlass.md) It is designed to display real-time game performance metrics and system information in a separate, click-through transparent window without triggering anti-cheat bans. (source: wiki/sources/descriptions/h2mCoreAi__FrameGlass.md)

## Architecture & Evasion

Unlike traditional game overlays that hook in-process graphics APIs (such as DirectX, OpenGL, or Vulkan swap chains) or read the game process memory directly—both of which are high-risk detection surfaces monitored by modern anti-cheat solutions—FrameGlass employs a non-intrusive, out-of-process architecture:

- **ETW Telemetry Capture:** It captures frame presentation data non-intrusively from Windows Event Tracing (ETW) via Intel PresentMon. (source: wiki/sources/descriptions/h2mCoreAi__FrameGlass.md) This approach requires zero process injection, API hooks, or game memory reading, completely evading integrity checks and hook scanners (such as those described in [[concepts/present-hook | Present Hook]]).
- **Click-Through Windows Overlay:** The overlay operates as a separate, transparent, click-through Win32 window rendered over the game, ensuring that it remains decoupled from the game client’s rendering pipeline.
- **Rust Core Implementation:** The core application is implemented in Rust, ensuring low overhead and high memory safety. (source: wiki/sources/descriptions/h2mCoreAi__FrameGlass.md)

## Hardware Telemetry Integration

For advanced system telemetry, FrameGlass features:
- **C# Sensor Helper:** An optional helper utility that integrates with `LibreHardwareMonitorLib` and the `PawnIO` driver. (source: wiki/sources/descriptions/h2mCoreAi__FrameGlass.md)
- **Advanced Metrics:** This companion gathers detailed hardware information, including CPU temperature, power metrics, and clock speeds. (source: wiki/sources/descriptions/h2mCoreAi__FrameGlass.md)

## Customization

Users can customize the overlay dynamically via hotkeys and an interactive settings GUI, which allows configuring performance monitors and network statistics to fit various gaming setups. (source: wiki/sources/descriptions/h2mCoreAi__FrameGlass.md)

## Related

[[concepts/present-hook]] · [[overviews/graphics-api]] · [[entities/zerohair]] · [[entities/dropzero]] · [[overviews/game-hacking]]
