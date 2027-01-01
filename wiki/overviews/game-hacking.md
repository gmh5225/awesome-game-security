---
title: Game Hacking
kind: overview
topics: [game-hacking]
sources:
  - wiki/sources/skills/game-hacking.md
  - wiki/sources/README-categories.md
  - wiki/sources/descriptions/JourneymanImagine__hacks-arizona-rp-2026.md
  - wiki/sources/descriptions/Lazaer-YZY__ds3-recomp.md
  - wiki/sources/descriptions/ChampionWarblere__mvs-rbx-2026.md
  - wiki/sources/descriptions/gnkev__System-Monitor.md
  - wiki/sources/descriptions/ChampionWarblere__Violence-District-Helper-RBX.md
  - wiki/sources/descriptions/STS78721__SkywardTears.md
  - wiki/sources/descriptions/JaceG__ThorDex.md
  - wiki/sources/descriptions/Escanorrepo__VALORANT-RoomLens-contributors.md
  - wiki/sources/descriptions/devnolanfr__get-fortnite-dawn.md
  - wiki/sources/descriptions/StitchCarpenterDone__counter-strike-2-software-2026.md
  - wiki/sources/descriptions/Harborclaamend__gta-5-online-tool-2026.md
  - wiki/sources/descriptions/aeyakovenko__lean-svm-jit.md
  - wiki/sources/descriptions/Lunat1q__PatNagle.md
  - wiki/sources/descriptions/uzi4you1__Autochess.md
  - wiki/sources/descriptions/neoru-droid__valheim-mod-ru.md
  - wiki/sources/descriptions/MmAllocateIndependentPages__despair-menu.md
  - wiki/sources/descriptions/PEVsufferer__ViceSuite.md
  - wiki/sources/descriptions/mytechnotalent__MAC-Hacking.md
  - wiki/sources/descriptions/mytechnotalent__Atari-Hacking.md
  - wiki/sources/descriptions/mytechnotalent__kENGINE-Hacking.md
  - wiki/sources/descriptions/hammackj__eqwire.md
  - wiki/sources/descriptions/ozandurmus__KMA.md
  - wiki/sources/descriptions/rebroin111__KazyalCheat.roblox.visuals.md
  - wiki/sources/descriptions/Eizovoid__gta-vi-ps5-patches.md
  - wiki/sources/descriptions/Tinkes-Productions__Zazam.md
  - wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md
  - wiki/sources/descriptions/Coslly__Rensen-Public.md
  - wiki/sources/descriptions/namazso__linux_injector.md
  - wiki/sources/descriptions/strimpel1__x64-game-hacking-guide.md
  - wiki/sources/descriptions/SynapticASYNC__Patchdonis.md
  - wiki/sources/descriptions/pcostabuxeda-crypto__trainer-lab.md
  - wiki/sources/descriptions/0x000NULL__gta6-save-editor.md
  - wiki/sources/descriptions/Maxello1__kerosene-cheat-deck.md
  - wiki/sources/descriptions/Buxingzhou__NeoRaven-B2.6-fixed-oldAndroid.md
  - wiki/sources/descriptions/derfasx8-ops__apex-ipa-cheat.md
  - wiki/sources/descriptions/UmmItKin__ELgo.md
  - wiki/sources/descriptions/Code-Leafy__Roblox-MCP.md
  - wiki/sources/descriptions/hohohoh228__x3d.md
  - wiki/sources/descriptions/djo755__JAGWAR-RoadMap.md
  - wiki/sources/descriptions/Levqro__genshin-impact-cheat.md
  - wiki/sources/descriptions/Cheesedigg__one-click-trainer.md
  - wiki/sources/descriptions/maxk2799__vanillaclientmac.md
  - wiki/sources/descriptions/3oFiz4__Ripple.md
  - wiki/sources/descriptions/SeniorCppDeveloper__Cs2CheatCppExternal.md
  - wiki/sources/descriptions/AnarchDevelopment__AzyreDll.md
  - wiki/sources/descriptions/Benyahya7__ai-cheat-engine.md
  - wiki/sources/descriptions/hypnotized1337__Cs2_Walkbot_Pasta.md
  - wiki/sources/descriptions/h1meji__SpongeCC.md
  - wiki/sources/descriptions/17wss__Anti_cheat.md
  - wiki/sources/descriptions/Northgreswell__cs2-external-cheat-2026.md
  - wiki/sources/descriptions/tweak-for-me__impulse.md
  - wiki/sources/descriptions/gyatstian__knightmare.md
  - wiki/sources/descriptions/firmanjml__deckforge.md
  - wiki/sources/descriptions/bobobebra__game-hack-menu.md
  - wiki/sources/descriptions/Rakanrkk__LeonidaSub.md
  - wiki/sources/descriptions/luaraph__LifeInPrison.md
  - wiki/sources/descriptions/FlickLul__SquareLight---Phonk-Chess-Roblox-Hack-Exploit.md
  - wiki/sources/descriptions/reveny__Android-Injector.md
  - wiki/sources/descriptions/mytechnotalent__Hacking-Atari-C.md
  - wiki/sources/descriptions/kill-cen__rusted-warfare-toolkit.md
