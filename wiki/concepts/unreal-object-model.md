---
title: Unreal Object Model
kind: concept
topics: [game-engine, game-hacking, reverse-engineering]
sources:
  - wiki/sources/skills/game-engine.md
  - wiki/sources/descriptions/mikeroyal__Unreal-Engine-Guide.md
  - wiki/sources/descriptions/JanKXSKI__AssetTutorialPlugin.md
  - wiki/sources/descriptions/guttir14__UnrealDumper-4.25.md
  - wiki/sources/descriptions/gmh5225__ue4_cheat_engine.md
  - wiki/sources/descriptions/gmh5225__fortnite-virtual-offsets.md
  - wiki/sources/descriptions/gmh5225__fortnite-sigs.md
  - wiki/sources/descriptions/F0NDO__fortnite-sigs.md
  - wiki/sources/descriptions/gmh5225__Fortnite-SigsUpdatedEveryUpdate.md
  - wiki/sources/descriptions/gmh5225__fortnite-offsets.md
  - wiki/sources/descriptions/Trydos__fortnite-offsets.md
  - wiki/sources/descriptions/Android1337__Fortnite-Offsets.md
  - wiki/sources/descriptions/Zetolac__FortniteOffsetsAndSigs.md
  - wiki/sources/descriptions/ReallReaper__Fortnite-Offsets-Sigs-and-more.md
  - wiki/sources/descriptions/Spuckwaffel__UEDumper.md
  - wiki/sources/descriptions/Shhoya__Shh0yaUEDumper.md
  - wiki/sources/descriptions/gmh5225__Fortnite-Offset-dumper.md
  - wiki/sources/descriptions/gmh5225__Fortnite-VoyagerTF.md
  - wiki/sources/descriptions/gmh5225__Fortnite-Masterpasta-ihack-Source-Leak.md
  - wiki/sources/descriptions/gmh5225__Fortnite-Leak5.md
  - wiki/sources/descriptions/gmh5225__UE-UnrealEngineSDK.md
  - wiki/sources/descriptions/cheat-engine__UnrealEngineTools.md
  - wiki/sources/descriptions/Zebratic__UE4Injector.md
  - wiki/sources/descriptions/Skengdo__ue4-processevent-intercept.md
  - wiki/sources/descriptions/Qemu-Gang__QemuUnrealDumper-4.25.md
  - wiki/sources/descriptions/JackBro__SmiteESPAimbot.md
  - wiki/sources/descriptions/Harrison1__unrealcpp.md
  - wiki/sources/descriptions/EpicGames__UnrealEngine.md
  - wiki/sources/descriptions/Encryqed__Dumper-7.md
  - wiki/sources/descriptions/TheHolyOneZ__Zircon-UE-Dumper.md
  - wiki/sources/descriptions/EZFNDEV__UEDumper.md
  - wiki/sources/descriptions/CorrM__Unreal-Finder-Tool.md
  - wiki/sources/descriptions/Glmour__ue-live-bridge.md
  - wiki/sources/descriptions/BobHUnrealTech__UnrealSDKDumper-4.25.md
  - wiki/sources/descriptions/BadBrojo__UEDumper-MemProcFS.md
  - wiki/sources/descriptions/myso-kr__hell-is-us-mod.md
  - wiki/sources/descriptions/Whaileee__H7ModEngine.md
  - wiki/sources/descriptions/AIN-sch__outlast-trials-cheat.md
  - wiki/sources/descriptions/Nelaric__UnrealModFramework.md
  - wiki/sources/descriptions/kaixenberg__pbz-hook.md
updated: 2026-12-30
confidence: high
---

# Unreal Object Model

Unreal Engine exposes a reflection-driven C++ object hierarchy. The official [[unreal-engine]] source tree (EpicGames; UObject/reflection, module layout, platform abstraction) is the authoritative upstream reference when validating dumper output or tracing version-specific layout changes. (source: wiki/sources/descriptions/EpicGames__UnrealEngine.md) Security and modding research targets **globals**, **UObject layout**, and **version-specific property offsets**—all branch-, build-, and platform-dependent. Apply [[research-rigor]] before generalizing signatures or SDK dumps across titles. (source: wiki/sources/skills/game-engine.md) Hands-on plugin tutorials such as [[asset-tutorial-plugin]] (JanKXSKI; custom UObject asset types with reflection + editor modules) illustrate how the same hierarchy surfaces in legitimate asset-pipeline extension—not only runtime SDK dumps. (source: wiki/sources/descriptions/JanKXSKI__AssetTutorialPlugin.md)

