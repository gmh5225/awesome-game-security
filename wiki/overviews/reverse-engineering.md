---
title: Reverse Engineering
kind: overview
topics: [reverse-engineering]
sources:
  - wiki/sources/README-categories.md
  - wiki/sources/descriptions/DhruvDagarREAL__Obsidian-Reverse-Engineering.md
  - wiki/sources/descriptions/mrexodia__driver_unpacking.md
  - wiki/sources/descriptions/cocomelonc__unaot.md
  - wiki/sources/descriptions/bootleg__ret-sync.md
  - wiki/sources/descriptions/alex09x__xref.md
  - wiki/sources/descriptions/NonMirror__d810.md
  - wiki/sources/descriptions/x86rc__vmp-lazy-unpack.md
  - wiki/sources/descriptions/RenderPipelineExt__ida-rtti.md
  - wiki/sources/descriptions/RenderPipelineExt__function-string-associate.md
  - wiki/sources/descriptions/y637F9QQ2x__flirt-loader.md
  - wiki/sources/descriptions/SanHsien__ai-reverse-engineering-toolkit.md
  - wiki/sources/descriptions/mytechnotalent__MAC-Hacking.md
  - wiki/sources/descriptions/mytechnotalent__Atari-Hacking.md
  - wiki/sources/descriptions/mytechnotalent__kENGINE-Hacking.md
  - wiki/sources/descriptions/lab313ru__ida_leftovers.md
  - wiki/sources/descriptions/autobotcoop__tsw-client-analysis.md
  - wiki/sources/descriptions/idontwannabe520__X-B-HD-android-port.md
  - wiki/sources/descriptions/strimpel1__x64-game-hacking-guide.md
  - wiki/sources/descriptions/19h__ida-codedump.md
  - wiki/sources/descriptions/jamilahmed2__ida-agent.md
  - wiki/sources/descriptions/MmAllocateIndependentPages__vmp-unpacker.md
  - wiki/sources/descriptions/nelj14__vmprotect-dumper.md
  - wiki/sources/descriptions/nelj14__pe-unpack-dumper.md
  - wiki/sources/descriptions/0x000NULL__vicerpf.md
  - wiki/sources/descriptions/Angle-Brackets__UprisingRecompiled.md
  - wiki/sources/descriptions/JoasASantos__artex-arsenal-kit.md
  - wiki/sources/descriptions/WeekAhrin__traceql.md
  - wiki/sources/descriptions/vmoranv__jshookmcp.md
  - wiki/sources/descriptions/pjcampbe11__re-toolkit.md
  - wiki/sources/descriptions/piortdevofc__kore-craft-anything.md
  - wiki/sources/descriptions/RUB-SysSec__syntia.md
  - wiki/sources/descriptions/ph4ntom-rev__ph4ntom-ida-bridge.md
  - wiki/sources/descriptions/djo755__JAGWAR-RoadMap.md
  - wiki/sources/descriptions/1stheend__UmBru.md
  - wiki/sources/descriptions/jongsu-king__anti-reverse-shield.md
  - wiki/sources/descriptions/RealThalesGit__JARONA.md
  - wiki/sources/descriptions/Martymoose98__CapgrasDelusion.md
  - wiki/sources/descriptions/LoafyHehe__ByteLab-Decompiler.md
  - wiki/sources/descriptions/zer0condition__ReverseKit.md
  - wiki/sources/descriptions/mahmoudimus__ida-themr.md
  - wiki/sources/descriptions/overkazaf__reverse_engineering.md
  - wiki/sources/descriptions/WeebXDchi__ocean-anticheat-reversal.md
  - wiki/sources/descriptions/NL-Retro-Decomps__a2racer2.md
  - wiki/sources/descriptions/itay2405__PCEngine.md
  - wiki/sources/descriptions/overkazaf__nexus-re-os.md
  - wiki/sources/descriptions/lujiangz__gameguard-re.md
  - wiki/sources/descriptions/Furion-93__lamorn-archive.md
  - wiki/sources/descriptions/uzunn__IDA-ClassSurveyor.md
  - wiki/sources/descriptions/w1lliam1338__devmp.md
  - wiki/sources/descriptions/Harsha-1709__Explainable-AI-to-Find-and-Remove-Fake-Code-in-Disguised-Malware.md
  - wiki/sources/descriptions/avsr-dev__loaderlens.md
  - wiki/sources/descriptions/sohsatoh__ida-swiftlens.md
  - wiki/sources/descriptions/alexios-angel__ouroboros.md
  - wiki/sources/descriptions/InsertName1685__mini-red.md
  - wiki/sources/descriptions/mytechnotalent__Hacking-Atari-C.md
  - wiki/sources/descriptions/mattgodbolt__beeb-meta-data.md
  - wiki/sources/descriptions/patois__IDACyber.md
  - wiki/sources/descriptions/patois__HRDevHelper.md
