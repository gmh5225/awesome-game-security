---
title: Emulation
kind: overview
topics: [emulation]
sources:
  - wiki/sources/README-categories.md
  - wiki/sources/descriptions/TheBozos__Breath_Of_Fire_Dragon_Quarter_Recomp.md
  - wiki/sources/descriptions/SLAYER-CODE__RGC2.0-war3.exe-Linux.md
  - wiki/sources/descriptions/KobraPlayz__BridgeBoost.md
  - wiki/sources/descriptions/wkbin__IpaBox.md
  - wiki/sources/descriptions/iMrBurn__wwe12-pc.md
  - wiki/sources/descriptions/STS78721__SUNHOUND.md
  - wiki/sources/descriptions/rorupuntou__nixos-epic-eac.md
  - wiki/sources/descriptions/keowu__HarmonyOS.md
  - wiki/sources/descriptions/jhaizhou-ops__S2Arm.md
  - wiki/sources/descriptions/mathildehighbrow1050__ps-mtp-explorer.md
  - wiki/sources/descriptions/yabdelsa2862-lab__EmuPC.md
  - wiki/sources/descriptions/MarkWatney04__fortnite-linux-vm-m1.md
  - wiki/sources/descriptions/fayzullayev1s__multiplatform.md
  - wiki/sources/descriptions/nvd123-YT__SwitchRecomp-Launcher.md
  - wiki/sources/descriptions/vicecore1__ViceCore.md
  - wiki/sources/descriptions/GaetanVigner__Any360.md
  - wiki/sources/descriptions/GaetanVigner__TDURewrite.md
  - wiki/sources/descriptions/AngeloAscheri__mario-tennis-fever-recomp.md
updated: 2026-12-17
confidence: medium
---

Emulation involves running software designed for one system on a different system. In the context of game security, emulation is a double-edged sword: it can be used for preservation and research, but also for bypassing anti-cheat systems, enabling unauthorized modifications, or creating environments conducive to cheating.