## Core hierarchy

```
UObject → UField → UStruct → UClass
UObject → AActor → APawn → ACharacter → APlayerCharacter
```

Reflected property offsets come from version-specific class metadata, not fixed constants.

## Reflection vs native layout

Unreal reflection exposes **annotated** members through `UProperty` / `FProperty` metadata; native-only members, padding, and object lifetime rules may sit outside the reflected schema. A dumper-generated SDK or Blueprint-visible layout is therefore not a complete C++ memory map—pair SDK output with disassembly, vtable analysis, or owned-build symbols before treating offsets as exhaustive. This is one lane on the broader [[engine-trust-boundaries]] map (metadata surface vs native execution). (source: wiki/sources/skills/game-engine.md)

## Key globals

| Symbol | Role |
|--------|------|
| `GUObjectArray` / `GObjects` | Registered UObject slots; lifecycle and reachability filtering still required |
| `GNames` / `FNamePool` | Name storage; layout and encryption vary by UE version |
| `GWorld` | Current `UWorld*` context |
| `GEngine` | Engine singleton |

External companions such as [[hell-is-us-mod]] (myso-kr; Rust; Hell Is Us **hiumod**) attach out-of-process, scan for `FNamePool`/`GEngine`, then walk **UObject** reflection to resolve gameplay fields **by name** instead of publishing fixed offsets—useful for live overlay state on offline titles without SDK injection or on-disk mods. (source: wiki/sources/descriptions/myso-kr__hell-is-us-mod.md) Title-specific in-process UE5 runtimes such as [[pbz-hook]] (kaixenberg; *Phantom Blade Zero*; DirectX 12 overlay; Unreal Engine reflection and SDK dump; game-thread function calls; hot-reloaded trainer plugins via `version.dll`) sit beside dumpers when the goal is live overlay and plugin control on one shipped title rather than generic SDK generation. (source: wiki/sources/descriptions/kaixenberg__pbz-hook.md)

## UObject memory layout (typical)

Common fields include vtable, flags, internal index, class pointer, name, and outer pointers. **Order, packing, and presence are build-specific.** Encrypted or pooled name tables (e.g. Valorant, Fortnite) need per-title decrypt paths—see [[valorant-fnamepool]], [[fortnite-fnameentry]]. Title-specific vtable/index offset dumps such as [[fortnite-virtual-offsets]] (Fortnite; `GetPlayerViewPoint`, `ProcessEvent`, `LineOfSightTo`, camera helpers; text-only) document per-build virtual dispatch slots for hook and call-site RE beside full SDK dumpers. (source: wiki/sources/descriptions/gmh5225__fortnite-virtual-offsets.md)

## ProcessEvent dispatch

`UObject::ProcessEvent` is the reflection dispatch path for Blueprint/native `UFunction` calls on live instances. Internal instrumentation often targets it after SDK generation—compact hook libraries such as [[ue4-processevent-intercept]] (Skengdo; VMT shadowing instead of direct vtable patches; hook lifecycle designed to reapply as objects are recreated; example captures/modifies gameplay-related calls; UE4 RE and game security research) sit beside vtable offset dumps when studying Unreal call flow. (source: wiki/sources/descriptions/Skengdo__ue4-processevent-intercept.md)

## SDK generation workflow

Before injecting dumpers or publishing offsets, baseline engine branch, game build/hash, platform/ABI, and stripping/symbol availability on the [[engine-trust-boundaries]] metadata surface. (source: wiki/sources/skills/game-engine.md)

