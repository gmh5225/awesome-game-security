---
title: Control Flow Flattening
kind: concept
topics: [reverse-engineering, anti-cheat]
sources:
  - wiki/sources/skills/reverse-engineering.md
  - wiki/sources/descriptions/guheng-re__unflat.md
  - wiki/sources/descriptions/es3n1n__obfuscator.md
  - wiki/sources/descriptions/dronavallipranav__rust-obfuscator.md
  - wiki/sources/descriptions/cdong1012__ollvm-unflattener.md
  - wiki/sources/descriptions/JbvrgtonYT__ollvm-unflattener.md
  - wiki/sources/descriptions/R7flex__dll-ollvm.md
  - wiki/sources/descriptions/RolfRolles__HexRaysDeob.md
  - wiki/sources/descriptions/PAGalaxyLab__ghidra_scripts.md
  - wiki/sources/descriptions/tomhamidi97-arch__frida-vmp-bypass.md
  - wiki/sources/descriptions/IIIImmmyyy__AntiOllvm.md
  - wiki/sources/descriptions/ElvisBlue__emotet-deobfuscator.md
  - wiki/sources/descriptions/seifreed__xrefgen.md
  - wiki/sources/descriptions/Deatty__Ghidra-Obfuscation-Detection.md
  - wiki/sources/descriptions/DNLINYJ__Anti_miHoYo_Jcc_Obfuscate.md
  - wiki/sources/descriptions/CKCat__d810.md
  - wiki/sources/descriptions/NonMirror__d810.md
  - wiki/sources/descriptions/zhurong2020__pyobfus.md
  - wiki/sources/descriptions/19h__chernobog.md
  - wiki/sources/descriptions/1-3-7__disrobe.md
  - wiki/sources/descriptions/Veridiff__Veridiff.md
  - wiki/sources/descriptions/overkazaf__D810G.md
  - wiki/sources/descriptions/woye969__Oo0l1IVvMm.md
  - wiki/sources/descriptions/MZHeader__binja-d810.md
  - wiki/sources/descriptions/SamuelTulach__obfuscator-samples.md
  - wiki/sources/descriptions/expend20__shifting-codes-python-port.md
  - wiki/sources/descriptions/atherr977__LLVM-Obfuscator.md
  - wiki/sources/descriptions/vertigo-z__ollvm.md
  - wiki/sources/descriptions/Harsha-1709__Explainable-AI-to-Find-and-Remove-Fake-Code-in-Disguised-Malware.md
updated: 2026-12-29
confidence: high
---

# Control Flow Flattening

**CFF** (control-flow flattening) reroutes many basic blocks through a central **dispatcher loop** with a state variable, destroying natural if/else and loop structure in static decompilers. OLLVM-style CFF is common in game clients, AC modules, and LLVM pass-plugin protectors ([[kagura]], [[the-poor-mans-obfuscator]], [[dll-ollvm]] — LLVM 18 IR plugin with insn sub / bogus CFG / CFF / ctor-trim for manual-map DLL injection hardening; R7flex; source: wiki/sources/descriptions/R7flex__dll-ollvm.md), [[obscura]], [[llvm-obfuscator]] — modular LLVM 21 compile-time platform implementing control flow flattening, instruction substitution, and string encryption; atherr977; source: wiki/sources/descriptions/atherr977__LLVM-Obfuscator.md), and [[ollvm]] (providing compile-time control flow flattening, bogus control flow, and instructions substitution passes for LLVM 23 to harden binaries; source: wiki/sources/descriptions/vertigo-z__ollvm.md). Source-level Rust CFF via proc macros such as [[rust-obfuscator]] (`labyrinth_macros`; automatic project-wide insertion) complements IR and binary flattening. Post-compile PE obfuscators such as [[obfuscator]] and [[alcatraz]] apply CFF passes at the binary level without source. Curated test suites like [[obfuscator-samples]] provide compiled Windows x86_64 samples protected by these and other protectors (such as VMProtect, CodeVirtualizer, and OLLVM) to help analysts benchmark deobfuscation tools. (source: wiki/sources/descriptions/SamuelTulach__obfuscator-samples.md) Source-level Python CFF via [[pyobfus]] (AST transform; cross-file rename + literal encoding; reverse stack-trace mapping for protected builds; zhurong2020; source: wiki/sources/descriptions/zhurong2020__pyobfus.md) complements native and LLVM flattening for shipped game tooling and commercial Python stacks. Variants include nested dispatchers and encrypted state variables. Python-based ports of prominent OLLVM-based obfuscation passes (including Pluto and Polaris CFF) are implemented in [[shifting-codes-python-port]] using `llvm-nanobind` and feature a PyQt6-based visualization UI to inspect IR transformations. (expend20; source: wiki/sources/descriptions/expend20__shifting-codes-python-port.md) (source: wiki/sources/skills/reverse-engineering.md) (source: wiki/sources/descriptions/es3n1n__obfuscator.md) (source: wiki/sources/descriptions/dronavallipranav__rust-obfuscator.md)

