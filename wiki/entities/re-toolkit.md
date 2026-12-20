---
title: RE Toolkit
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/pjcampbe11__re-toolkit.md
updated: 2026-12-20
confidence: high
---

# RE Toolkit

**RE Toolkit** (`pjcampbe11/re-toolkit`) is a comprehensive reverse-engineering workbench, dynamic analysis suite, and local web dashboard designed to capture, decrypt, and attribute network traffic directly to application source lines or compiled binary offsets. (source: wiki/sources/descriptions/pjcampbe11__re-toolkit.md)

## Key Features

*   **eBPF-Based TLS Decryption:** Leverages eBPF-based socket and syscall hooks (via `ecapture`) to capture and record plaintext TLS traffic transparently at the kernel level. This bypasses user-space certificate pinning and traffic modification checks without installing local proxy tools (e.g., mitmproxy) or custom root Certificate Authorities (CAs). (source: wiki/sources/descriptions/pjcampbe11__re-toolkit.md)
*   **Connection-to-Code Attribution:** Automatically correlates captured plaintext network connections back to the specific function offsets or source code lines that initiated the traffic under disassemblers like Ghidra and IDA Pro. (source: wiki/sources/descriptions/pjcampbe11__re-toolkit.md)
*   **Advanced Dynamic Analysis:**
    *   **Live Call-Stack Tracing:** Captures and traces active execution call stacks to map process behavior.
    *   **N-Day Patch Diffing:** Helps analysts compare binary versions to isolate updates or security fixes.
    *   **Automated Fuzz-Harness Generation:** Automatically constructs harnesses for target binaries to accelerate local security testing and triage. (source: wiki/sources/descriptions/pjcampbe11__re-toolkit.md)
*   **Tool Integration:** Seamlessly bundles and coordinates major reverse-engineering and malware-analysis utilities, including Ghidra, Frida, Volatility, capa, and FLOSS, within a unified local workspace. (source: wiki/sources/descriptions/pjcampbe11__re-toolkit.md)
*   **Web Dashboard and Playbooks:** Includes a centralized web dashboard and structured playbooks that guide researchers, incident responders, malware analysts, and detection engineers through workflows such as privacy audits, threat hunting, and binary triage. (source: wiki/sources/descriptions/pjcampbe11__re-toolkit.md)

## Project Information

*   **Repository:** https://github.com/pjcampbe11/re-toolkit
*   **Primary Application:** Security auditing, TLS analysis, binary triage, and threat hunting.

## Related

[[overviews/reverse-engineering]] · [[concepts/frida]] · [[concepts/mobile-network-trust-evidence]] · [[concepts/binary-diffing]]
