---
title: ProtoTTD Trace Writeups (protovisionrun)
kind: entity
topics: [reverse-engineering, anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/protovisionrun__writeups.md
updated: 2026-12-01
confidence: medium
---

# ProtoTTD Trace Writeups (protovisionrun)

Curated **instruction-indexed** technical reports that reconstruct how commercial protectors, anti-cheat components, and packed launchers behave from a **single ProtoTTD analysis-mode execution recording**. Each write-up ties claims to specific instruction indices and observed register or memory values in the trace rather than speculative static guesses. Coverage includes Denuvo-style VM protectors, **Easy Anti-Cheat** bootstrap and kernel components, Steam-related packer stubs, and public crackmes protected with **Themida** and **VMProtect**. Reports are produced via ProtoTTD trace analysis with parallel AI agents querying the recording through **bounded MCP** queries—emphasizing verifiable evidence and defensive architecture study without publishing bypasses or protected material. Delivered as structured Markdown documentation, not standalone application source. (source: wiki/sources/descriptions/protovisionrun__writeups.md)

Complements other trace-driven RE corpora such as [[batteryshark-github-io]], interactive trace tooling such as [[execution-trace-viewer]], [[tenet]], and [[x64dbg-trace-reader]], WinDbg TTD workflows via [[ttddbg]] and [[ida-ttd]], and VMProtect-oriented analysis frameworks such as [[rumba]].

## Coverage themes

- **Commercial protectors** — Denuvo-style VM behavior from recorded execution.
- **Anti-cheat bootstrap** — EAC usermode and kernel bring-up reconstructed from traces.
- **Launchers / packers** — Steam-related stub layers.
- **Public crackmes** — Themida and VMProtect case studies without shipping protected binaries.

## Links

- Repo: https://github.com/protovisionrun/writeups

## Related

[[overviews/reverse-engineering]] · [[overviews/anti-cheat]] · [[overviews/windows-kernel]] · [[easy-anti-cheat]] · [[execution-trace-viewer]] · [[tenet]] · [[ttddbg]] · [[rumba]] · [[batteryshark-github-io]]