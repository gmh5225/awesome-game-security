---
title: IDA Pro Auto Save
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/hearhellacopters__IDAProAutoSave.md
updated: 2026-11-30
confidence: medium
---

# IDA Pro Auto Save

Python **IDAPython** plugin for Hex-Rays IDA Pro that **periodically saves** the open database on a configurable timer (default **ten minutes**). A **File** menu action sets the interval for the current session or disables autosave when the interval is **zero**. Each successful save is mirrored to a **sibling backup file** next to the IDB, with header and size checks and **atomic copy** logic so a failed write does not corrupt the last good backup. The implementation uses IDA’s plugin, timer, and synchronous save APIs and was tested on **IDA Pro 9**. (source: wiki/sources/descriptions/hearhellacopters__IDAProAutoSave.md)

Targets reverse engineers and game-security analysts in long IDA sessions on protected game binaries who want crash or hang protection without manual save discipline. Complements annotation portability via [[oh-my-dump]] and claim anchoring via [[ida-proofmark]] on [[overviews/reverse-engineering]].

## Links

- Repo: https://github.com/hearhellacopters/IDAProAutoSave

## Related

[[oh-my-dump]] · [[ida-proofmark]] · [[idarling]] · [[ida-teams-docker]] · [[overviews/reverse-engineering]] · [[overviews/game-hacking]]