1. Identify UE version from binary signatures or strings
2. Inject [[dumper-7]] (Encryqed; C++ UE4/UE5 SDK generator; in-process DLL; locates engine structures/offsets; emits C++ headers for RE/modding; configurable offset overrides; [SDK Dump for all of UE4 and UE5]) (source: wiki/sources/descriptions/Encryqed__Dumper-7.md), run multi-format runtime reflection toolkit [[zircon-ue-dumper]] (TheHolyOneZ; UE 4.22–5.7; live/minidump/disk/static PE; dynamic offset derivation; cross-build diffing; SDK/USMAP/IDA/Ghidra/BN/Frida/Python/ReClass; [SDK Dump]) (source: wiki/sources/descriptions/TheHolyOneZ__Zircon-UE-Dumper.md), or live-script via UE4SS into the running process — external live-control bridges such as [[ue-live-bridge]] (Glmour; UE4SS Lua mod + Python driver; append-only JSONL IPC; property read/write and UFunction calls with verified CONFIRMED/FALSE_SUCCESS write verdicts; MCP for agent automation) drive the same [[unreal-object-model]] surface from outside the process without engine source changes. (source: wiki/sources/descriptions/Glmour__ue-live-bridge.md) UE4-specific injection PoCs such as [[ue4-injector]] (Zebratic; C++; legacy UE4 vulnerability for shellcode/DLL load into target game processes; security research into UE4 process-injection vectors and AC implications) document engine-specific inject paths beside generic dumper workflows. (source: wiki/sources/descriptions/Zebratic__UE4Injector.md)
3. Output C++ headers with UObject hierarchy (`UObject`, `FName`, `UClass`, `UFunction`, `UProperty`)
4. Alternatives: all-in-one UE dumper/editor such as [[uedumper]] (Spuckwaffel; C++; ImGui; UE 4.19–5.3; SDK generation, structure dump, runtime browse; [SDK Dump]) (source: wiki/sources/descriptions/Spuckwaffel__UEDumper.md), MemProcFS-backed UE dumper/editor forks such as [[uedumper-memprocfs]] (BadBrojo; C++; ImGui; UE 4.19–5.2; SDK generation, class browsing, live R/W via MemProcFS/LeechCore backends; external physical-memory path; [SDK Dump]) (source: wiki/sources/descriptions/BadBrojo__UEDumper-MemProcFS.md), injection-based SDK dumpers such as [[ezfndev-uedumper]] (EZFNDEV; C++; object name extraction, offset discovery, header generation; automated offset finding; version limitations noted; [SDK Dump]) (source: wiki/sources/descriptions/EZFNDEV__UEDumper.md), runtime discovery + SDK utilities such as [[unreal-finder-tool]] (CorrM; C++; `GNames`/`GObjects` discovery, instance dumping, SDK generation; ImGui UI; kernel-assisted memory R/W; per-engine configuration profiles; [SDK View]) (source: wiki/sources/descriptions/CorrM__Unreal-Finder-Tool.md), version-targeted UE4 dumpers such as [[shh0yauedumper]] (Shhoya; C++; process memory + pattern scan + engine structure parse; names/objects/SDK headers; configuration-driven UE4 version handling; [SDK Dump]) (source: wiki/sources/descriptions/Shhoya__Shh0yaUEDumper.md), external C++ dumpers such as [[unrealdumper-4-25]] (pattern-scan `GObjects`/`GNames`; no inject), compilable UE4.23–4.27 SDK generators such as [[unrealsdkdumper-4-25]] (BobHUnrealTech; C++; dependency-aware class ordering, identifier sanitization, `sdk.h` + SDK folder output; wide-character Chinese name handling; [SDK Dump for UE 4.23 - 4.27]) (source: wiki/sources/descriptions/BobHUnrealTech__UnrealSDKDumper-4.25.md), virtualized QEMU/memflow UE4.25 dumpers such as [[qemu-unrealdumper-4-25]] (Qemu-Gang; port of UnrealDumper-4.25; object arrays/name pools/engine offsets; per-game configuration; UE SDK Dump By QEMU) (source: wiki/sources/descriptions/Qemu-Gang__QemuUnrealDumper-4.25.md), modular Frida dumps such as [[ts-ue4dumper]], live explorers such as [[unrealengine4-swissknife]] (source: wiki/sources/descriptions/guttir14__UnrealDumper-4.25.md) official Cheat Engine Lua scripts such as [[unreal-engine-tools]] (UEInfoScanner + UEInfoStructureDissect; auto-discovers `GNames`/`GObjects`/`UObject`/`UClass`/`FProperty` across UE4/UE5 via memory scan, vtable checks, and signature probing without injection; Structure Dissect with FName-to-string custom type) sit in the same no-inject interactive explorer lane. (source: wiki/sources/descriptions/cheat-engine__UnrealEngineTools.md) UE4-aware Cheat Engine frameworks such as [[ue4-cheat-engine]] (Android; memory scan, `GObject` enumeration, `UProperty` traversal, SDK generation) sit in the same interactive explorer lane. (source: wiki/sources/descriptions/gmh5225__ue4_cheat_engine.md) Pre-collected UE4/UE5 SDK header kits such as [[ue-unreal-engine-sdk]] (gmh5225; class/struct layouts + function signatures for injected internal cheats/mods) complement live dumpers when a title-specific regen is unnecessary. (source: wiki/sources/descriptions/gmh5225__UE-UnrealEngineSDK.md)

