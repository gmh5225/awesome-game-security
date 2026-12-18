---
title: Binary Diffing
kind: concept
topics: [reverse-engineering, anti-cheat]
sources:
  - wiki/sources/skills/reverse-engineering.md
  - wiki/sources/descriptions/joxeankoret__diaphora.md
  - wiki/sources/descriptions/rom-weaver__rom-weaver.md
  - wiki/sources/descriptions/ngwg__ceasta.md
  - wiki/sources/descriptions/stephane-perez__ik-plus-reforged.md
  - wiki/sources/descriptions/mattgodbolt__pipeline-disasm.md
  - wiki/sources/descriptions/mattgodbolt__frogman.md
  - wiki/sources/descriptions/xshxdex98__OpenMCM2.md
  - wiki/sources/descriptions/nevergiveupcpp__oh-my-dump.md
  - wiki/sources/descriptions/19h__ida-codedump.md
updated: 2026-12-17
confidence: high
---

# Binary Diffing

Structural and semantic comparison of binary builds for patch analysis, anti-cheat driver update tracking, obfuscated-client logic isolation, and vulnerability research. Diff output is **candidate evidence**—corroborate claimed semantic changes before assigning security impact. Preserve matched input hashes and tool versions per [[static-runtime-evidence]]; route ecosystem/diffing lanes via [[overviews/reverse-engineering]] topic-routing table. (source: wiki/sources/skills/reverse-engineering.md)

## Corpus tools

| Tool | Role |
|------|------|
| BinDiff | Graph-based structural function/basic-block comparison |
| [[diaphora]] | IDA-based program comparison; match quality requires validation |
| [[ghidriff]] | Ghidra-based diffing; command-line and scriptable |
| DarunGrim | Patch-analysis-focused differ |
| [[turbodiff]] | Lightweight IDA diffing plugin |
| [[rom-weaver]] | Retro ROM/disc patch apply/create (IPS, BPS, UPS, xdelta/VCDIFF, PPF, DCP); checksum verify and ordered multi-patch chains |

Retro modding and preservation workflows also use delta patch formats (IPS/BPS/xdelta) rather than function-level diffs; [[rom-weaver]] applies and creates those patches locally across disc containers (CHD, RVZ) with checksum verification — complementary to disassembler-based differs for cartridge/disc image pipelines. (source: wiki/sources/descriptions/rom-weaver__rom-weaver.md)

Some classic-platform projects patch executables in place with assembly hooks and pre-modification byte checks rather than external delta files — stephane-perez/[[ik-plus-reforged]] validates checksums and original bytes on a user-supplied Atari ST International Karate+ image before applying 68000 loaders (STE blitter/DMA, 3-player mode). (source: wiki/sources/descriptions/stephane-perez__ik-plus-reforged.md)

Full-tree disassembly rebuilds such as mattgodbolt/[[pipeline-disasm]] (BBC Micro PIPELINE; annotated 6502 + BBC BASIC; byte-identical disc/flux verification) and [[frogman]] (unreleased BBC Micro platformer; BeebASM + verification scripts; **radare2** + runtime dumps + systematic binary comparison) complement delta-patch workflows when the research goal is documented sources and copy-protection anatomy rather than distributing IPS/BPS patches. (source: wiki/sources/descriptions/mattgodbolt__pipeline-disasm.md) (source: wiki/sources/descriptions/mattgodbolt__frogman.md)

Ghidra-driven PE relink projects such as xshxdex98/[[openmcm2]] (MSVC 6.0 fixed-base harness; RTTI mapping; per-function C replacements verified against retail sections) sit in the same **documented rebuild** lane as function-level differs when the artifact is a legacy protected Windows executable rather than a ROM or disc image. (source: wiki/sources/descriptions/xshxdex98__OpenMCM2.md)

Integrated RE workbenches such as [[ceasta]] bundle binary diffing beside disassembly, decompilation, and debugging in one vendored environment—useful for quick build-to-build triage before exporting into dedicated differ plugins. (source: wiki/sources/descriptions/ngwg__ceasta.md)

Game-security uses include tracking anti-cheat driver updates between versions, reviewing changed behavior and trust-boundary assumptions in supplied builds, and comparing obfuscated builds to isolate logic changes.

After a differ highlights where code moved, nevergiveupcpp/[[oh-my-dump]] can re-apply exported IDA 9.x annotations (names, types, comments, colors, breakpoints) on a newer x86/x64 Windows IDB via wildcard byte signatures and RIP-relative/offset-aware matching when FLIRT/Lumina omit analyst context. (source: wiki/sources/descriptions/nevergiveupcpp__oh-my-dump.md)

Similarly, [[ida-codedump]] is a C++ plugin and CLI tool that enables reverse engineers to export decompiled functions, call graphs, and Local Types from an IDA database, and transfer saved analysis metadata between database builds using structural fingerprinting. (source: wiki/sources/descriptions/19h__ida-codedump.md)

## Evidence limits

A comparative quality ranking requires a specified benchmark and independently checked matches. Preserve:

- Tool and host disassembler versions
- Both input hashes
- Architecture and compiler/optimization context
- Unmatched functions and alignment/layout-only changes

Similarity scores and decompiled differences suggest where to look—they do not alone establish exploitability, bypass feasibility, or enforcement impact. Pair diff hits with [[binary-evidence]] reachability/observation checks and [[research-rigor]] reconciliation when layers disagree.

[[diaphora]] maintainer documentation describes an IDA-based diffing workflow; treat exported match lists as hypotheses until validated on representative builds. (source: wiki/sources/descriptions/joxeankoret__diaphora.md)

## Related

[[static-runtime-evidence]] · [[binary-evidence]] · [[research-rigor]] · [[diaphora]] · [[ghidriff]] · [[turbodiff]] · [[rom-weaver]] · [[ik-plus-reforged]] · [[pipeline-disasm]] · [[frogman]] · [[openmcm2]] · [[ceasta]] · [[oh-my-dump]] · [[ida-codedump]] · [[mixed-boolean-arithmetic]] · [[control-flow-flattening]] · [[overviews/reverse-engineering]]