## Recovery approaches

1. **Symbolic / simulated execution** — identify dispatcher, recover real edges ([[idadeflat]] with angr; [[ollvm-unflattener]] with Miasm — BFS call following, deobfuscated binary output for Win/Linux x86/x64; JbvrgtonYT fork adds graph visualization and bundled sample binaries for CFF experiments). **Arm64 fake-runtime simulation** via [[anti-ollvm]] (C# core; dispatcher pattern ID + if-else CFG rebuild; Python IDA CFG extract + Keystone codegen; IIIImmmyyy). (source: wiki/sources/descriptions/cdong1012__ollvm-unflattener.md) (source: wiki/sources/descriptions/JbvrgtonYT__ollvm-unflattener.md) (source: wiki/sources/descriptions/IIIImmmyyy__AntiOllvm.md)
2. **Decompiler-time deflattening** — Hex-Rays microcode passes at lift time ([[d810]] — CKCat; Python IDA plugin; configurable rule-set framework for microcode rewrite deobfuscation; extensible for malware/game-security workflows; source: wiki/sources/descriptions/CKCat__d810.md; patched for IDA Pro 9.5 compatibility by NonMirror; source: wiki/sources/descriptions/NonMirror__d810.md; successor [[d810-ng]]; Binary Ninja MLIL/HLIL counterpart [[binja-d810]] — D-810-inspired MBA, opaque predicates, and CFF recovery with optional [[cobra]] and Z3-gated rewrites; MZHeader; source: wiki/sources/descriptions/MZHeader__binja-d810.md); opt-in **MIN/MAX** orchestration via [[oo0l1ivvmm]] (woye969; IDA Pro 9.x; unflat valrange + D-810 + jmp-reg chain resolution, microcode edge rewrite, dead-dispatcher removal; disarmed-by-default F5; Capstone/runtime snapshots for table dispatch; **seagull_core** offline chain analysis; source: wiki/sources/descriptions/woye969__Oo0l1IVvMm.md); [[hex-rays-deob]] — pattern-based expression simplify + dispatcher-driven CFF unflatten; RolfRolles; source: wiki/sources/descriptions/RolfRolles__HexRaysDeob.md); Hikari LLVM flattening and bogus-branch recovery via [[chernobog]] (19h; C++ Hex-Rays plugin; Z3 symbolic reasoning; resolves indirect control transfers and encrypted data constructs) (source: wiki/sources/descriptions/19h__chernobog.md); Emotet-specific CFF recovery via [[emotet-deobfuscator]] (Python IDA plugin; dispatcher register/status identification; flattened branch rewrite; ElvisBlue; source: wiki/sources/descriptions/ElvisBlue__emotet-deobfuscator.md).
3. **External OBPO backends** — closed-core simplification with open IDA client ([[obpo-plugin]]).
4. **Python unflattener plugins** — extensible Fix OLLVM unflatten hooks ([[unflat]]; plugin development focus). (source: wiki/sources/descriptions/guheng-re__unflat.md) Ghidra in-process OLLVM CFF deobfuscation via [[pagalaxylab-ghidra-scripts]] (Python Ghidra scripts; PAGalaxyLab; source: wiki/sources/descriptions/PAGalaxyLab__ghidra_scripts.md). Comprehensive multi-pass Ghidra deobfuscation via [[d810g]] (Java plugin + Python Z3/Unicorn engine; OLLVM/Tigress CFF, MBA, opaque predicates, BCF, strings, VM devirt; CLI or analyzer; overkazaf; source: wiki/sources/descriptions/overkazaf__D810G.md).
5. **Heuristic region detection** — loop/dominator analysis and BB complexity scoring ([[obfuscation-detection]]) before manual work; Ghidra function-body heuristic triage via [[ghidra-obfuscation-detection]] (Java Ghidra script; feature extraction flags obfuscated or unusually complex functions; Deatty; source: wiki/sources/descriptions/Deatty__Ghidra-Obfuscation-Detection.md); [[xrefgen]] (Python IDA; data-flow taint + call-graph analysis; flags CFF and opaque predicates while recovering indirect control-flow xrefs; XRefer-compatible export; seifreed; source: wiki/sources/descriptions/seifreed__xrefgen.md).
6. **Trace-based recovery** — runtime traces from [[dynamic-binary-instrumentation]] resolve indirect branches under covered executions; completeness needs additional path exploration. Frida Stalker **dual-trace branch divergence** via [[veridiff]] (Veridiff; Python + Rust; longest-common-prefix basic-block diff + in-agent Capstone disassembly; OLLVM CFF resync heuristics; optional warm-up to skip dynamic-linker false positives; x86/ARM64 branch classification; license/anti-cheat branch pinpointing) automates finding the first diverging cmp/jump when comparing two controlled runs of flattened native code. (source: wiki/sources/descriptions/Veridiff__Veridiff.md)
7. **Live debugger JCC patching** — when jump-conditional and indirect-branch obfuscation wraps Unity/miHoYo decryption stubs, [[anti-mihoyo-jcc-obfuscate]] (DNLINYJ; x64dbg plugin; monitors decryption ranges, tracks dynamic jumps, patches instructions in-session; build-offset-specific; unmaintained; source: wiki/sources/descriptions/DNLINYJ__Anti_miHoYo_Jcc_Obfuscate.md) complements static Genshin CFG tools such as [[genshinjumpfixer2]] for readable stepping through protected game paths.
8. **Boundary-hook monitoring** — when stacked VMP+OLLVM on Android resists static deflattening, [[frida-vmp-bypass]] hooks libc/JNI/Java API exits and logs caller addresses inside the protected library to reconstruct security-sensitive call chains without lifting flattened bytecode. (source: wiki/sources/descriptions/tomhamidi97-arch__frida-vmp-bypass.md)
9. **Automated multi-format recovery pipelines** — when protections span packers, bytecode obfuscators, or nested containers, platforms such as [[disrobe]] run format-specific unpack/deobfuscate passes and Ghidra-oriented decompile workflows before manual CFF recovery. (source: wiki/sources/descriptions/1-3-7__disrobe.md)
10. **Learned localization with checked pruning** — [[explainable-ai-to-find-and-remove-fake-code-in-disguised-malware]] classifies per-function CFGs with a GNN, ranks suspicious blocks with explainers, then undoes flattening by reading dispatcher case constants and rewriting state updates as direct jumps; bogus branches are checked by concrete emulation with taint tracking. Real-binary coverage is x86_64 `-O0` only. (source: wiki/sources/descriptions/Harsha-1709__Explainable-AI-to-Find-and-Remove-Fake-Code-in-Disguised-Malware.md)

