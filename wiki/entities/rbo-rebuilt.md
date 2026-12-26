---
title: rbo-rebuilt
kind: entity
topics: [reverse-engineering, emulation]
sources:
  - wiki/sources/descriptions/D4rkFl4sh__RBO-Rebuilt.md
updated: 2026-12-26
confidence: high
---

# rbo-rebuilt

RBO-Rebuilt is an independent compatibility engine and native runtime recreation of *Ragnarok Battle Offline* (RBO) that operates through static ahead-of-time recompilation of the original x86 game code to native Windows x86-64 executable binaries in Rust with Codex assistance. (source: wiki/sources/descriptions/D4rkFl4sh__RBO-Rebuilt.md)

## Stack

- **Translation:** Unofficial static ahead-of-time recompilation of original Ragnarok Battle Offline game code to Windows x86-64 with Codex assistance.
- **Runtime:** Primarily written in Rust to interface with the recompiled x86 guest code, execute API bridging, and provide precise x87 floating-point emulation.
- **Graphics:** Modern rendering pipelines built on Vulkan and Direct3D 11.
- **Features:** Supports high-resolution and experimental widescreen displays, an independent 120Hz simulation rate, and experimental peer-to-peer co-op multiplayer using rollback netcode. (source: wiki/sources/descriptions/D4rkFl4sh__RBO-Rebuilt.md)

Sits in the README static recompilation cluster beside other classic PC and console-focused static recompilation projects such as [[resettlered4]], [[mha2-remastered]], and [[nfsu2recomp]] — serving as a preservation and modernization tool for classic Windows titles on modern systems.

## Audience

Researchers, preservationists, and reverse engineering enthusiasts wanting to run or study the classic x86 Title *Ragnarok Battle Offline* on modern Windows systems using a native, modernized runtime recreation rather than full-system emulation. (source: wiki/sources/descriptions/D4rkFl4sh__RBO-Rebuilt.md)

## Links

- Repo: https://github.com/D4rkFl4sh/RBO-Rebuilt (README entry: Unofficial static recompilation of Ragnarok Battle Offline for Windows x86-64 in Rust with Codex assistance.)

## Related

[[resettlered4]] · [[mha2-remastered]] · [[nfsu2recomp]] · [[static-runtime-evidence]] · [[overviews/emulation]] · [[overviews/reverse-engineering]]
