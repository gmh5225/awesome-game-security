---
title: linux_injector
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/namazso__linux_injector.md
updated: 2026-12-17
confidence: high
---

# linux_injector

A Rust-based, ptrace-less shared library injector for Linux supporting both x86_64 and aarch64 architectures. Unlike conventional injectors, it bypasses standard `ptrace` restrictions, system call monitoring, and user-space detection heuristics by directly manipulating target virtual memory via the procfs `/proc/<pid>/mem` interface. (source: wiki/sources/descriptions/namazso__linux_injector.md)

Contrasts with ptrace-based ELF injectors such as [[mandibule]] (which attach to target threads to construct fake stacks) and Android ptrace-based tools like [[android-ptrace-injector]]; complements Linux memory-editing daemons like [[pika]] and forensic tracers such as [[pawtrace]].

## Implementation Details

- **Direct Memory Manipulation:** Operates completely without `ptrace` attach/trace commands, bypassing basic debugger-attachment checks by reading and writing directly to the target process memory via `/proc/<pid>/mem`.
- **Function Hijacking & Spinlock:** Hijacks frequently invoked standard library (`libc`) functions in the target process, utilizing a target-writable variable as a temporary spinlock to coordinate the execution of position-independent shellcode or invocation of `dlopen`.
- **In-Memory Loader (memfd):** Supports a `memfd` injection mode that loads shared libraries straight into virtual memory from an anonymous file descriptor, leaving no trace in physical file system directories or standard disk-integrity checks.

Highly useful for stealthy anti-cheat analysis, game security auditing, and malware analysis in Linux-based gaming environments (e.g., Steam Deck or Proton containers).

## Links

- Repo: https://github.com/namazso/linux_injector

## Related

[[mandibule]] · [[pika]] · [[pawtrace]] · [[procmap]] · [[ptrace-read-teb]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]]
