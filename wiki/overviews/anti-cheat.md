---
title: Anti-Cheat
kind: overview
topics: [anti-cheat]
sources:
  - wiki/sources/skills/anti-cheat.md
  - wiki/sources/README-categories.md
  - wiki/sources/descriptions/devnolanfr__get-fortnite-dawn.md
  - wiki/sources/descriptions/superhelten__elytraguard.md
  - wiki/sources/descriptions/ltxac__ltx-fivem-anticheat.md
  - wiki/sources/descriptions/gnkev__System-Monitor.md
  - wiki/sources/descriptions/ChampionWarblere__mvs-rbx-2026.md
  - wiki/sources/descriptions/ComptrollerFaucets__dandys-world-helper-2026.md
  - wiki/sources/descriptions/ChampionWarblere__Violence-District-Helper-RBX.md
  - wiki/sources/descriptions/BigBE4TS__OptiMax-Pro-Tuner.md
  - wiki/sources/descriptions/rennerdo30__glassbone.md
  - wiki/sources/descriptions/aeyakovenko__lean-svm-jit.md
  - wiki/sources/descriptions/satyam0N__free-minecraft-anticheat-plugin.md
  - wiki/sources/descriptions/EverVerity__AtlasAC.md
  - wiki/sources/descriptions/EverVerity__Kami-InjectionFucker.md
  - wiki/sources/descriptions/Amjad611__BadScoutWatcher.md
  - wiki/sources/descriptions/amandykovxd__movecheck.md
  - wiki/sources/descriptions/amandykovxd__memward.md
  - wiki/sources/descriptions/kdevarasetty7__linga-anticheat-system.md
  - wiki/sources/descriptions/bobrykmv-lgtm__ChaosAntiCheat.md
  - wiki/sources/descriptions/mokshprogamerz2__simple-anticheat.md
  - wiki/sources/descriptions/ggb7891666__gediaoAC.md
  - wiki/sources/descriptions/RTSBlood__argus-minecraft-anticheat.md
  - wiki/sources/descriptions/IMJNMHTODRLA__SimpleAntiCheat.md
  - wiki/sources/descriptions/tankol2015-hue__Delta-Anticheat-CS2.md
  - wiki/sources/descriptions/shealtieltehumim-prog__guitar-protector.md
  - wiki/sources/descriptions/luisrenatomkt__AntiCheatDetector.md
  - wiki/sources/descriptions/vibecodrr__crossguard.md
  - wiki/sources/descriptions/spoon0x__anticheat_driver.md
  - wiki/sources/descriptions/daheung__Argus.md
  - wiki/sources/descriptions/vipclient__SPARTA-SSCheck.md
  - wiki/sources/descriptions/Talha-12462__dlan.md
  - wiki/sources/descriptions/AlbertCodex__kry-identity-shield.md
  - wiki/sources/descriptions/JPalgo__miniac-anticheat.md
  - wiki/sources/descriptions/shiyi278314-eng__ACEThrottle.md
  - wiki/sources/descriptions/ozandurmus__KMA.md
  - wiki/sources/descriptions/albertbogusz__eac-flake.md
  - wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md
  - wiki/sources/descriptions/adelasia__obscura.md
  - wiki/sources/descriptions/lostluben__mb_anticheat.md
  - wiki/sources/descriptions/Crafer32__EasyAntiCheat-nosystemd.md
  - wiki/sources/descriptions/Umbrella-Spoofer__UmbrellaSpoofer.md
  - wiki/sources/descriptions/xCh4rL0ttEx__Sentinel-Anticheat.md
  - wiki/sources/descriptions/5evenTeam__phalanx.md
  - wiki/sources/descriptions/28errors__tick64.md
  - wiki/sources/descriptions/djjrip__anti-cheat-sdk.md
  - wiki/sources/descriptions/pharos-off__EpicGames-API.md
  - wiki/sources/descriptions/SynapticASYNC__Patchdonis.md
updated: 2026-12-18
confidence: high
---

Anti-cheat systems are designed to prevent and detect cheating in video games, ensuring fair play and maintaining game integrity. These systems employ a variety of techniques, often operating at different privilege levels within the operating system.