Pattern scanners such as [[patternsleuth]] often precede dumpers for address discovery on protected builds. Per-title IDA-style signature collections such as [[fortnite-sigs]] (Fortnite; `GObjects`, `GNames`, `ProcessEvent`, player-controller entry points; gmh5225; build-specific refresh) document byte patterns for locating globals and dispatch helpers when full SDK dumpers are impractical. (source: wiki/sources/descriptions/gmh5225__fortnite-sigs.md) Compact plain-text Fortnite sig feeds such as [[f0ndo-fortnite-sigs]] (F0NDO; world/name-pool/event-dispatch/visibility/aiming patterns; updater-pipeline friendly) offer a lightweight alternative when tooling only needs fast offset relocation. (source: wiki/sources/descriptions/F0NDO__fortnite-sigs.md) Per-patch signature maintenance such as [[fortnite-sigs-updated-every-update]] (Fortnite; Season 2 Chapter 3+; `UWorld`, `GObjects`, `FnFree`, `GetNameByIndex`; pattern-mask notation; gmh5225) tracks UE global churn across Fortnite updates. (source: wiki/sources/descriptions/gmh5225__Fortnite-SigsUpdatedEveryUpdate.md) Curated per-build offset tables such as [[fortnite-offsets]] (Fortnite; player entities, camera, bone arrays, weapons, engine globals; gmh5225) supply ready-made UE4 structure addresses for external and internal tooling when a full SDK regen is unnecessary. (source: wiki/sources/descriptions/gmh5225__fortnite-offsets.md) Minimal JSON offset feeds such as [[trydos-fortnite-offsets]] (Trydos; engine pointers, entity/camera/weapon fields; data-only JSON for downstream tooling) offer a lightweight alternative when consumers only need current layout constants. (source: wiki/sources/descriptions/Trydos__fortnite-offsets.md) Historical Fortnite offset dumps such as [[android1337-fortnite-offsets]] (Android1337; cheat/RE tooling offsets; upstream repo offline; README-listed reference) sit in the same per-build layout lane when mirrors vanish. (source: wiki/sources/descriptions/Android1337__Fortnite-Offsets.md) Compact combined offset+signature maintenance repos such as [[fortnite-offsets-and-sigs]] (Zetolac; C++ pattern-scan examples, global offset notes, address derivation and string-decryption helpers; signature-based relocation after patches) bundle runnable discovery code beside static tables when globals churn per Fortnite build. (source: wiki/sources/descriptions/Zetolac__FortniteOffsetsAndSigs.md) Header-only Fortnite offset + signature reference repos such as [[fortnite-offsets-sigs-and-more]] (ReallReaper; UE pointer chains and gameplay structure constants for external tooling integration) offer a minimal C/C++ feed when a full maintenance repo is unnecessary. (source: wiki/sources/descriptions/ReallReaper__Fortnite-Offsets-Sigs-and-more.md) Live-process Fortnite offset dumpers such as [[fortnite-offset-dumper]] (gmh5225; regex-cleaned class names; hierarchical offset definitions from the running game) automate that layout refresh when static tables lag a patch. (source: wiki/sources/descriptions/gmh5225__Fortnite-Offset-dumper.md) External Fortnite clients such as [[fortnite-voyagertf]] (VoyagerTF; ESP / aimbot / game-state reads via out-of-process UE client memory) illustrate how those globals and actor layouts feed RPM-based cheat features without in-process SDK injection. (source: wiki/sources/descriptions/gmh5225__Fortnite-VoyagerTF.md) Leaked internal Fortnite samples such as [[fortnite-masterpasta-ihack-source-leak]] (Masterpasta / iHack; direct UObject-array iteration; bone-matrix projection; `GetViewpoint` camera-space math for engine-rendered ESP) show the in-process mirror of that actor/camera workflow. (source: wiki/sources/descriptions/gmh5225__Fortnite-Masterpasta-ihack-Source-Leak.md) Leaked Fortnite SDK+hook bases such as [[fortnite-leak5]] (gmh5225; described as the basic source INFARCTED.CC builds on; SDK generation + hooking) illustrate upstream internal scaffold reuse across Fortnite cheat lineages. (source: wiki/sources/descriptions/gmh5225__Fortnite-Leak5.md) Legacy UE3 internal samples such as [[smite-esp-aimbot]] (JackBro; Smite; reverse-engineered SDK header set + hook helpers for UE3-era structures; target acquisition and ESP drawing; game-specific pointer quirks; learner reference base for older UE3 titles) illustrate pre-UE4 object/layout work when modern `GObjects`/`GNames` dumpers do not apply. (source: wiki/sources/descriptions/JackBro__SmiteESPAimbot.md) Shipped-title UE3 **mod engines** such as [[h7-mod-engine]] (*Heroes VII* v2.2.1; dinput8 proxy + signature-scoped runtime reflection; Lua 5.4 object R/W, UnrealScript calls, intercept/override hooks, events/timers—no on-disk game patches) offer scriptable in-process control beside leak-style SDK scaffolds. (source: wiki/sources/descriptions/Whaileee__H7ModEngine.md) Modern secure modding environments such as [[unrealmodframework]] (Nelaric; Native C++20 SDK and Blueprint behavior integration via embedded Wasmtime WebAssembly; explicit package admission and permission boundaries) offer structured sandboxed extension in contrast to unconstrained mod loading frameworks. (source: wiki/sources/descriptions/Nelaric__UnrealModFramework.md)