updated: 2027-01-02
confidence: medium
---
# Reverse Engineering

Reverse engineering in game security involves analyzing game binaries, anti-cheat mechanisms, and game logic to understand their functionality, identify vulnerabilities, or develop cheats/tools. This often includes:

*   **Disassembly and Decompilation:** Using tools like IDA Pro, Ghidra, or Binary Ninja to convert machine code back into assembly or higher-level languages for analysis.
*   **Debugging:** Attaching debuggers to running game processes to observe runtime behavior, memory, and register states.
*   **Memory Analysis:** Examining game memory for sensitive data, such as player positions, scores, or hidden variables.
*   **Network Analysis:** Intercepting and analyzing network traffic to understand communication protocols and identify potential exploits.
*   **Anti-Cheat Bypass:** Reverse engineering anti-cheat systems to find ways to circumvent their protections.

## Tools and Techniques

*   **Unpackers and Emulators:**
    *   [[entities/pabeda1337__vmp-unpacker]]: A static unpacker for VMProtect-protected executables.
    *   [[entities/mmallocateindependentpages__vmp-unpacker]]: A VMProtect 3.x unpacker and analysis tool featuring static LZMA decompression, active process attachment, process dumping, IAT reconstruction, and bytecode devirtualization lifting. (source: wiki/sources/descriptions/MmAllocateIndependentPages__vmp-unpacker.md)
    *   [[entities/vmp-lazy-unpack]]: An emulation-based unpacker and import resolver designed for Windows executables protected by VMProtect 3.x, simulating the unpacking process and Windows environment in Rust. (source: wiki/sources/descriptions/x86rc__vmp-lazy-unpack.md)
    *   [[entities/pe-unpack-dumper]]: A unified runtime unpacking and offline PE rebuilding tool for Themida, WinLicense, and VMProtect using a native C core for VM-isolated in-memory dumping and a Unicorn/Capstone post-processing engine to resolve stolen prologues and reconstruct imports. (source: wiki/sources/descriptions/nelj14__pe-unpack-dumper.md)
    *   [[entities/vmprotect-dumper]]: An automated live-memory dumper and PE repair tool designed to reconstruct VMProtect-protected binaries (EXE/DLL) via thread context OEP discovery, rolling executable region tracking, and automated IAT rebuilding. (source: wiki/sources/descriptions/nelj14__vmprotect-dumper.md, wiki/sources/descriptions/whoamicrash__VMProtectDumper.md)
    *   [[entities/devmp]]: A Windows x64 VMProtect 3.8.1 devirtualizer that traces and emulates virtualized functions, recovers control flow without matching a catalog of VM handlers, and writes a rebuilt PE with LLVM after checking rebuilt functions against the originals. (source: wiki/sources/descriptions/w1lliam1338__devmp.md)
    *   [[entities/driver-unpacking]]: A user-mode emulation framework for Windows kernel drivers, enabling unpacking and analysis in x64dbg via a mocked ntoskrnl environment. (source: wiki/sources/descriptions/mrexodia__driver_unpacking.md)
    *   [[entities/umbru|UmBru]]: An open-source Portable Executable (PE) protection toolkit and loader compatible with VMProtect and Themida, providing advanced runtime decryption, PEB export hash import reconstruction, memory integrity checks, and lazy VEH/PAGE_GUARD decryption. (source: wiki/sources/descriptions/1stheend__UmBru.md)
    *   [[entities/nexus-re-os|NEXUS-RE OS]]: A bootable bare-metal analysis OS for QEMU aimed at protected binaries that defeat user-mode tools, combining x86-64/ARM64/RISC-V pseudo-C decompilation and constraint solving with Ring-0 debug-register hooks, self-modifying code capture, and packed Android `.so` rebuilding. (source: wiki/sources/descriptions/overkazaf__nexus-re-os.md)
