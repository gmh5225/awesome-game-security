---
title: AI Cheat Engine
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/Benyahya7__ai-cheat-engine.md
updated: 2026-12-24
confidence: high
---

# AI Cheat Engine

**AI Cheat Engine** (Benyahya7/ai-cheat-engine) is a Windows-based game memory scanner and editing tool that integrates a local AI agent to automate memory scanning, value filtering, and freezing operations using natural language commands. (source: wiki/sources/descriptions/Benyahya7__ai-cheat-engine.md)

## Capabilities

- **AI-Driven Memory Scanning:** Automates Cheat Engine-style memory searches (e.g., searching, narrowing down, and freezing values) using natural language commands via a local, offline AI agent.
- **Advanced Editing Features:** Supports Array of Bytes (AOB) signatures, pointer scanning, and hardware breakpoints.
- **OCR-Based Window Reading:** Implements Optical Character Recognition (OCR) to read in-game screen values directly from the window without reading process memory.
- **Trainer Generation:** Supports exporting custom memory tables into standalone game trainers for ease of distribution.
- **Target Audience:** Designed for single-player games to serve as an educational and practical tool for reverse engineering, memory editing, and game modification enthusiasts. (source: wiki/sources/descriptions/Benyahya7__ai-cheat-engine.md)

## Architecture

- **User Interface:** Built using Flutter and Dart to provide a modern, responsive UI.
- **Core Engine:** Driven by a native C++ memory editing engine alongside Capstone for low-level memory operations, disassembly, and binary analysis. (source: wiki/sources/descriptions/Benyahya7__ai-cheat-engine.md)

## Role in the README map

Listed under **Cheat → RE Tools** as a local AI agent-driven memory scanner and editor, complementing official CE LLM efforts such as [[aitools]] and external MCP bridges like [[cheatengine-mcp-bridge]].

## Links

- Repo: https://github.com/benyahya7/ai-cheat-engine

## Related

[[cheat-engine]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[concepts/ai]] · [[aitools]] · [[cheatengine-mcp-bridge]]