updated: 2027-01-01
confidence: high
---

Game hacking involves modifying game code or data to achieve unintended behavior, often for competitive advantage. This field encompasses a wide range of techniques, from simple memory editing to complex reverse engineering and exploit development.

## Core Hacking Techniques
*   **Memory Editing:** Modifying values in a game's runtime memory (e.g., health, ammo, coordinates). Title-specific kits such as [[entities/rusted-warfare-toolkit]] (kill-cen/rusted-warfare-toolkit) scan, rewrite, and freeze numeric values in the *Rusted Warfare* process with Windows ctypes tools and cover Android and emulator builds with a Frida script, then pair that inspection lane with an economy-integrity guard. (source: wiki/sources/descriptions/kill-cen__rusted-warfare-toolkit.md)
*   **Reverse Engineering (RE Tools):** Analyzing compiled game binaries to understand their logic and identify vulnerabilities. This often involves specialized RE tools like disassemblers, debuggers, and decompilers. Techniques include handling [[concepts/mixed-boolean-arithmetic]], fixing protections like VMP, Themida (using dynamic unpackers like [[entities/unpackthemida]] and [[entities/unlicense]]), and OLLVM.
*   **Packet Sniffing & Manipulation:** Intercepting and altering network traffic between the game client and server to exploit network protocols or desynchronize game state. This includes tools for packet capture and parsing. Passive parsers like [[entities/eqwire]] capture game network traffic live or offline to extract game data (items, recipes, tasks, spawn locations) into local SQLite databases. (source: wiki/sources/descriptions/hammackj__eqwire.md)
*   **Code Injection:** Injecting custom code into a running game process to modify its behavior. For example, [[entities/internal-dll-game-hacking]] (JustinAngara) provides an educational C++ suite featuring a DirectX 11 internal cheat (Neoptolemus) and a manual map loader (Hermes) alongside user-mode anti-cheat (Argus) and a kernel-mode driver to demonstrate both offensive internal injection techniques and defensive mitigations. (source: wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md) On Linux systems, tools like [[entities/linux-injector]] (namazso) bypass standard `ptrace` attachment detectors and restrictions by using `/proc/<pid>/mem` virtual memory writes to hijack active `libc` function execution and load shared libraries directly through `memfd` streams. (source: wiki/sources/descriptions/namazso__linux_injector.md) Cross-platform user-mode solutions like [[entities/x3d]] combine Windows DLL injection with Linux-specific direct memory reading/writing, offering a unified terminal-style menu interface using system-native Win32 GDI and GTK3. (source: wiki/sources/descriptions/hohohoh228__x3d.md) In JVM-based games like Minecraft, injection can occur at the runtime bytecode level using the Java Attach API to dynamically load agents that use ASM for in-memory patching, as demonstrated by [[entities/vanillaclientmac]] on macOS and cross-platform setups. (source: wiki/sources/descriptions/maxk2799__vanillaclientmac.md) On rooted Android, GUI injectors such as [[entities/android-injector]] (reveny) load native `.so` libraries into a selected running app process via a ptrace attach path, with optional package-name spoofing. (source: wiki/sources/descriptions/reveny__Android-Injector.md)
*   **Debugging and [[concepts/dynamic-binary-instrumentation]] (DBI):** Using debuggers and instrumentation frameworks (e.g., Frida) to analyze and manipulate game execution at runtime.
*   **Launcher Abuser:** Exploiting vulnerabilities or features in game launchers to bypass security measures or inject cheats.
*   **Driver Signature Enforcement Bypass:** Techniques to load unsigned drivers into the kernel, often used by kernel-mode cheats.
*   **Kernel Explorers:** Utilizing tools like [[overviews/windows-kernel]] and [[concepts/linux-kernel]] to inspect and interact with the operating system kernel for advanced hacking.
*   **Mobile & macOS Hacking:** Specific techniques for Android (e.g., Magisk, Xposed, Frida hooking ART/syscalls, Android Terminal Emulator, Android File Explorer, Android Memory Explorer, Android Application CVE, Android Kernel CVE, Android Bootloader Bypass, Android Key Attestation, IoT / Smart devices, Android ROM, Android Device Trees, Android Kernel Source, Android Root, Android Kernel driver development, Android Kernel Explorer, Android Kernel Driver, Android Network Explorer, Cellular / SIM, Android memory loading), iOS (e.g., jailbreak), and macOS Apple Silicon ARM64 (e.g., [[entities/mac-hacking]] covering C++ fundamentals, ARM64 assembly, Ghidra/LLDB dynamic/static patching, and Mach-O code-signing). (source: wiki/sources/descriptions/mytechnotalent__MAC-Hacking.md)
*   [[overviews/dma-attack]]: Direct Memory Access attacks involving hardware devices to read/write game memory directly, bypassing OS protections.
*   **Roblox Scripting and Exploits:** Utilizing client-side Lua script executors (like Delta) to run combat, movement, and visual enhancement scripts (such as [[entities/kazyalcheat-roblox-visuals]]) within Roblox environments (source: wiki/sources/descriptions/rebroin111__KazyalCheat.roblox.visuals.md). Script bypasses like [[entities/patchdonis]] target client-side Roblox anti-cheat frameworks (such as Adonis) by scanning the execution registry to terminate active threads and using garbage collection filters to locate and hook internal function tables (source: wiki/sources/descriptions/SynapticASYNC__Patchdonis.md). For terminal-based out-of-process script execution, [[entities/ripple]] employs an external process memory hook and cached Luau bytecode patching to run custom scripts within high-privilege contexts (source: wiki/sources/descriptions/3oFiz4__Ripple.md). For AI-assisted reverse engineering and execution, [[entities/roblox-mcp]] bridges external LLM agents directly to live Roblox executors using Model Context Protocol to decompile scripts, inspect remotes, and serialize live game states with 99.9% bytecode recovery (source: wiki/sources/descriptions/Code-Leafy__Roblox-MCP.md). A title-specific example is [[entities/lifeinprison]] (LIP Menu), a Luau executor overlay for Roblox *Life in Prison* with ESP, aim assistance, movement tools, and claimed local anti-cheat interference (source: wiki/sources/descriptions/luaraph__LifeInPrison.md).
*   **GTA VI Save Editors**: Save game editors for Grand Theft Auto VI that allow decryption and modification of save files, such as the web-based [[entities/starocean101-grand-theft-auto-6-game-save-editor-]] (source: wiki/sources/descriptions/Starocean101__Grand-theft-auto-6-game-save-editor-.md) and the in-browser, cryptographically verified [[entities/gta6-save-editor]] which handles white-box AES-256-CTR, LZ4, JSAV decoding, and game checksums (source: wiki/sources/descriptions/0x000NULL__gta6-save-editor.md).
*   **Browser HTML5 cheat menus:** Paste-in JavaScript panels such as [[entities/game-hack-menu]] load from the Chrome DevTools console or a `javascript:` URL, inject a draggable on-page overlay, and wrap or replace game methods for client-side state changes on titles such as 2048, Chrome Dino, Cookie Clicker, Agar.io, and Slither.io. Reload restores vanilla play. (source: wiki/sources/descriptions/bobobebra__game-hack-menu.md)

