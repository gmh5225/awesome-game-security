---
title: Open PC Check
kind: entity
topics: [anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/KillerKingSolo__OpenPCCheck.md
updated: 2027-01-02
confidence: medium
---

# Open PC Check

**Open PC Check** (KillerKingSolo/OpenPCCheck) is a portable, read-only forensic scanner written in Rust. It looks for evidence of game cheats on Windows 10 and 11 computers. (source: wiki/sources/descriptions/KillerKingSolo__OpenPCCheck.md)

## Evidence and detection

| Area | Coverage |
|------|----------|
| **Execution artifacts** | Prefetch, BAM, Amcache, and ShimCache |
| **Other evidence** | NTFS records, event logs, memory, drivers, and connected devices |
| **Known cheats** | Matching against thousands of known cheat names, domains, hashes, and YARA rules |
| **Unknown cheats** | Behavioral heuristics |
| **Further checks** | Hidden drivers, injected code, DMA cards, spoofed hardware, and signs that records were cleaned or tampered with |

(source: wiki/sources/descriptions/KillerKingSolo__OpenPCCheck.md)

## Reporting

The graphical interface shows findings with severity scores and plain-language explanations. It supports optional redaction of private data and sealed exports that reveal later edits. (source: wiki/sources/descriptions/KillerKingSolo__OpenPCCheck.md)

## Intended use

The tool targets game server, league, and tournament administrators who inspect players' computers. It also addresses players who want to show that their systems are clean. (source: wiki/sources/descriptions/KillerKingSolo__OpenPCCheck.md)

## Positioning

Listed under **Anti Cheat / Information System & Forensics**, Open PC Check sits near other Rust-based PC-check tools such as [[aeterna-rongroi]] and [[spectra]]. Its artifact coverage and tamper-evident exports overlap with [[custos]], while [[alibi]] and [[bye-cheaters]] are comparable scanners that also cover DMA and hardware evidence. [[screenshare-signatures]] is a related corpus of screenshare indicators.

## Links

- Repo: https://github.com/KillerKingSolo/OpenPCCheck

## Related

[[overviews/anti-cheat]] · [[overviews/windows-kernel]] · [[concepts/detector-operations]] · [[concepts/dma]] · [[concepts/hwid-spoofing]] · [[aeterna-rongroi]] · [[spectra]] · [[custos]] · [[alibi]] · [[bye-cheaters]] · [[screenshare-signatures]]