## Detection Mechanisms
*   **Memory Integrity Checks:** Scanning game memory for unauthorized modifications or known cheat signatures. This includes detection of shellcode, memory integrity violations, attempts to hide, and analysis of Sample Unpackers.
*   **Driver-Based Anti-Cheat:** Operating at the kernel level to gain a deeper view of system activity and protect game processes from manipulation. Examples include BattlEye and Easy Anti-Cheat. Detection capabilities extend to Vulnerable Drivers, Hacked Hypervisors, and Virtual Environments. This also includes the use of Driver Unit Test Frameworks for robust testing. On Linux/Proton systems, verifying Easy Anti-Cheat Linux v2 integrity requires cooperative operating system environments with UEFI Secure Boot keys, signed kernel and systemd architectures, which NixOS configurations like [[eac-flake]] help establish declarative trust chains for (source: wiki/sources/descriptions/albertbogusz__eac-flake.md). Additionally, compatibility shims and socket-activation wrappers like [[easyanticheat-nosystemd]] (Crafer32; mimicking systemd socket-activation and faking systemctl) allow games running EAC v2 to execute on systemd-free Linux distributions like Void Linux, Devuan, and Artix (source: wiki/sources/descriptions/Crafer32__EasyAntiCheat-nosystemd.md).
*   **API Hook Detection:** Identifying attempts to intercept or modify game or system API calls.
*   **Behavioral Analysis:** Monitoring player actions for statistically improbable or impossible feats (e.g., perfect aim, impossible movement). This includes detection of Triggerbot & Aimbot, and SpeedHack. For example, a specific instance of a cheat providing aimbot and ESP functionalities.
*   **Virtual Environment Detection:** Identifying if the game is running within a virtual machine or emulated environment used to bypass anti-cheat measures.
*   **HWID Spoofing Detection:** Preventing players from bypassing bans by changing hardware identifiers. User-mode physical unclonable function timing, clock drift analysis, and timeline correlation SDKs like [[kry-identity-shield]] (AlbertCodex) establish robust hardware fingerprints without requiring kernel drivers (source: wiki/sources/descriptions/AlbertCodex__kry-identity-shield.md). Hardware verification and auditing tools like [[umbrellaspoofer]] (Umbrella-Spoofer; written in Go) capture and compare pre- and post-workstation snapshots of SMBIOS, disk serials, volume GUIDs, and MAC addresses to detect and diff HWID spoofing modifications (source: wiki/sources/descriptions/Umbrella-Spoofer__UmbrellaSpoofer.md).
*   **Local Cheat Detection:** Tools like `GNAO20/scaner-cs-1.6-CheatSweep-0.0.1.4` scan for evidence of cheating software on the local machine without modifying system files or transmitting data externally (source: wiki/sources/descriptions/GNAO20__scaner-cs-1.6-CheatSweep-0.0.1.4.md); user-mode (ring 3) loggers like [[delta-anticheat-cs2]] scan processes for unauthorized memory access, manual-mapped PE headers, and thread hijacking during manual competitive tournament PC inspections (source: wiki/sources/descriptions/tankol2015-hue__Delta-Anticheat-CS2.md).
*   **Screenshare and JVM Forensics:** Offline, read-only scanners designed to inspect active JVM process memory for dynamic agents or inline hooks, audit file system journals for tampering, and verify system integrity during moderated competitive matches (e.g., [[kami-injectionfucker]] (source: wiki/sources/descriptions/EverVerity__Kami-InjectionFucker.md), [[zyguard]] (source: wiki/sources/descriptions/PotFasterFiji__ZyGuard.md)).
*   **Android Root Detection:** Identifying rooted Android devices often used for mobile cheats.
*   **[[dma | DMA Detection]]:** Detecting direct memory access attacks.
*   **User-Mode Evasion and Emulation:** Reversing client-side anti-cheat modules to hook detection routines, inject custom DLLs, and spoof or emulate expected responses. For instance, [[kma]] (ozandurmus) implements Win32 DLL injection and basic evasion techniques targeting Wellbia **XIGNCODE3** (`xhunter1.sys`) user-mode components (source: wiki/sources/descriptions/ozandurmus__KMA.md), complementary to user-mode emulation research like [[xigncode3-bypass]] (gmh5225). In script-based environments, proof-of-concepts like [[patchdonis]] bypass the **Adonis** anti-cheat in Roblox games by scanning the execution registry to terminate active threads and hooking internal function tables using garbage collection filters (source: wiki/sources/descriptions/SynapticASYNC__Patchdonis.md).
*   **Engine-Specific Protection Analysis:** For Game Engine Protection: Unreal, Game Engine Protection: Unity, Game Engine Protection: Source.
*   **Open Source Anti Cheat System:** Development and analysis of open-source anti-cheat solutions, including lightweight, deterministic validation libraries like [[movecheck]] (source: wiki/sources/descriptions/amandykovxd__movecheck.md), server-side Paper Minecraft alert-only plugins like [[linga-anticheat-system]] (source: wiki/sources/descriptions/kdevarasetty7__linga-anticheat-system.md) designed to notify staff rather than ban automatically, lightweight Spigot/Paper modules like [[chaos-anti-cheat]] (source: wiki/sources/descriptions/bobrykmv-lgtm__ChaosAntiCheat.md) that employ raycast FreeCam detection, mining behavioral analysis, and invisible armor stand bots to combat KillAura, lightweight PacketEvents-based Minecraft plugins like [[simple-anti-cheat]] (source: wiki/sources/descriptions/IMJNMHTODRLA__SimpleAntiCheat.md) that intercept player position packets to apply spatial setbacks for movement exploits, lightweight, server-side starter templates for Roblox in Luau like [[simple-anticheat]] (source: wiki/sources/descriptions/mokshprogamerz2__simple-anticheat.md) that validate movement speed, flying, teleportation, and remote event rates, lightweight mitigation-focused Spigot modules like [[gediaoac]] (source: wiki/sources/descriptions/ggb7891666__gediaoAC.md) that intercept Netty packets to apply spatial setbacks and combat cancellations rather than outright kicks or bans on Minecraft 1.8.8 servers, Folia-compatible multi-threaded suites like [[argus-minecraft-anticheat]] (RTSBlood) that combine speed, fly, and killaura checks with local Ollama-powered AI chat filtering, an MCP server interface, and a companion 'CheatTest' Fabric mod to simulate cheats (source: wiki/sources/descriptions/RTSBlood__argus-minecraft-anticheat.md), and client-side Minecraft Forge 1.8.9 mods like [[luisrenatomkt-anticheatdetector]] that model nearby players and analyze packet stream heuristics on a separate thread to evaluate combat and movement behaviors (source: wiki/sources/descriptions/luisrenatomkt__AntiCheatDetector.md), and client-side and host-side BepInEx mods like [[badscoutwatcher]] that utilize C# and Harmony runtime patching to monitor multiplayer lobbies, validate player movements, scramble Steam IDs, and apply RPC shields in the game PEAK (source: wiki/sources/descriptions/Amjad611__BadScoutWatcher.md), and unified crossplay-aware server-side anti-cheat systems like [[crossguard]] that support both Minecraft Java and Bedrock Edition networks through GeyserMC and Floodgate integrations to detect combat, movement, duplication, and packet manipulation exploits (source: wiki/sources/descriptions/vibecodrr__crossguard.md), and open-source Minecraft Bedrock Edition behavior-pack anti-cheats like [[sentinel-anticheat]] (xCh4rL0ttEx) that utilize the native JavaScript Scripting API to implement real-time strike-and-flag checks for reach, rapid block-breaking, and chat spam (source: wiki/sources/descriptions/xCh4rL0ttEx__Sentinel-Anticheat.md), and Windows kernel-mode demonstration systems like [[anticheat-driver]] (spoon0x; kernel-mode anti-cheat driver paired with a user-mode game; implements driver blocklisting, stack-walking manual-map detection, DLL injection blocking, and handle privilege stripping via object registration callbacks) (source: wiki/sources/descriptions/spoon0x__anticheat_driver.md), and Windows x64 kernel-mode EDR and process protection frameworks like [[argus]] (daheung; C++ driver + user-mode agent; handle access restrictions, child process isolation, image load filtering, and policy-based threat detection using Sigma rules to audit registry, file, process, and thread operations) (source: wiki/sources/descriptions/daheung__Argus.md), and server-side screenshot validation systems like [[sparta-sscheck]] (vipclient; Pawn-based AMX Mod X plugin; prompts automated snapshots and monitors local player video and region-based color changes to detect transient overlay evasion on Counter-Strike 1.6 community servers) (source: wiki/sources/descriptions/vipclient__SPARTA-SSCheck.md), and decentralized, consensus-based anti-cheat frameworks like [[dlan]] (Talha-12462; built with Python and FastAPI, using distributed peer edge nodes and a majority-voting consensus mechanism to detect teleportation, speed hacks, aimbots, macro abuse, god mode, and packet replay attacks) (source: wiki/sources/descriptions/Talha-12462__dlan.md), and experimental server-side Minecraft Paper plugins like [[miniac-anticheat]] (JPalgo) that validate player movement against predicted vanilla physics models and intercept Netty packet pipelines to detect fly, speed, reach, and combat exploits (source: wiki/sources/descriptions/JPalgo__miniac-anticheat.md), and comprehensive educational security suites like [[internal-dll-game-hacking]] (JustinAngara) which concurrently implement a user-mode anti-cheat client (Argus) for detecting manual mapping, debugger attachment, and memory patches, backed by a kernel-mode driver and a custom HTTP server, alongside an offensive DLL hack to facilitate dual-sided security and evasion research (source: wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md), and passive client-side modding defenses like [[obscura-dayz]] (adelasia) which counters texture level of detail (LOD) bias terrain-flattening exploits in DayZ by keeping an invisible fullscreen overlay that turns solid white if coarse mipmaps are selected (source: wiki/sources/descriptions/adelasia__obscura.md), and custom server-side addons like [[mb-anticheat]] (lostluben; an open-source Garry's Mod server-side anti-cheat with client-side evidence tools, screenshot capturing, file extraction, and server-side aim/movement analysis) (source: wiki/sources/descriptions/lostluben__mb_anticheat.md), Windows client-side anti-cheat stacks like [[phalanx]] (5evenTeam; user-mode agent, optional read-only WDM kernel driver, signature-matching detection database, and Python telemetry collector) (source: wiki/sources/descriptions/5evenTeam__phalanx.md), and lightweight, user-space playtime verification and process detection SDKs like [[anti-cheat-sdk]] (djjrip; Rust; native Win32/macOS process enumeration, active-window focus tracking, SHA-256 binary integrity validation, and HMAC-SHA256 telemetry session signing to prevent AFK fraud and idle reward farming) (source: wiki/sources/descriptions/djjrip__anti-cheat-sdk.md).
*   **Analysis Framework:** Frameworks for analyzing anti-cheat systems.
*   **Detection: Wall Hack, Detection: Injection, Detection: Spoof Stack, Detection: ESP, Detection: Obfuscation:** Specific detection methods for these cheat types.
*   **Detection: Mobile root:** Mobile specific root detection.