## Types of Cheats
Common game cheats include:
*   **Battlefield 6 Cheat**: This cheat features an external overlay with player ESP, aimbot, and radar, along with recoil/spread control and loot/vehicle markers. It runs on Windows 10/11 x64 for EA App/Steam versions of Battlefield 6. [[entities/megaphistrainer-battlefield-6-cheat-download]] (source: wiki/sources/descriptions/Megaphistrainer__battlefield-6-cheat-download.md)
*   **GTA 5 Online Tool**: A companion tool that offers planning and notes functionalities, alongside advanced hacking features like Wallhack, Fly Hack, and No Recoil. Implemented in Python, PHP, and Lua. [[entities/harborclaamend-gta-5-online-tool-2026]] (source: wiki/sources/descriptions/Harborclaamend__gta-5-online-tool-2026.md)
*   **Aimbots:** Automatically target enemies. For example, the [[entities/rajsharmafullstackdev-ops-cs2-cheat-esp-aimbot|cs2-cheat-esp-aimbot]] provides Aimbot functionality (source: wiki/sources/descriptions/rajsharmafullstackdev-ops__cs2-cheat-esp-aimbot.md), while [[entities/rensen-public]] implements a smooth aim assist via simulated mouse events (source: wiki/sources/descriptions/Coslly__Rensen-Public.md).
*   **ESP (Extra Sensory Perception):** Displaying information about players or objects not normally visible (e.g., through walls). For example, the [[entities/rajsharmafullstackdev-ops-cs2-cheat-esp-aimbot|cs2-cheat-esp-aimbot]] provides ESP features (source: wiki/sources/descriptions/rajsharmafullstackdev-ops__cs2-cheat-esp-aimbot.md), [[entities/rensen-public]] provides ESP rendering using view matrix transformations (source: wiki/sources/descriptions/Coslly__Rensen-Public.md), [[entities/apex-ipa-cheat]] renders an ESP overlay over iOS games using Unreal Engine 4 pattern scanning and Metal-based UI rendering (source: wiki/sources/descriptions/derfasx8-ops__apex-ipa-cheat.md), [[entities/cs2cheatcppexternal|Cs2CheatCppExternal]] delivers player ESP and aim assistance on Counter-Strike 2 using Win32 memory APIs and a transparent GDI overlay (source: wiki/sources/descriptions/SeniorCppDeveloper__Cs2CheatCppExternal.md), and [[entities/cs2-external-cheat-2026|cs2-external-cheat-2026]] implements player skeleton rendering and custom overlays in C for Counter-Strike 2 without code injection, using a stream-proof capture mask (source: wiki/sources/descriptions/Northgreswell__cs2-external-cheat-2026.md).
*   **Speedhacks:** Altering game speed for unfair movement advantages.
*   **Dune Awakening Helper**: An undetected private cheat for Dune: Awakening, offering God Mode, infinite resources, flight, item spawning, and sandworm control. (source: wiki/sources/descriptions/InspectionFortresss__dune-awakenin-g-helper-2026.md)
*   **Wallhacks:** Rendering objects or players through solid surfaces.
*   **Triggerbots:** Automatically firing when an enemy is in the crosshair. For example, [[entities/elgo]] implements a C++ trigger bot alongside anti-flash, anti-smoke, bunny hopping, and radar hacks via direct out-of-process memory reads and writes (source: wiki/sources/descriptions/UmmItKin__ELgo.md).
*   **Valheim Mod RU**: A bilingual Cheat Engine table collection and graphical in-game cheat mod menu (Runic Shield of Valhalla) loaded via `version.dll` proxy injection for the survival game Valheim. [[entities/valheim-mod-ru]] (source: wiki/sources/descriptions/neoru-droid__valheim-mod-ru.md)
*   **Genshin Impact Cheat**: A Python-based direct memory manipulation tool utilizing `ctypes` to read and write Windows process memory under a Tkinter GUI, with built-in speed caps, smoothed movement, and throttled teleports to evade client-side anti-cheat checks. [[entities/genshin-impact-cheat]] (source: wiki/sources/descriptions/Levqro__genshin-impact-cheat.md)
*   **Game Automation and Pixel Bots:** Automating gameplay loops (such as fishing or routine actions) or providing external cognitive assistance (such as board tracking and Stockfish best-move suggestions) using computer-vision and pixel-scanning techniques without modifying game memory. For example, [[entities/patnagle]] implements an external, memory-free World of Warcraft fishing bot in C# using Avalonia UI and simulated Win32 inputs (source: wiki/sources/descriptions/Lunat1q__PatNagle.md), while [[entities/autochess|Autochess]] relies on real-time OpenCV, NumPy, and PIL window capture to reconstruct active chessboards externally and guide players without memory probes (source: wiki/sources/descriptions/uzi4you1__Autochess.md). [[entities/squarelight-phonk-chess-roblox-hack-exploit|SquareLight]] is a C# WinForms assistant for Phonk Chess on Roblox: it captures a user-selected board region, tracks occupancy and promotions from pixels, and suggests Stockfish moves with an always-on-top offline UI, without injecting into the game or editing process memory (source: wiki/sources/descriptions/FlickLul__SquareLight---Phonk-Chess-Roblox-Hack-Exploit.md). Browser games can skip the vision step: the userscript [[entities/knightmare|Knightmare]] reads the position from chess.com's own board object, runs Stockfish locally as WebAssembly, and can auto-play with humanized timing (source: wiki/sources/descriptions/gyatstian__knightmare.md). Alternatively, memory-based automation bots utilize DLL injection and low-level Win32 memory reads/writes to interact directly with the game client; for example, [[entities/kma]] (ozandurmus) is a C-based DLL injection and MMORPG bot framework for *Knight Online* featuring auto-battle, auto-looting, and auto-potion mechanics (source: wiki/sources/descriptions/ozandurmus__KMA.md), while external automation assistants like [[entities/cs2-walkbot-pasta|CS2 Walkbot Pasta]] employ read-only user-mode memory access and navigation-mesh routing to automate map traversal and game actions. (source: wiki/sources/descriptions/hypnotized1337__Cs2_Walkbot_Pasta.md)
*   **Packet Sniffer & Filter:** Tools for intercepting and manipulating game network traffic.
*   **Custom Launchers / Game Modification Tools:** Tools that allow users to launch modified versions of games or apply custom patches and alterations.

