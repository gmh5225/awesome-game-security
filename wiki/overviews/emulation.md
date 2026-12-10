---
title: Emulation
kind: overview
topics: [emulation]
sources:
  - wiki/sources/README-categories.md
updated: 2026-12-10
  - wiki/sources/descriptions/TheBozos__Breath_Of_Fire_Dragon_Quarter_Recomp.md
confidence: medium
---

Emulation involves running software designed for one system on a different system. In the context of game security, emulation is a double-edged sword: it can be used for preservation and research, but also for bypassing anti-cheat systems, enabling unauthorized modifications, or creating environments conducive to cheating.

## Types of Emulation
*   **Operating System Emulators:**
    *   **Windows Emulator:** Running Windows applications or the entire OS within another environment. This includes hypervisor-based emulators or user-mode emulators.
    *   **Linux Emulator:** Running Linux applications or environments.
    *   **Android Emulator:** Running Android apps or the Android OS, often used for mobile game development, testing, and sometimes for bypassing mobile anti-cheats.
    *   **IOS Emulator:** Running iOS apps or the iOS environment, primarily for development and testing.
*   **Game Console Emulators:**
    *   **Game Boy:** Emulation and hacking specific to Game Boy systems.
    *   **GameCube/Wii:** Emulation and hacking specific to GameCube and Wii systems.
    *   **Nintendo 3DS:** Emulation and hacking specific to Nintendo 3DS systems.
    *   **Nintendo Switch:** Emulation and hacking specific to Nintendo Switch systems.
    *   **Xbox:** Emulation and hacking specific to Xbox systems.
    *   **PlayStation:** Emulation and hacking specific to PlayStation systems.

*   **Operating System Emulators:**
    *   **Windows Emulator:** Emulating Windows environments using Wine, hypervisors (WHP), or user-space emulators (`brunodev85/winlator`, `x86matthew/WinVisor`, `momo5502/vmtrace`, `mojtabafalleh/emulator`, `binsnake/KUBERA`, `ShallowFeather/KDemu`, `noahware/kernemul`).
    *   **Linux Emulator:** Running x86-64 programs on other architectures like RISC-V Linux (`OFFTKP/felix86`).
    *   **Android Emulator:** Tools for emulating Android devices, often for development or bypass (`Genymobile`, `anbox`, `reveny/Android-Compatibility-Layer`, `jwmcglynn/android-emulator`, `NKS1608/kiln-android-emulator`, `AbdurahmanAlmehdi/jidr`, `google/android-emulator-hypervisor-driver`, `ant4g0nist/rudroid`, `qemu-gvm/qemu-gvm`, `Droid-VM/DroidVM`, `quarkslab/AERoot`).
    *   **IOS Emulator:** Emulating iOS environments on macOS or Windows (`ChefKissInc/qemu-apple-silicon`, `Lakr233/vphone-cli`, `zqxwce/vphone-ws`, `34306/vphone-aio`, `atomsprout/vphone-windows`, `jprx/darwin-vm`, `oosexgang/hackios-xnu-kernel`).
*   **Game Console Emulators:**
    *   **Game Boy:** Emulators and related tools (`xkevio/kevboy`, `vojty/feather-gb`, `lidor30/pokedaisy`, `chrismaltby/gb-studio`, `ryanmsartor/rc2tools`, `kroy-the-rabbit/openfpga-GBC-cheats-ui`).
    *   **GameCube/Wii:** Emulators like Dolphin (`ioncodes/gecko`, `alishobeiri/gamecube-webgpu`, `simplysanatori/gc-wii-game-fixes`).
    *   **Nintendo 3DS:** Emulators and tools for 3DS systems (`Hydr8gon/3Beans`, `samaBR85/CTRComposer`, `samaBR85/OcarinaCTRComposer`, `simplysanatori/3ds-game-fixes`).
    *   **Nintendo Switch:** Emulators and custom firmwares (`yuzu-mirror`, `Logboy2000/yuzu-archive`, `qqq26/nuzu`, `RemiPelloux/OpenSw`, `enjoyerofslop/droidplay-core`, `NspxMiguel/NXbox`, `niakw/ProsperoEden-Encore`, `CTCaer/hekate`, `Atmosphere-NX/Atmosphere`, `tomvita/SE-tools`, `jakcron/nstool`).
    *   **Xbox:** Emulators and research for Xbox and Xbox 360 (`xemu-project/xemu`, `xenia-project/xenia`, `wmarti/xenia-mac`, `rexdex/recompiler`, `3bdull4h2008/mcla-pc`, `andeecollard/jsrf-recomp`, `wivi514/Dead_Rising_2_Case_Zero_Xenon_Recomp`, `megarohas/nhl-legacy-remaster`, `nefariousjosiah/WWE-SVR2009-RECOMP`, `IcyModz420/X360GameHack2025`, `exploits-forsale/collateral-damage`, `Byrom90/XenonDumper`).
    *   **PlayStation:** Research and tools for PS4 and PS5 (`DrYenyen/Drive-Cloning-For-PS4-PS5`, `flatz/620ddda6d64acca6d1c990dc3080ac0e`, `ps5-linux/ps5-linux-loader`, `zorde23/kyty-gpu-hybrid`, `Ston3dd/ReaperPy`, `NetVar1337/SlopStation`, `cragson/a53-code-exec`, `Gezine/BD-UN-JB`, `ntfargo/CSSFontFace-Exploit`, `ArabPixel/PSFree-Enhanced`, `AldySan/Remote-Package-Installer-NG`, `kromossomom-debug/orbis-web-manager`).

## Security Concerns
*   **Anti-Cheat Bypass:** Emulated environments can often circumvent hardware-based anti-cheat checks or provide easier access to game memory and processes.
*   **Exploit Development:** Emulators offer a controlled environment for reverse engineering games and developing exploits without risking the original console or PC setup.
*   **Modding and Cheating:** Emulated consoles often allow for easy loading of custom firmware, mods, and cheats that would be difficult or impossible on genuine hardware.
*   **Integrity Verification:** Anti-cheat systems may attempt to detect if a game is running within an emulated environment to prevent cheating.