*   **Battlefield 6 Cheat**: This cheat is designed for Battlefield 6 and requires a loaded driver for proper functionality, indicating potential anti-cheat bypass mechanisms. [[megaphistrainer-battlefield-6-cheat-download]] (source: wiki/sources/descriptions/Megaphistrainer__battlefield-6-cheat-download.md)
*   **Battlefield 6 Cheat**: This cheat is designed for Battlefield 6 and requires a loaded driver for proper functionality, indicating potential anti-cheat bypass mechanisms. [[megaphistrainer-battlefield-6-cheat-download]] (source: wiki/sources/descriptions/Megaphistrainer__battlefield-6-cheat-download.md)
*   **AI Anti-cheat for Osu!:** AI models that detect cheaters in rhythm games like osu! by analyzing replay files, utilizing Bi-LSTM models for high accuracy. (source: [[hyperastro-osuvendetta]])
*   **Server-Side AI Anti-Cheat:** Running machine learning models (e.g., CNNs, boosted trees) on the server to analyze player trajectories, coordinates, and view angles from demo files or tick-by-tick network streams without a client-side agent. For example, [[tick64]] processes 64-tick CS2 gameplay recordings and performs ray-casting visibility checks to identify aimbots and wallhacks (source: wiki/sources/descriptions/28errors__tick64.md).
*   **Server-Side Heuristics and Telemetry Auditing:** Auditing game state and match statistics on the server side using custom metrics and rule-based evaluation. For example, [[epicgames-api]] is a provider-neutral Node.js reference mock API and interactive dashboard featuring customizable heuristic scoring algorithms that evaluate player match statistics—including action rates, hit ratios, and headshot accuracy—to compute suspicious activity scores and flag anomalous telemetry behaviors for manual review (source: wiki/sources/descriptions/pharos-off__EpicGames-API.md).