## Game Development Context
Understanding game development practices, including engine architecture, scripting, and asset management, is essential for both developing and defending against game hacks. Tools used in game development can often be repurposed for hacking or reverse engineering.

## Game Tools
Various tools assist in game hacking, ranging from generic reverse engineering suites (e.g., ida-pro, ghidra, [[entities/x64dbg]]) to game-specific utilities for asset extraction, memory scanning, and process manipulation.
*   **despair-menu**: A C++ Dear ImGui and DirectX 11 standalone/external menu base and transparent overlay designed for game modification tools and trainers with toggleable click-through behavior. [[entities/despair-menu]] (source: wiki/sources/descriptions/MmAllocateIndependentPages__despair-menu.md)
*   **Skyward Tears:** A collection of tools for game modification, custom launchers, and recompilation of game assets, potentially targeting Nintendo Switch titles. [[entities/skyward-tears|skyward-tears]] (source: wiki/sources/descriptions/STS78721__SkywardTears.md)
*   **VALORANT RoomLens:** An external Python/Qt on-screen OCR tool to capture and copy room codes without process memory or anti-cheat interaction. [[entities/valorant-roomlens-contributors]] (source: wiki/sources/descriptions/Escanorrepo__VALORANT-RoomLens-contributors.md)
*   **ViceSuite:** An open-source suite of six lightweight modding utilities (including an ASI plugin loader, trainer overlay, freecam, telemetry HUD, car radio dashboard, and GPU crash analyzer) designed for DirectX 12 games on 64-bit Windows. [[entities/vicesuite]] (source: wiki/sources/descriptions/PEVsufferer__ViceSuite.md)
*   **GTA VI PS5 Patches**: Curated library of PS Patch System XML definitions for GTA VI (PPSA38500) on PS5, enabling byte-level edits and inline x86-64 opcode payloads (e.g., FPS unlock, cheat-session fixes). [[entities/gta-vi-ps5-patches]] (source: wiki/sources/descriptions/Eizovoid__gta-vi-ps5-patches.md)
*   **Kerosene Cheat Deck**: An open-source C++17 ASI plugin and add-on for the Kerosene SDK that unlocks all 61 standard story-mode cheats in GTA VI by resolving memory signature offsets and automating phone inputs via ViceHook. [[entities/kerosene-cheat-deck]] (source: wiki/sources/descriptions/Maxello1__kerosene-cheat-deck.md)
*   **LeonidaSub**: A Rust in-process accessibility plugin for GTA VI offline story mode (build 1.0.2.1) that uses native calls and read-only memory probes at build-specific offsets to draw real-time subtitles and a police dispatch card, loaded via ViceHook or PengVIn. [[entities/leonidasub]] (source: wiki/sources/descriptions/Rakanrkk__LeonidaSub.md)
*   **Zazam**: An open-source, one-click game trainer and memory modification tool written in Rust/Tauri that automatically detects installed games, injects BepInEx plugins for Unity titles, and supports real-time memory scanning. [[entities/zazam]] (source: wiki/sources/descriptions/Tinkes-Productions__Zazam.md)
*   **One-click Trainer**: An open-source, engine-level Windows game trainer maker that automatically identifies a single-player game's engine (Unity, Unreal, Godot, GameMaker) to auto-generate cheats, supporting process injection, custom native bridges, and Cheat Engine table imports with built-in multiplayer anti-cheat safety checks. [[entities/one-click-trainer]] (source: wiki/sources/descriptions/Cheesedigg__one-click-trainer.md)
*   **Trainer Lab**: An open-source Windows game trainer and memory editor built with Rust, Tauri, TypeScript, and React that performs external memory operations (scans, pointer chains, AOB scans, freezing) without administrator privileges, integrating platform checks (Steam, Epic, GOG) to avoid anti-cheat attach. [[entities/trainer-lab]] (source: wiki/sources/descriptions/pcostabuxeda-crypto__trainer-lab.md)
*   **DeckForge**: A Decky Loader trainer platform for Steam/Proton games on the Steam Deck, with a React/TypeScript UI, Python bridge, and Rust memory engine that executes JSON trainer packages (value edit/freeze, reversible patches, sandboxed Lua, Cheat Engine-compatible Auto Assembler). [[entities/deckforge]] (source: wiki/sources/descriptions/firmanjml__deckforge.md)
*   **Impulse**: A Rust/GPUI Windows trainer front end that runs Wand (WeMod) trainers and Cheat Engine tables through the user's own Wand account and Cheat Engine install, with a dedicated injection/attachment agent, DLL overlay, and phone remote; Linux/Proton support is experimental. [[entities/impulse]] (source: wiki/sources/descriptions/tweak-for-me__impulse.md)
*   **AI Cheat Engine**: A Windows-based game memory scanner and editor driven by a local AI agent to search, narrow down, and freeze values in single-player games using natural language commands. [[entities/ai-cheat-engine|ai-cheat-engine]] (source: wiki/sources/descriptions/Benyahya7__ai-cheat-engine.md)
*   **NeoRaven B2.6 Fixed OldAndroid**: A custom Minecraft 1.8.9 Forge utility mod and cheat client using SpongePowered Mixin bytecode injection and featuring combat, movement, rendering modules, a Lua scripting engine, and ViaVersion compatibility. [[entities/neoraven-b2.6-fixed-oldandroid]] (source: wiki/sources/descriptions/Buxingzhou__NeoRaven-B2.6-fixed-oldAndroid.md)
*   **AzyreDll**: An internal C++ custom client and cheat SDK for Minecraft Bedrock Edition on Windows 10/11 featuring a DirectX 11 overlay via Dear ImGui, vtable hooking via MinHook, and integrated Luau scripting. [[entities/azyredll]] (source: wiki/sources/descriptions/AnarchDevelopment__AzyreDll.md)
*   **SpongeCC**: An injectable C++20 client for Minecraft 1.8.9 featuring a JNI and JVMTI bridge to locate the running JVM, custom platform mapping, native API hooking for a Dear ImGui overlay, and a Java method hooking framework. [[entities/spongecc]] (source: wiki/sources/descriptions/h1meji__SpongeCC.md)

