---
title: vuln-driver-acfilter64
kind: entity
topics: [windows-kernel, anti-cheat]
sources:
  - wiki/sources/descriptions/hax0r31337__vuln-driver-acfilter64.md
updated: 2026-12-24
confidence: high
---

# vuln-driver-acfilter64

**vuln-driver-acfilter64** (hax0r31337/vuln-driver-acfilter64) is a security research and analysis repository focusing on CVE-2026-143825, a vulnerability in the NetEase game anti-cheat kernel driver, `AcFilter64.sys`. It demonstrates how a legitimately signed but vulnerable anti-cheat driver can be abused to execute privileged operations in kernel space. (source: wiki/sources/descriptions/hax0r31337__vuln-driver-acfilter64.md)

The project includes an interactive C-based proof-of-concept (PoC) tool that demonstrates several powerful Bring Your Own Vulnerable Driver (BYOVD) primitives, alongside reference materials for static analysis. (source: wiki/sources/descriptions/hax0r31337__vuln-driver-acfilter64.md)

## Exploit Primitives & Analysis

The repository details multiple abuse avenues enabled by the insecure driver interfaces:
- **Arbitrary Kernel Read/Write** — Direct arbitrary memory read and write primitives in kernel memory space. (source: wiki/sources/descriptions/hax0r31337__vuln-driver-acfilter64.md)
- **Handle Manufacturing** — Direct kernel-level generation of highly privileged process handles to bypass security access controls. (source: wiki/sources/descriptions/hax0r31337__vuln-driver-acfilter64.md)
- **Process Termination** — Forceful termination of protected processes from kernel mode. (source: wiki/sources/descriptions/hax0r31337__vuln-driver-acfilter64.md)
- **Privilege Escalation** — Bypassing standard user-kernel separation boundaries to escalate to local SYSTEM privileges. (source: wiki/sources/descriptions/hax0r31337__vuln-driver-acfilter64.md)

The repository also includes:
- **Static Analysis References** — A deobfuscated IDA Pro database (`.i64`) of the vulnerable `AcFilter64.sys` binary to aid reverse engineering and security research. (source: wiki/sources/descriptions/hax0r31337__vuln-driver-acfilter64.md)
- **Regex-Based Mitigation** — Guidelines and detection rules to isolate, filter, or mitigate the loading of the affected driver version. (source: wiki/sources/descriptions/hax0r31337__vuln-driver-acfilter64.md)

## Links

- Repo: https://github.com/hax0r31337/vuln-driver-acfilter64

## Related

[[byovd]] · [[mhyprot2]] · [[mhydeath]] · [[overviews/windows-kernel]] · [[overviews/anti-cheat]]
