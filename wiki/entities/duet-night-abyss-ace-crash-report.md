---
title: duet-night-abyss-ace-crash-report
kind: entity
topics: [anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/Sunsy30__duet-night-abyss-ace-crash-report.md
updated: 2026-12-03
confidence: medium
---

# duet-night-abyss-ace-crash-report

Structured **player-side incident report** and **evidence bundle** for a Windows kernel blue screen (**BugCheck 0x0000000A**, `IRQL_NOT_LESS_OR_EQUAL`) implicating Tencent **AntiCheatExpert** **`ACE-BASE.sys`** after the **Duet Night Abyss** launcher had already exited. Sanitized Markdown and plain-text write-ups document **WinDbg-style minidump** analysis with **ACE-BASE** frames above `ntoskrnl!KeStackAttachProcess`, a timeline where **ACE-CORE** unloaded while **ACE-BASE** stayed resident, and **PE hash** comparisons to rule out a corrupted driver image. (source: wiki/sources/descriptions/Sunsy30__duet-night-abyss-ace-crash-report.md)

## Artifacts

The collection pairs analysis notes with **kernel minidumps**, **Windows** and **LiveKernel** event logs, **Unreal Engine** crash folders, and raw ACE program data for independent review—aimed at anti-cheat engineers, game-security researchers, and anyone studying third-party kernel anti-cheat **stability**, **driver lifecycle** bugs, and **post-exit background scanning** behavior.

Listed in the README as player-side Windows 0xA BSOD analysis tracing `KeStackAttachProcess` through ACE-BASE after launcher exit, with minidump artifacts.

Complements suite-level ACE driver RE [[anticheatexpert]], authorized console assessment [[ace-security-research]], and other Tencent ACE dossiers such as [[ff-ace-anticheat-analysis]] and [[deltaforce-cleaner]].

## Links

- Repo: https://github.com/Sunsy30/duet-night-abyss-ace-crash-report

## Related

[[anticheatexpert]] · [[ace-security-research]] · [[deltaforce-cleaner]] · [[ff-ace-anticheat-analysis]] · [[research-rigor]] · [[overviews/anti-cheat]] · [[overviews/windows-kernel]]