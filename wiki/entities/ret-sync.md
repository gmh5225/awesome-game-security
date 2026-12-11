---
title: ret-sync
kind: entity
topics: [reverse-engineering]
sources:
  - wiki/sources/descriptions/bootleg__ret-sync.md
updated: 2026-12-11
confidence: high
---

# ret-sync

`ret-sync` (Reverse Engineering Tool Synchronization) is a synchronization toolset that connects live debugging sessions with static analysis disassemblers to enable combined static and dynamic analysis. It bridges the gap between dynamic debugging and static disassembly by allowing users to synchronize graph and decompilation views in real time, automatically rebase addresses on the fly to bypass ASLR, and share data or comments between tools.

The toolset supports a wide range of environments through various Python, Java, and C++ plugins:
- **Debuggers:** WinDbg, GDB, LLDB, and x64dbg.
- **Disassemblers:** IDA Pro, Ghidra, and Binary Ninja.

By allowing tools to communicate across different hosts or virtual machines, `ret-sync` is widely used by reverse engineers, security researchers, and malware analysts to optimize their workflows when debugging, analyzing malware, or auditing game binaries.

## Links

- Repo: https://github.com/bootleg/ret-sync

## Related

[[overviews/reverse-engineering]] · [[concepts/static-analysis]] · [[concepts/malware-analysis]]