## Protection Techniques
*   **Anti-Cheat Safe AI Tools**: Tools like HUDmind are designed to provide real-time AI assistance to players while remaining 100% passive and anti-cheat safe.
*   **Anti-Debugging:** Making it difficult for debuggers to attach to or analyze game processes.
*   **Obfuscation:** Obscuring game code and data to hinder reverse engineering. This includes techniques like Mixed boolean-arithmetic, Control Flow Flattening, Binary Packer, Anti Disassembly, Obfuscation Engine, and fixing VMP, Themida, OLLVM.
*   **Code Integrity:** Ensuring that game files and memory are not tampered with. This involves Page Protection, CLR Protection, Dump Fix, Encrypt Variable, and Lazy Importer.
*   **Driver Signature Enforcement:** On Windows, requiring kernel-mode drivers to be digitally signed, complicating the use of unsigned cheat drivers. This includes PatchGuard-related protections.
*   **Game Engine Protection:** Specific measures implemented within game engines (e.g., Unreal, Unity, Source) to deter hacking.
*   **Compile Time Protections:** Implementing security measures during the compilation process, which can include Anti-Cheat Programming techniques.
*   **Shellcode Engine & Tricks:** Using dynamic shellcode and advanced execution tricks to evade detection.
*   **Screenshot Anti-Cheat:** Capturing screenshots to verify legitimate gameplay and detect visual cheats.
*   **Binary Packer, CLR Protection, Anti Disassembly, Sample Unpacker:** Techniques for protecting and analyzing packed/obfuscated binaries. This includes commercial-grade code protectors and virtualizers like [[guitar-protector]] (shealtieltehumim-prog) which lifts native machine code into randomized bytecode executed by custom virtual machines, integrating metamorphic mutation, mixed-boolean-arithmetic (MBA) obfuscation, and heavy anti-debugging to secure compiled PE files (source: wiki/sources/descriptions/shealtieltehumim-prog__guitar-protector.md).
*   **Encrypt Variable, Lazy Importer:** Methods for protecting game data and code. This includes client-side memory masking toolkits like [[memward]] designed to mask variables in Unity/C# games with per-instance dynamic keys and checksums (source: wiki/sources/descriptions/amandykovxd__memward.md).
*   **Shellcode Engine & Tricks, Obfuscation Engine:** Advanced techniques for code obfuscation and execution.

