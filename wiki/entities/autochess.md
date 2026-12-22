---
title: Autochess
kind: entity
topics: [game-hacking, anti-cheat]
sources:
  - wiki/sources/descriptions/uzi4you1__Autochess.md
updated: 2026-12-22
confidence: high
---

# Autochess

**Autochess** (`uzi4you1/Autochess`) is a Windows desktop chess coaching and assistance application that uses real-time computer vision to capture and analyze chessboards. (source: wiki/sources/descriptions/uzi4you1__Autochess.md) Primarily written in Python, the project utilizes OpenCV, NumPy, and PIL to locate and track the chessboard state from a selected game window, automatically reconstructs the active board position, and integrates the Stockfish chess engine to calculate optimal moves. (source: wiki/sources/descriptions/uzi4you1__Autochess.md)

README category: **Game:Chess** / Cheat.

## Architecture and Vision Pipeline

The application operates completely out-of-process, avoiding classic memory manipulation:

- **Screen Capture and Window Tracking:** Employs **PIL** (Python Imaging Library) and Win32 capture utilities to capture the active chess game screen directly from a selected target window. (source: wiki/sources/descriptions/uzi4you1__Autochess.md)
- **Computer Vision Processing:** Utilizes **OpenCV** and **NumPy** to detect the grid of the chessboard, identify active squares, and align the captured layout with internal board representations. (source: wiki/sources/descriptions/uzi4you1__Autochess.md)
- **Engine Integration:** Hooks into the local **Stockfish** engine via standard win32 subprocessing / UCI pipes to query best-move calculations based on the reconstructed board coordinates. (source: wiki/sources/descriptions/uzi4you1__Autochess.md)
- **Companion Board and Overlay:** Displays suggestion arrows and optimal moves directly on top of the target game via a companion board or a transparent graphical overlay. (source: wiki/sources/descriptions/uzi4you1__Autochess.md)

## Anti-Cheat Evasion Surface

By operating externally, Autochess avoids common user-mode or kernel-mode anti-cheat detection surfaces:
1. **No Handle Verification:** No open handles (`OpenProcess`) to the game client, avoiding process-access monitoring.
2. **No Memory Manipulation:** Does not perform memory reads (`ReadProcessMemory`) or writes (`WriteProcessMemory`), rendering traditional memory scanning and integrity checks ineffective.
3. **Graphics-Only Interception:** Reconstructs state via frame pixels rather than hooking direct graphics swapchain Present methods, bypassing detours or vtable validation.

Complements other computer-vision assistance projects like [[entities/chess-cheater | Chess Cheater]] (which includes input injection) and [[entities/chessoverlay-cpp | ChessOverlay-CPP]] (which leverages DXGI Desktop Duplication and anti-OBS window display affinity).

## Links

- Repo: https://github.com/uzi4you1/autochess

## Related

[[entities/chess-cheater]] · [[entities/chessoverlay-cpp]] · [[concepts/ai-aimbot-detection]] · [[concepts/present-hook]] · [[overviews/game-hacking]]