## Educational Resources and Guides
Comprehensive tutorials, structured curricula, and guides that teach game-hacking theory, assembly language, debugging, and cheat development from the ground up:
*   **JAGWAR RoadMap**: An interactive, offline desktop learning roadmap for game hacking, reverse engineering, and anti-cheat research. [[entities/jagwar-roadmap]] (source: wiki/sources/descriptions/djo755__JAGWAR-RoadMap.md)
*   **x64 Game Hacking Field Guide**: A structured 106-lesson English tutorial series covering 64-bit game hacking, reverse engineering, x64dbg debugging, and Cheat Engine workflows. [[entities/x64-game-hacking-guide]] (source: wiki/sources/descriptions/strimpel1__x64-game-hacking-guide.md)
*   **Atari Hacking**: A step-by-step Atari 2600 assembly language and game hacking course covering Ghidra binary analysis, Stella debugger workflows, and dynamic byte patching. [[entities/atari-hacking]] (source: wiki/sources/descriptions/mytechnotalent__Atari-Hacking.md)
*   **Hacking Atari C**: A free 68-week Atari 2600 C course using cc65 and the Stella debugger, covering 6507/TIA hardware mapping, four original 4-kilobyte games, and cartridge byte-patch labs. [[entities/hacking-atari-c]] (source: wiki/sources/descriptions/mytechnotalent__Hacking-Atari-C.md)
*   **kENGINE-Hacking**: A defensive educational course and book on reverse engineering a custom first-person shooter game with Ghidra, lldb, and gdb, covering arm64 assembly, Mach-O binary layout analysis, branch patching, and custom save/demo file formats. [[entities/kengine-hacking]] (source: wiki/sources/descriptions/mytechnotalent__kENGINE-Hacking.md)
*   **AntiCheat Lab**: An educational 3D FPS arena game (C++17/Raylib) designed as an interactive security lab to demonstrate classic game hacking vectors (memory modification, texture wallhacks, and DLL injection) and their corresponding Win32 anti-cheat defenses. [[entities/anti-cheat-17wss]] (source: wiki/sources/descriptions/17wss__Anti_cheat.md)