## Analysis and Bypass
Reverse engineering and analysis frameworks are often used by cheat developers to understand anti-cheat mechanisms and develop bypasses. This creates a continuous cat-and-mouse game between anti-cheat developers and cheat creators. Anti-cheat analysis frameworks and open-source anti-cheat systems contribute to this ongoing research, including methods for stress testing anti-cheat systems.

### Resource Throttling and Mitigation
Intrusive anti-cheat clients running with high system privileges can consume significant CPU, disk I/O, and memory resources, leading to in-game stuttering and performance drops. To mitigate these performance issues, users and researchers employ specialized Windows utilities to restrict the anti-cheat resource footprint:
*   **EcoQoS and Thread Affinity Throttling:** Windows-based utilities target Tencent's Anti-Cheat Expert (ACE) / SGuard processes to lower scheduling, disk, and memory priorities. For instance, [[fuck-ace]] (moeskia) dynamically applies idle priority, last-logical-CPU affinity, and EcoQoS to SGuard processes (source: wiki/sources/descriptions/moeskia__fuckAce.md). Similarly, [[acethrottle]] (shiyi278314-eng) uses Windows Image File Execution Options (IFEO) and Task Scheduler background daemons to automatically and persistently limit SGuard64 resource footprint and boost game processes (source: wiki/sources/descriptions/shiyi278314-eng__ACEThrottle.md).