*   **Static Parsers and Binary Analysis:**
    *   [[entities/unaot]]: A static parser and reverse-engineering tool for WAMR (WebAssembly Micro Runtime) `.aot` containers. It recovers symbols, relocations, and function boundaries, and provides a Ghidra loader. (source: wiki/sources/descriptions/cocomelonc__unaot.md)
    *   [[entities/xref]]: An ultra-fast, zero-index binary analysis and reverse engineering tool written in pure Rust, supporting ELF, Mach-O, PE, .NET, and Unity IL2CPP across multiple architectures with parallel query capabilities on multi-core CPUs. (source: wiki/sources/descriptions/alex09x__xref.md)
    *   [[entities/tsw-client-analysis|tsw-client-analysis]]: A static reverse engineering and protocol analysis project for *The Secret World*'s DX11 game client, utilizing custom Python and Ghidra scripts for third-party library footprint reconstruction, database decryption, and function decompilation automation. (source: wiki/sources/descriptions/autobotcoop__tsw-client-analysis.md)
    *   [[entities/x-b-hd-android-port|x-b-hd-android-port]]: An unofficial static recompilation port of the PC (x86) version of *X-Blades HD* to 64-bit Android (ARM64), demonstrating x86-to-ARM lifting with custom Python disasm/lifting tools, regcache optimizations, a custom C/C++ runtime replacing Windows subsystems, and D3D9-to-Vulkan translation. (source: wiki/sources/descriptions/idontwannabe520__X-B-HD-android-port.md)
    *   [[entities/uprisingrecompiled|UprisingRecompiled]]: A self-bootstrapping ahead-of-time (AOT) static recompiler translating the Nintendo 3DS game *Kid Icarus: Uprising* to run natively on PC, Android, and Nintendo Switch via a custom ARM-to-x86/ARM64 compiler and Vulkan renderer. (source: wiki/sources/descriptions/Angle-Brackets__UprisingRecompiled.md)
    *   [[entities/vicerpf|vicerpf]]: An OpenIV-style tool designed for extracting, searching, mounting, converting, and repacking GTA VI RPF9 archives, featuring archive table decryption/decompression, runtime executable key retrieval, and a C++ Xbox compatibility layer helper. (source: wiki/sources/descriptions/0x000NULL__vicerpf.md)
    *   [[entities/capgrasdelusion|CapgrasDelusion]]: A C++ engine reconstruction of *NieR Replicant ver.1.22474487139* that boots into the main menu and supports a free camera view using a player's own copy of the game, featuring specialized Python and C++ file utilities for PACK archive extraction and verification. (source: wiki/sources/descriptions/Martymoose98__CapgrasDelusion.md)
    *   [[entities/a2racer2|a2racer2]]: A byte-matching C++ decompilation of the 1998 classic Windows game *A2 Racer II* race program, accompanied by custom Python-based analysis and verification scripts, alongside a modern C/SDL2/OpenGL port targeting Linux and WebAssembly. (source: wiki/sources/descriptions/NL-Retro-Decomps__a2racer2.md)
    *   [[entities/lamorn-archive|lamorn-archive]]: A matching-oriented C++ reverse-engineering workspace for Nintendo Switch *Metroid Prime 4: Beyond*, with address-tagged subsystem sources, Ghidra decompilation and name export, and a hybrid native PC port layer (Switch `nn`/NVN compatibility, Maxwell shader translation, Vulkan). BYO dump; no game data. (source: wiki/sources/descriptions/Furion-93__lamorn-archive.md)
    *   [[entities/traceql]]: A static, LLVM IR, and runtime profiling and behavioral analysis framework for C++ applications that scores programs against hardware locality, lock safety, and anti-cheat/EDR rules. (source: wiki/sources/descriptions/WeekAhrin__traceql.md)
    *   [[entities/ocean-anticheat-reversal]]: An educational clean-room study replica and offline static-analysis suite for Ocean Anti-Cheat, featuring Python helper scripts for VMProtect deobfuscation, Go symbol restoration, and disassembly annotation, backed by a C++20 functional replica client. (source: wiki/sources/descriptions/WeebXDchi__ocean-anticheat-reversal.md)
    *   [[entities/gameguard-re]]: Reverse-engineering research documenting Inpleron GameGuard (`gameguard.ac`) for FASTCUP Counter-Strike titles—user-mode components, `acdrv.sys`, IOCTL protocol, callbacks/minifilter, and HWID bans—with Python decrypt/extract tooling. Distinct from nProtect GameGuard. (source: wiki/sources/descriptions/lujiangz__gameguard-re.md)
