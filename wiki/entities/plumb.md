---
title: Plumb
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/hagnesten__plumb.md
updated: 2026-12-07
confidence: medium
---

# Plumb

**Plumb** (hagnesten/plumb) is a native all-in-one **disassembler, decompiler, debugger, and live-memory analysis** suite for Windows and Linux, shipped as a single C++ executable built without the standard C runtime or third-party dependencies. It targets dozens of CPU architectures and loaders (PE, ELF, Mach-O), managed runtimes (.NET, Java/Dalvik), and game-specific metadata (Unity IL2CPP, Unreal Engine in binaries and dumps). (source: wiki/sources/descriptions/hagnesten__plumb.md)

README category: Cheat / RE Tools — multi-arch disassembler/decompiler, debugger, Gauge memory scanner, Wire network capture, binary diff, game asset viewer, IDA/Ghidra interoperability.

## Static analysis

Recursive disassembly, switch recovery, C decompilation with OS-specific type libraries, C++ class reconstruction, binary diffing, and library signature matching support triage of protected clients, packers, and anti-cheat modules. (source: wiki/sources/descriptions/hagnesten__plumb.md)

## Live analysis

**Gauge** provides pointer and value scanning; **Fitting** reconstructs classes in running processes. Debugging covers local Windows/Linux via ptrace, GDB remote targets on major architectures, and scripting through Plumb Script, Python, and IDC with JIT acceleration.

## Interoperability

Imports and exports IDA databases and IDC, Ghidra XML, and **MCP**—useful when chaining Plumb with existing IDA/Ghidra workflows or agent-driven RE.

## Positioning

Sits beside integrated workbenches such as [[ceasta]], [[orress]], [[hexlab]], and [[echo-reverse]] with a CRT-free single-binary stack spanning static lift, live memory tooling, and cross-tool database exchange—strong on Unity/Unreal game binaries without assembling separate disassembler, debugger, and scanner tools.

## Links

- Repo: https://github.com/hagnesten/plumb

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[binary-diffing]] · [[il2cpp]] · [[unreal-object-model]] · [[ceasta]] · [[echo-reverse]] · [[ghidra]] · [[mcp-reverse]]