---
title: GameTest
kind: entity
topics: [game-development, game-hacking]
sources:
  - wiki/sources/descriptions/luppichristian__GameTest.md
updated: 2026-12-30
confidence: medium
---

# GameTest

C11 **record and replay testing framework** for games on Windows and Linux ([luppichristian/GameTest](https://github.com/luppichristian/GameTest)). It captures keyboard, mouse, and gamepad input during a play session and injects it back on replay, so game logic can be regression tested automatically. It is aimed at game developers and QA engineers and is not a security tool. (source: wiki/sources/descriptions/luppichristian__GameTest.md)

## In-game API

The game calls a small API once per frame. All of it can be compiled out for production builds.

- **Pinned values:** fix non-deterministic inputs such as random seeds.
- **Tracked values:** compare values such as scores against the recording.
- **Sync signals:** line up replay around variable-length events such as loading screens.
- **Assertions:** check conditions inline.

(source: wiki/sources/descriptions/luppichristian__GameTest.md)

## Input paths

| Path | Mechanism |
|------|-----------|
| Windows | `SendInput` on Win32; the README entry also lists IAT hooks |
| Linux | XInput2, XTEST, evdev, and uinput |
| Application-level | Replay stays inside the game process; works on native Wayland |

(source: wiki/sources/descriptions/luppichristian__GameTest.md)

## Test runner

A companion command-line runner records tests, then discovers and replays them in parallel. For CI, it can isolate each process in its own Win32 window station or Xvfb display. (source: wiki/sources/descriptions/luppichristian__GameTest.md)

## Security relevance

The capture and synthetic-injection code may be a useful reference for studying input automation in games. Replayed input is injected, not fresh device input, so label it that way when using it as test data (see [[input-provenance]]). The source makes no claim about evading anti-cheat or input-origin checks.

## Links

- Repo: https://github.com/luppichristian/GameTest

## Related

[[game-testing]] · [[game-ci]] · [[input-provenance]] · [[bevy-input-driver]] · [[imgui-test-engine]] · [[zeroframe]] · [[airtest]] · [[event-replay]]