*   **Educational Guides and Curricula:**
    *   [[entities/overkazaf__reverse-engineering]]: A comprehensive, recipe-oriented security engineering encyclopedia and knowledge base covering Android and Web reverse engineering, deobfuscation (VMP, OLLVM), Frida hooks, and Unidbg. (source: wiki/sources/descriptions/overkazaf__reverse_engineering.md)
    *   [[entities/jagwar-roadmap|JAGWAR RoadMap]]: An interactive, offline desktop learning roadmap for game hacking, reverse engineering, and anti-cheat research. (source: wiki/sources/descriptions/djo755__JAGWAR-RoadMap.md)
    *   [[entities/x64-game-hacking-guide]]: A structured 106-lesson English tutorial series covering 64-bit game hacking, reverse engineering, x64dbg debugging, and Cheat Engine workflows. (source: wiki/sources/descriptions/strimpel1__x64-game-hacking-guide.md)
    *   [[entities/atari-hacking|Atari Hacking]]: A step-by-step Atari 2600 assembly language and game hacking course covering Ghidra binary analysis, Stella debugger workflows, and dynamic byte patching. (source: wiki/sources/descriptions/mytechnotalent__Atari-Hacking.md)
    *   [[entities/hacking-atari-c|Hacking Atari C]]: A free 68-week Atari 2600 C course that compiles with cc65, steps cartridges in the Stella debugger, and maps C onto 6507 registers, RAM, and TIA graphics and sound. (source: wiki/sources/descriptions/mytechnotalent__Hacking-Atari-C.md)
*   **macOS / ARM64 Analysis and Reverse Engineering Courses:**
    *   [[entities/mac-hacking]]: A hands-on guide and interactive course focused on reverse engineering compiled C and C++ programs on macOS Apple Silicon ARM64 architecture, covering ARM64 registers, Mach-O binary formats, Clang, Ghidra, and LLDB dynamic/static patching. (source: wiki/sources/descriptions/mytechnotalent__MAC-Hacking.md)
    *   [[entities/kengine-hacking|kENGINE-Hacking]]: A defensive educational course and book focused on reverse engineering a custom first-person shooter game with Ghidra, lldb, and gdb, covering arm64 assembly, Mach-O binary layouts, branch patching, and custom save/demo file formats. (source: wiki/sources/descriptions/mytechnotalent__kENGINE-Hacking.md)
*   **Anti-Reversing and Anti-Tampering Toolkits:**
    *   [[entities/anti-reverse-shield|anti-reverse-shield]]: A cross-platform, defense-in-depth anti-reversing and anti-tampering toolkit providing native C/C++ detectors for anti-debugging, Frida detection, inline-hook identification, timing anomalies, dynamic library injection, and integrity checks. (source: wiki/sources/descriptions/jongsu-king__anti-reverse-shield.md)