CFF often co-occurs with [[mixed-boolean-arithmetic]] and opaque predicates — simplify MBA blocks after CFG recovery for readable pseudocode.

## Related

[[obfuscator-samples]] · [[disrobe]] · [[anti-ollvm]] · [[anti-mihoyo-jcc-obfuscate]] · [[frida-vmp-bypass]] · [[veridiff]] · [[idadeflat]] · [[ollvm-unflattener]] · [[pagalaxylab-ghidra-scripts]] · [[d810g]] · [[d810]] · [[d810-ng]] · [[oo0l1ivvmm]] · [[hex-rays-deob]] · [[chernobog]] · [[emotet-deobfuscator]] · [[obpo-plugin]] · [[unflat]] · [[obfuscator]] · [[rust-obfuscator]] · [[pyobfus]] · [[alcatraz]] · [[obfuscation-detection]] · [[ghidra-obfuscation-detection]] · [[xrefgen]] · [[obfuscation-analysis]] · [[genshinjumpfixer2]] · [[mixed-boolean-arithmetic]] · [[dynamic-binary-instrumentation]] · [[shifting-codes-python-port]] · [[overviews/reverse-engineering]] · [[llvm-obfuscator]] · [[ollvm]] · [[explainable-ai-to-find-and-remove-fake-code-in-disguised-malware]]
