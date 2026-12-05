---
title: rob-run-eac-reversal
kind: entity
topics: [anti-cheat, reverse-engineering, windows-kernel]
sources:
  - wiki/sources/descriptions/e-xcess__RobRun-EAC-Reversal.md
updated: 2026-12-05
confidence: medium
---

# rob-run-eac-reversal

**rob-run-eac-reversal** (e-xcess) documents client-side reverse engineering of **Easy Anti-Cheat** as shipped inside the **Epic Online Services SDK** (`EOSSDK-Win64-Shipping.dll`) for RobRun’s captured build. The material is C-style notes and decompiled-style pseudocode from binary analysis—not a runnable tool. Annotated **RVAs** and reconstructed logic cover **EOS AntiCheat client and server APIs**. A catalog maps **fingerprinting and telemetry** collection (CPU/memory, display and network adapters, audio devices, Windows identity strings, file I/O helpers). Practical notes list techniques the client appears to flag (for example `SendInput`, in-process `.text` patching, and common injectors). Export and detection **CSVs** support cross-referencing symbols and heuristics. Audience: game security researchers, anti-cheat analysts, and reverse engineers studying EOS-integrated EAC on Windows at this SDK revision. (source: wiki/sources/descriptions/e-xcess__RobRun-EAC-Reversal.md)

Listed under **Cheat → Explore AntiCheat System:EAC** beside EOS stack dossiers such as [[fortnite-ac-reversal]], [[eac-eos-fortnite-analysis]], and ROB RUN–adjacent field notes in [[umbral]].

## Links

- Repo: https://github.com/e-xcess/RobRun-EAC-Reversal (RobRun EOSSDK-Win64-Shipping EAC reversal notes; export/detection CSVs; EOS AntiCheat client/server pseudocode)

## Related

[[easy-anti-cheat]] · [[fortnite-ac-reversal]] · [[eac-eos-fortnite-analysis]] · [[all-about-eac]] · [[eac-reversal]] · [[anticheat-detection]] · [[umbral]] · [[hwid-spoofing]] · [[overviews/anti-cheat]] · [[overviews/reverse-engineering]]