## Types of Emulation
*   **Operating System Emulators:**
    *   **Windows Emulator:** Emulating Windows environments using Wine, hypervisors (WHP), or user-space emulators (`rennerdo30/glassbone`, `brunodev85/winlator`, `x86matthew/WinVisor`, `momo5502/vmtrace`, `mojtabafalleh/emulator`, `binsnake/KUBERA`, `ShallowFeather/KDemu`, `noahware/kernemul`), or configuring and launching classic multiplayer environments (e.g. [[entities/rgc2.0-war3.exe-linux | RGC2.0-war3.exe-Linux]] wrapper scripts and memory hooks for Wine) (source: wiki/sources/descriptions/SLAYER-CODE__RGC2.0-war3.exe-Linux.md). This also includes macOS Wine and Rosetta translation layers for Apple Silicon, such as [[bridgeboost]] (cloning and patching Wine for Rosetta fast syscall dispatching, custom virtual memory pointer probing, and GStreamer fixes to run DirectX 12/UE5 games with Denuvo Anti-Cheat compatibility) (source: wiki/sources/descriptions/KobraPlayz__BridgeBoost.md), [[gluon]] (native Steam client hooks and steamclient shims), and [[crossover-patcher]] (targeted binary patches for CrossOver Wine modules), as well as NixOS-focused compatibility wrappers like [[nixos-epic-eac]] (rorupuntou; setting up isolated Secure Boot chains with Lanzaboote and vendor-signed kernels to satisfy EAC Linux v2 attestation while wrapping Epic Games Launcher inside multi-architecture FHS environments for GE-Proton/Wine) (source: wiki/sources/descriptions/rorupuntou__nixos-epic-eac.md). For Apple mobile platforms, [[emupc]] provides an advanced Windows compatibility layer and emulator that runs DirectX 9–12 PC games on iOS and iPadOS without jailbreak using JIT compilation via FEX-Emu and Apple's Metal Shader Converter (source: wiki/sources/descriptions/yabdelsa2862-lab__EmuPC.md). For desktop virtualization, QEMU-based orchestration stacks like [[fortnite-linux-vm-m1]] (MarkWatney04; configuring guest UEFI Secure Boot, TPM 2.0, and SMMUv3 IOMMU within an ARM64 Fedora guest on macOS Hypervisor.framework) use FEX-Emu, Wine, and GE-Proton translation layers to satisfy Easy Anti-Cheat requirements and run Windows Fortnite on Apple Silicon (source: wiki/sources/descriptions/MarkWatney04__fortnite-linux-vm-m1.md).
    *   **Linux Emulator:** Running x86-64 programs on other architectures like RISC-V Linux (`OFFTKP/felix86`).
    *   **Android Emulator:** Tools for emulating Android devices, often for development or bypass (`DestroyedTeam/NexusDroid`, `Genymobile`, `anbox`, `reveny/Android-Compatibility-Layer`, `jwmcglynn/android-emulator`, `NKS1608/kiln-android-emulator`, `AbdurahmanAlmehdi/jidr`, `google/android-emulator-hypervisor-driver`, `ant4g0nist/rudroid`, `qemu-gvm/qemu-gvm`, `Droid-VM/DroidVM`, `quarkslab/AERoot`). For macOS, [[multiplatform]] acts as a native manager and frontend that automates Google Android SDK setup, Magisk rooting, and dynamic GSI ROM flashing for security analysts and developers (source: wiki/sources/descriptions/fayzullayev1s__multiplatform.md).
    *   **IOS Emulator:** Emulating iOS environments on macOS or Windows (`ChefKissInc/qemu-apple-silicon`, `Lakr233/vphone-cli`, `zqxwce/vphone-ws`, `34306/vphone-aio`, `atomsprout/vphone-windows`, `jprx/darwin-vm`, `oosexgang/hackios-xnu-kernel`), or running decrypted iOS applications natively on Android via [[ipabox]] (source: wiki/sources/descriptions/wkbin__IpaBox.md).
    *   **HarmonyOS Emulator:** Emulating HarmonyOS NEXT environments for guest OS inspection, system call tracing, memory/network monitoring, and analysis outside of DevEco Studio, such as [[harmonyos]] (source: wiki/sources/descriptions/keowu__HarmonyOS.md).
