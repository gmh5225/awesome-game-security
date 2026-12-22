---
title: ChessOverlay-CPP
kind: entity
topics: [game-hacking, graphics-api]
sources:
  - wiki/sources/descriptions/karakocanill__ChessOverlay-CPP.md
updated: 2026-12-22
confidence: high
---

# ChessOverlay-CPP

**ChessOverlay-CPP** (`karakocanill/ChessOverlay-CPP`) is a pure C++20 external chess study overlay, adaptive coach, and game analyzer that runs as a transparent, hardware-accelerated Windows application. (source: wiki/sources/descriptions/karakocanill__ChessOverlay-CPP.md) Designed for offline learning, bot training, and systems programming exploration, the application operates completely externally using high-performance desktop capture and hand-rolled computer vision algorithms rather than memory manipulation. (source: wiki/sources/descriptions/karakocanill__ChessOverlay-CPP.md)

## Architecture & Features

ChessOverlay-CPP avoids traditional in-process hooking and game memory scanning, opting instead for a non-intrusive, out-of-process architecture:

- **DXGI Desktop Duplication Capture:** Utilizes DirectX 11 and DXGI Desktop Duplication for fast, real-time screen capture of the chess board. (source: wiki/sources/descriptions/karakocanill__ChessOverlay-CPP.md)
- **Computer Vision Pipeline:** Implements hand-rolled computer vision algorithms for real-time board detection and chess piece recognition directly from the captured frames. (source: wiki/sources/descriptions/karakocanill__ChessOverlay-CPP.md)
- **Stockfish Engine Integration:** Integrates with an external Stockfish engine via Win32 pipes, supporting multi-line position evaluations. (source: wiki/sources/descriptions/karakocanill__ChessOverlay-CPP.md)
- **Adaptive Coaching Mode:** Features a training mode that filters Stockfish evaluation moves to fit a target chess Elo rating, acting as an adaptive coach. (source: wiki/sources/descriptions/karakocanill__ChessOverlay-CPP.md)
- **Anti-OBS & Click-Through Design:** Includes a click-through transparent overlay design and features Anti-OBS capture exclusion, allowing the overlay to remain hidden from capture tools. (source: wiki/sources/descriptions/karakocanill__ChessOverlay-CPP.md)
- **Public API Integrations:** Supports game history analysis via integrations with public chess APIs. (source: wiki/sources/descriptions/karakocanill__ChessOverlay-CPP.md)

## Anti-Cheat Evasion & Evasion Surface

By design, ChessOverlay-CPP aligns with safe external utility principles:
1. **No Process Memory R/W:** ChessOverlay-CPP does not open process handles to the chess client, nor does it read/write process memory, avoiding anti-cheat detections based on handle tracking or memory access.
2. **No In-Process Graphics Hooks:** Avoids detouring graphics APIs (like DirectX or OpenGL swap chains) in the chess application, bypassing common hook scanning techniques.
3. **Capture Exclusion:** Leverages Anti-OBS techniques (such as window display affinity configurations) to make the external overlay invisible to specific capture software during streaming or recording. (source: wiki/sources/descriptions/karakocanill__ChessOverlay-CPP.md)

## Related

[[concepts/anti-screenshot-capture]] · [[concepts/game-tools]] · [[overviews/graphics-api]] · [[entities/dropzero]] · [[entities/zerohair]]
