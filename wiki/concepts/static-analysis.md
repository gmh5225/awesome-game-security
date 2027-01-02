---
title: Static Analysis
kind: concept
topics: [security, code-analysis]
sources:
  - wiki/sources/descriptions/cocomelonc__unaot.md
  - wiki/sources/descriptions/bootleg__ret-sync.md
  - wiki/sources/descriptions/Retro-is-here__WABM.md
  - wiki/sources/descriptions/RenderPipelineExt__ida-rtti.md
  - wiki/sources/descriptions/y637F9QQ2x__flirt-loader.md
  - wiki/sources/descriptions/lab313ru__ida_leftovers.md
  - wiki/sources/descriptions/LordeTyrael__PokeXGamesAntiCheatAnalysis.md
  - wiki/sources/descriptions/WeekAhrin__traceql.md
  - wiki/sources/descriptions/mahmoudimus__ida-themr.md
  - wiki/sources/descriptions/uzunn__IDA-ClassSurveyor.md
  - wiki/sources/descriptions/patois__IDACyber.md
  - wiki/sources/descriptions/patois__HRDevHelper.md
updated: 2027-01-02
confidence: medium
---
# Static Analysis

Static analysis is a method of computer program debugging that is done by examining the code without executing the program. This process helps detect potential vulnerabilities, bugs, and maintain coding standards before runtime. In game security, static analysis can be used to scan game resources or binaries for common exploit patterns, insecure configurations, or suspicious code structures.

## Related Tools

- [[ret-sync]] is a synchronization toolset that connects live debugging sessions (WinDbg, GDB, LLDB, x64dbg) with major disassemblers (IDA Pro, Ghidra, Binary Ninja) to enable combined static and dynamic analysis. (source: wiki/sources/descriptions/bootleg__ret-sync.md)
- [[ardazgn-netguard]] is a static security scanner for FiveM Lua resources.
- [[unaot]] is a static parser and symbol recovery tool for WebAssembly Micro Runtime (WAMR) AOT files, enabling static disassembly and mapping without executing the embedded native code. (source: wiki/sources/descriptions/cocomelonc__unaot.md)
- [[wabm]] is an IDA Pro plugin and static analysis tool that automatically analyzes Windows API usage patterns to detect techniques like process injection, hollowing, and persistence. (source: wiki/sources/descriptions/Retro-is-here__WABM.md)
- [[ida-rtti]] is an IDA Pro plugin that reconstructs C++ classes from RTTI for MSVC and Itanium ABIs, identifying class hierarchies and virtual tables. (source: wiki/sources/descriptions/RenderPipelineExt__ida-rtti.md)
- [[ida-classsurveyor]] is an IDA Pro plugin that explores C++ inheritance, virtual methods, and object layouts from MSVC/Itanium RTTI, DWARF, and other runtime metadata without executing the target. (source: wiki/sources/descriptions/uzunn__IDA-ClassSurveyor.md)
- [[flirt-loader]] is a Binary Ninja plugin that parses and matches IDA FLIRT signature files (`.sig` and `.pat`) to automatically identify and name library functions in stripped binary views. (source: wiki/sources/descriptions/y637F9QQ2x__flirt-loader.md)
- [[ida-leftovers]] is an IDAPython plugin for IDA Pro 9.5+ that helps reverse engineers and ROM hackers identify unreferenced functions, unreferenced data, loose instructions, and code with no execution path in binary databases. (source: wiki/sources/descriptions/lab313ru__ida_leftovers.md)
- [[entities/ida-themr|ida-themr]] is a pure Python toolkit and plugin for IDA Pro designed to simplify creating, maintaining, and applying custom color themes (e.g., porting VS Code themes). (source: wiki/sources/descriptions/mahmoudimus__ida-themr.md)
- [[pokexgames-anticheat-analysis]] is a client-side security audit and anti-cheat analysis of the PokeXGames OTClient-based PokeTibia binary, featuring a static analysis report examining the client's lack of anti-debugging, timing traps, or binary integrity mechanisms. (source: wiki/sources/descriptions/LordeTyrael__PokeXGamesAntiCheatAnalysis.md)
- [[traceql]] is a static, LLVM IR, and runtime profiling framework that automates CPU and GPU zone instrumentation while scoring C++ codebases against hardware locality, lock safety, and anti-cheat/EDR rules. (source: wiki/sources/descriptions/WeekAhrin__traceql.md)
- [[idacyber]] is an IDA Pro plugin that renders the bytes in a disassembly database as interactive maps and charts, including entropy, histograms, and structure detection, to help analysts spot patterns and hidden data. (source: wiki/sources/descriptions/patois__IDACyber.md)
- [[hrdevhelper]] is an IDAPython workbench for inspecting the Hex-Rays ctree and microcode, tracing data flow, and searching for structural patterns across functions. (source: wiki/sources/descriptions/patois__HRDevHelper.md)