Many specialized tools and techniques are used in reverse engineering for game security:

*   **Disassemblers/Decompilers:**
    *   IDA Pro: A powerful, industry-standard disassembler and debugger.
    *   Ghidra: A free and open-source reverse engineering suite developed by the NSA.
    *   Binary Ninja: A reverse engineering platform that offers a unique intermediate language.
    *   [[entities/bytelab-decompiler|ByteLab]]: An on-device mobile binary analysis and decompiler workbench for Android to inspect DEX, JVM, PE, ELF, and .NET assemblies with a native Rust core and Jetpack Compose UI. (source: wiki/sources/descriptions/LoafyHehe__ByteLab-Decompiler.md)
    *   [[entities/alexios-angel__ouroboros|Ouro]]: A Python decompiler with a Rust core that lifts machine code to readable C, C++, or Rust via Ghidra SLEIGH p-code, reconstructs structured control flow, deobfuscates mixed boolean-arithmetic, opaque predicates, and control-flow flattening, and can emulate binaries against modeled Linux, Windows, and macOS environments. Distinct from Hexorg/[[entities/ouroboros]]. (source: wiki/sources/descriptions/alexios-angel__ouroboros.md)
*   **Debuggers:**
    *   x64dbg: An open-source x64/x32 debugger for Windows.
    *   WinDbg: Microsoft's powerful debugger for Windows.
    *   OllyDbg: A 32-bit assembler level analyzing debugger.
    *   [[entities/beeb-meta-data|beeb-meta-data]]: Emulator-neutral debugger symbol sets for BBC Micro games, ROMs, and operating systems, matched by in-memory byte anchors; jsbeeb is the first client. (source: wiki/sources/descriptions/mattgodbolt__beeb-meta-data.md)
*   **Memory Editors:**
    *   Cheat Engine: A popular open-source tool for memory scanning and editing.
*   **Network Proxies:**
    *   Wireshark: A network protocol analyzer.
    *   Fiddler: A web debugging proxy.
    *   [[entities/re-toolkit|RE Toolkit]]: A comprehensive dynamic-analysis suite and local dashboard that leverages kernel-level eBPF (`ecapture`) to record plaintext TLS traffic without installing certificates or proxies, tracing connections back to function offsets under Ghidra/IDA. (source: wiki/sources/descriptions/pjcampbe11__re-toolkit.md)