Shipped-title UE **4.27** SDK corpora such as [[outlast-trials-cheat]] (AIN-sch; *The Outlast Trials*; automated dumper C++ headers/stubs, JSON offset mappings, GObject listings, PE notes for the Windows client—paired with EAC EOS client RE in the same repo) illustrate a version-locked SDK baseline when studying EAC-protected UE4 builds. (source: wiki/sources/descriptions/AIN-sch__outlast-trials-cheat.md) Curated UE tooling indexes such as [[unreal-engine-guide]] complement these SDK workflows for developers building engine literacy before title-specific RE. (source: wiki/sources/descriptions/mikeroyal__Unreal-Engine-Guide.md) Standalone UE4 C++ lesson collections such as [[unrealcpp]] (Harrison1; many small projects covering actors, cameras, input, and components) offer compile-as-reference gameplay samples for reading engine patterns before SDK dumps or hook placement. (source: wiki/sources/descriptions/Harrison1__unrealcpp.md)

## Related

[[engine-trust-boundaries]] · [[unreal-engine]] · [[dumper-7]] · [[zircon-ue-dumper]] · [[source-netvars]] · [[il2cpp]] · [[patternsleuth]] · [[source2gen]] · [[valorant-dumper]] · [[uedumper]] · [[uedumper-memprocfs]] · [[ezfndev-uedumper]] · [[shh0yauedumper]] · [[unrealdumper-4-25]] · [[unrealsdkdumper-4-25]] · [[qemu-unrealdumper-4-25]] · [[unreal-engine-tools]] · [[ue-unreal-engine-sdk]] · [[ue4-cheat-engine]] · [[ue4-injector]] · [[ue4-processevent-intercept]] · [[ue-live-bridge]] · [[unreal-engine-guide]] · [[unrealcpp]] · [[asset-tutorial-plugin]] · [[fortnite-virtual-offsets]] · [[fortnite-sigs]] · [[f0ndo-fortnite-sigs]] · [[fortnite-sigs-updated-every-update]] · [[fortnite-offsets]] · [[trydos-fortnite-offsets]] · [[android1337-fortnite-offsets]] · [[fortnite-offsets-and-sigs]] · [[fortnite-offsets-sigs-and-more]] · [[fortnite-offset-dumper]] · [[fortnite-voyagertf]] · [[fortnite-masterpasta-ihack-source-leak]] · [[fortnite-leak5]] · [[smite-esp-aimbot]] · [[h7-mod-engine]] · [[hell-is-us-mod]] · [[pbz-hook]] · [[research-rigor]] · [[unrealmodframework]] · [[overviews/game-engine]] · [[overviews/game-hacking]]