*   **Game Console Emulators:**
    *   **Game Boy:** Emulators and related tools (`xkevio/kevboy`, `vojty/feather-gb`, `lidor30/pokedaisy`, `chrismaltby/gb-studio`, `ryanmsartor/rc2tools`, `kroy-the-rabbit/openfpga-GBC-cheats-ui`).
    *   **GameCube/Wii:** Emulators like Dolphin (`ioncodes/gecko`, `alishobeiri/gamecube-webgpu`, `simplysanatori/gc-wii-game-fixes`).
    *   **Nintendo 3DS:** Emulators and tools for 3DS systems (`Hydr8gon/3Beans`, `samaBR85/CTRComposer`, `samaBR85/OcarinaCTRComposer`, `simplysanatori/3ds-game-fixes`).
    *   **Nintendo Switch / Switch 2:** Emulators and custom firmwares (`STS78721/SkywardTears`, `yuzu-mirror`, `Logboy2000/yuzu-archive`, `qqq26/nuzu`, `RemiPelloux/OpenSw`, `enjoyerofslop/droidplay-core`, `NspxMiguel/NXbox`, `niakw/ProsperoEden-Encore`, `CTCaer/hekate`, `Atmosphere-NX/Atmosphere`, `tomvita/SE-tools`, `jakcron/nstool`), alongside static recompilation runtimes like [[entities/sunhound | sunhound]] (translating ARM64 executable modules to portable C and NVN 2 shaders to Vulkan SPIR-V) (source: wiki/sources/descriptions/STS78721__SUNHOUND.md), general launchers like [[switchrecomp-launcher]] (general-purpose launcher and front-end template built on the SwitchRecomp engine to recompile Switch games into native executable binaries for macOS, Windows, and Linux) (source: wiki/sources/descriptions/nvd123-YT__SwitchRecomp-Launcher.md), and native compatibility layers like [[s2arm]] (rewriting guest game code to native host ARM64 instructions for iOS, macOS, and Android devices using Metal and Vulkan APIs) (source: wiki/sources/descriptions/jhaizhou-ops__S2Arm.md), and offline static recompilation utilities such as [[mario-tennis-fever-recomp]] (static AArch64 machine code to C lifting, custom Horizon OS kernel HLE, and NVN2 graphics/SM86 shader translation to Vulkan and SPIR-V) (source: wiki/sources/descriptions/AngeloAscheri__mario-tennis-fever-recomp.md).
    *   **[[concepts/xbox | Xbox]]**: Emulators, compatibility runtimes, and research for Xbox, Xbox 360, and Xbox Series X/S. This includes projects like `xemu-project/xemu`, `xenia-project/xenia`, modern compatibility runtimes such as [[entities/vicecore | ViceCore]] (an open-source Windows x64 Xbox Series X/S compatibility runtime and launcher written in Rust, featuring an RDNA2-to-DXIL shader recompiler and DLSS/FSR integration for game preservation and reverse engineering) (source: wiki/sources/descriptions/vicecore1__ViceCore.md), static recompilation toolkits like [[entities/any360 | Any360]] (GaetanVigner; a toolkit built on ReXGlue for transitioning Xbox 360 static recompilation executables into native code with Vulkan and system call shims) (source: wiki/sources/descriptions/GaetanVigner__Any360.md), and native PC recompilation ports like [[entities/tdurewrite | tdurewrite]] (GaetanVigner; a native PC static recompilation of Test Drive Unlimited using ReXGlue and Any360) (source: wiki/sources/descriptions/GaetanVigner__TDURewrite.md), as well as general reverse engineering and recompilation research (`wmarti/xenia-mac`, `rexdex/recompiler`, `3bdull4h2008/mcla-pc`, `andeecollard/jsrf-recomp`, `wivi514/Dead_Rising_2_Case_Zero_Xenon_Recomp`, `megarohas/nhl-legacy-remaster`, `nefariousjosiah/WWE-SVR2009-RECOMP`, `iMrBurn/wwe12-pc`, `IcyModz420/X360GameHack2025`, `exploits-forsale/collateral-damage`, `Byrom90/XenonDumper`).
    *   **PlayStation:** Research and tools for PS4 and PS5 (`DrYenyen/Drive-Cloning-For-PS4-PS5`, `flatz/620ddda6d64acca6d1c990dc3080ac0e`, `ps5-linux/ps5-linux-loader`, `zorde23/kyty-gpu-hybrid`, `Ston3dd/ReaperPy`, `NetVar1337/SlopStation`, `cragson/a53-code-exec`, `Gezine/BD-UN-JB`, `ntfargo/CSSFontFace-Exploit`, `ArabPixel/PSFree-Enhanced`, `AldySan/Remote-Package-Installer-NG`, `kromossomom-debug/orbis-web-manager`), including native on-console USB MTP file managers and package deployers like [[ps-mtp-explorer]] (source: wiki/sources/descriptions/mathildehighbrow1050__ps-mtp-explorer.md).

## Security Concerns
*   **Anti-Cheat Bypass:** Emulated environments can often circumvent hardware-based anti-cheat checks or provide easier access to game memory and processes.
*   **Exploit Development:** Emulators offer a controlled environment for reverse engineering games and developing exploits without risking the original console or PC setup.
*   **Modding and Cheating:** Emulated consoles often allow for easy loading of custom firmware, mods, and cheats that would be difficult or impossible on genuine hardware.
*   **Integrity Verification:** Anti-cheat systems may attempt to detect if a game is running within an emulated environment to prevent cheating.