*   **Frameworks/Plugins:**
    *   [[entities/reversekit|ReverseKit]]: A comprehensive Windows x64 dynamic reverse engineering toolkit and visual dashboard developed in C++ and powered by ImGui. It integrates system call interception via instrumentation callbacks, thread creation tracking, heap allocation analysis, and network traffic monitoring. (source: wiki/sources/descriptions/zer0condition__ReverseKit.md)
    *   Frida: A dynamic instrumentation toolkit for developers, reverse-engineers, and security researchers.
    *   [[entities/ret-sync]]: A synchronization toolset connecting live debuggers (WinDbg, GDB, LLDB, x64dbg) with major disassemblers (IDA Pro, Ghidra, Binary Ninja) to enable combined static and dynamic analysis. (source: wiki/sources/descriptions/bootleg__ret-sync.md)
    *   [[entities/d810]]: A Python IDA Pro plugin for decompilation-time microcode deobfuscation, patched specifically for IDA Pro 9.5 compatibility by NonMirror. (source: wiki/sources/descriptions/NonMirror__d810.md)
    *   [[entities/ida-rtti]]: An IDA Pro 9.5 plugin that recovers C++ class hierarchies, RTTI structures, and virtual tables for MSVC and Itanium ABIs, written in C++23. (source: wiki/sources/descriptions/RenderPipelineExt__ida-rtti.md)
    *   [[entities/ida-classsurveyor]]: An IDAPython/Qt plugin that surveys C++ inheritance, virtual tables, and object layouts from MSVC/Itanium RTTI, DWARF, and other runtime metadata, with class browsing, table annotation, local-type comparison, and C++ header sketches. (source: wiki/sources/descriptions/uzunn__IDA-ClassSurveyor.md)
    *   [[entities/function-string-associate]]: A disassembler-agnostic Binary Ninja and IDA Pro plugin in Rust to automate the association of direct and indirect string references with functions via code comments. (source: wiki/sources/descriptions/RenderPipelineExt__function-string-associate.md)
    *   [[entities/flirt-loader]]: A Binary Ninja plugin that parses and matches IDA FLIRT signature files (`.sig` and `.pat`) to automatically identify and name library functions in stripped binary views. (source: wiki/sources/descriptions/y637F9QQ2x__flirt-loader.md)
    *   [[entities/loaderlens|LoaderLens]]: An IDA Pro 8/9 plugin and standalone CLI that resolves hashed Windows API names offline by matching a function's immediate operands against precomputed ROR13, FNV-1a, CRC32, and DJB2 hashes. (source: wiki/sources/descriptions/avsr-dev__loaderlens.md)
    *   [[entities/ida-swiftlens|SwiftLens]]: An IDA Pro 9.5+ plugin that makes Hex-Rays pseudocode for Swift and Objective-C readable by decoding Swift strings, naming `objc_msgSend` calls, and hiding retain/release noise, with a toggle back to the original output. (source: wiki/sources/descriptions/sohsatoh__ida-swiftlens.md)
    *   [[entities/ida-leftovers]]: An IDAPython plugin for IDA Pro 9.5+ designed to identify unreferenced functions, unreferenced data, loose instructions, and code with no execution path in binary databases for retro game reverse engineering. (source: wiki/sources/descriptions/lab313ru__ida_leftovers.md)
    *   [[entities/ida-themr|ida-themr]]: A pure Python toolkit and plugin for IDA Pro designed to simplify creating, maintaining, and applying custom color themes (e.g., porting VS Code themes). (source: wiki/sources/descriptions/mahmoudimus__ida-themr.md)
    *   [[entities/ida-codedump]]: An IDA Pro and Hex-Rays plugin and headless CLI tool to export decompiled functions, types, call graphs, and argument provenance tracking, enabling analysis porting across database builds. (source: wiki/sources/descriptions/19h__ida-codedump.md)
    *   [[entities/ida-agent]]: A dockable chat window plugin for the IDA Pro disassembler that integrates an interactive AI agent powered by Pydantic AI with database control tools for automated binary analysis. (source: wiki/sources/descriptions/jamilahmed2__ida-agent.md)
    *   [[entities/idacyber]]: An IDA Pro 9.5 plugin that visualizes binary bytes as interactive maps and charts, with 44 built-in filters (entropy, Hilbert curves, structure detection, diffing) and custom Python filters, listed under Cheat / IDA Plugins. (source: wiki/sources/descriptions/patois__IDACyber.md)
    *   [[entities/hrdevhelper]]: An IDAPython workbench for exploring Hex-Rays internals, with a searchable ctree graph, microcode inspection across maturity stages, data-flow tracing, structural search, and Python/C++ visitor generation, listed under Cheat / IDA Plugins. (source: wiki/sources/descriptions/patois__HRDevHelper.md)
    *   [[entities/ph4ntom-ida-bridge]]: An autonomous AI and Model Context Protocol (MCP) control layer plugin and REST API for IDA Pro 9.x, integrating 138 tools for agentic decompilation, microcode access, patching, and live debugging. (source: wiki/sources/descriptions/ph4ntom-rev__ph4ntom-ida-bridge.md)
    *   **Malpedia Flossed Plugin:** A plugin for IDA Pro, Binary Ninja, and Ghidra that enables lookups of strings processed by MalpediaFLOSSed, aiding in malware analysis and understanding string obfuscation. ([[entities/malpedia-flossed-plugin]])
    *   **Obsidian Reverse Engineering:** An independent security investigation of Obsidian's plugin sandbox model using Ghidra static binary analysis and dynamic instrumentation. ([[entities/obsidian-reverse-engineering]]) (source: wiki/sources/descriptions/DhruvDagarREAL__Obsidian-Reverse-Engineering.md)
    *   [[entities/ai-reverse-engineering-toolkit]]: An AI-assisted reverse engineering toolkit and agent workflow collection that automates binary analysis, format migration, and decompilation while preventing LLM hallucinations via a structured evidence ledger. (source: wiki/sources/descriptions/SanHsien__ai-reverse-engineering-toolkit.md)
    *   [[entities/artex-arsenal-kit]]: An autonomous offensive-security upgrade suite that deploys 12 Model Context Protocol (MCP) servers (integrating IDA Pro, Ghidra, Frida, Binary Ninja, radare2, and C2 redirectors) and 29 skills spanning reverse engineering, anti-cheat mapping, and DMA security analysis. (source: wiki/sources/descriptions/JoasASantos__artex-arsenal-kit.md)
    *   [[entities/jshookmcp]]: A comprehensive, search-first, and profile-aware reverse engineering workspace and Model Context Protocol (MCP) server providing 735 tools across 36 domains for AI-assisted reverse engineering, JavaScript debugging, and Frida hooking. (source: wiki/sources/descriptions/vmoranv__jshookmcp.md)
    *   [[entities/jarona]]: A standalone QuickJS bytecode disassembler and decompiler in Rust supporting stock QuickJS and Frida's fork (from 2019 to 2026), enabling version/endianness auto-detection, symbolic execution for expression reconstruction, and script recovery from memory/heap dumps. (source: wiki/sources/descriptions/RealThalesGit__JARONA.md)
    *   [[entities/kore-craft-anything]]: A Kore integration suite consisting of a global skill, custom plugin, and Model Context Protocol (MCP) server for the Craft Anything pure-Rust reverse-engineering engine, supporting headless static analysis, decompilation, and asset unpacking without IDA/Ghidra. (source: wiki/sources/descriptions/piortdevofc__kore-craft-anything.md)
    *   [[entities/pcengine]]: An interactive memory laboratory, debugger, and game reverse engineering workspace featuring automatic class/field name inspection for popular engines and Model Context Protocol (MCP) server integration for AI-driven automation. (source: wiki/sources/descriptions/itay2405__PCEngine.md)
    *   [[entities/mini-red|Mini Red]]: A Windows x64 AI reverse-engineering workbench and OMP plugin that coordinates REA evidence, IDA Pro as the static source of truth, and bounded x64dbg experiments, with optional WinDbg/TTD/KDNET traces, a searchable RE knowledge catalog, and checkpointed Hyper-V guest execution through MCP. (source: wiki/sources/descriptions/InsertName1685__mini-red.md)
    *   [[entities/syntia]]: A program synthesis-based deobfuscation framework designed to recover the semantic meaning of obfuscated assembly code and binary expressions. It executes instruction traces within a black-box emulator to generate random input-output pairs, which are then analyzed using Monte Carlo Tree Search to synthesize semantically equivalent, simplified expressions (such as Mixed Boolean-Arithmetic). (source: wiki/sources/descriptions/RUB-SysSec__syntia.md)
    *   [[entities/explainable-ai-to-find-and-remove-fake-code-in-disguised-malware|Explainable AI fake-code removal]]: A Python research pipeline that detects O-LLVM flattening, bogus control flow, and instruction substitution per x86-64 function with a GNN, ranks suspicious blocks with explainers, and prunes them after emulation or dispatcher checks to recover a clean CFG. Real-binary coverage is limited to `-O0` code. (source: wiki/sources/descriptions/Harsha-1709__Explainable-AI-to-Find-and-Remove-Fake-Code-in-Disguised-Malware.md)


## Related Concepts

*   [[concepts/malware-analysis]]
*   [[overviews/anti-cheat]]
*   [[concepts/memory-acquisition-path]]
*   [[concepts/dynamic-binary-instrumentation]]
*   [[concepts/string-obfuscation]]
