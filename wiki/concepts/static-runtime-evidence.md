---
title: Static–Runtime Evidence
kind: concept
topics: [reverse-engineering, anti-cheat]
sources:
  - wiki/sources/skills/reverse-engineering.md
  - wiki/sources/descriptions/HullaBrian__ttd-capa-cpp.md
  - wiki/sources/descriptions/vs-sr-dev__saturnkit.md
  - wiki/sources/descriptions/wivi514__Dead_Rising_2_Case_Zero_Xenon_Recomp.md
  - wiki/sources/descriptions/robbe1912__motorstorm-mv-recomp.md
  - wiki/sources/descriptions/MormonFTP-hub__gt5-recomp.md
  - wiki/sources/descriptions/mattgodbolt__pipeline-disasm.md
  - wiki/sources/descriptions/mattgodbolt__frogman.md
  - wiki/sources/descriptions/xshxdex98__OpenMCM2.md
  - wiki/sources/descriptions/dybeky__custos.md
  - wiki/sources/descriptions/Armatura-Create__spectra.md
  - wiki/sources/descriptions/TalhaMudo__NFSU2Recomp.md
  - wiki/sources/descriptions/Mag1cByt3s__mha2-remastered.md
  - wiki/sources/descriptions/fthomys__ReSettlered4.md
  - wiki/sources/descriptions/HanYolo1__timeLink.md
  - wiki/sources/descriptions/elkir0__sc2-android-recomp.md
  - wiki/sources/descriptions/gamboozino__ngbrecomp.md
  - wiki/sources/descriptions/gamboozino__ng2recomp.md
  - wiki/sources/descriptions/GreenieSparkles__COD6-NX.md
  - wiki/sources/descriptions/Coz-0__smo-recomp.md
  - wiki/sources/descriptions/zpp1103__smo-harmony.md
  - wiki/sources/descriptions/raulzrrs__letsgo-recomp.md
  - wiki/sources/descriptions/MaryNCRT__Ultimate-Mortal-Kombat-3-iOS-Decompiled.md
  - wiki/sources/descriptions/nefariousjosiah__WWE-SVR2009-RECOMP.md
  - wiki/sources/descriptions/iMrBurn__wwe12-pc.md
  - wiki/sources/descriptions/ElGuslml__GHWoR-Ultimate-Edition.md
  - wiki/sources/descriptions/formix__sre-re.md
  - wiki/sources/descriptions/Manya3084__SF33RDSXBRecompo.md
  - wiki/sources/descriptions/everettjf__copyapp.md
  - wiki/sources/descriptions/Jstar269__nakagawa-recomp.md
  - wiki/sources/descriptions/danielalves96__gow-pc-port.md
  - wiki/sources/descriptions/TheBozos__VP2S_Recomp.md
  - wiki/sources/descriptions/TheBozos__The_Lord_Of_The_Rings_The_Return_Of_The_King_Recomp.md
  - wiki/sources/descriptions/lagando__MKSM.md
  - wiki/sources/descriptions/valentderah__totk-pc-recomp.md
  - wiki/sources/descriptions/jmars125__xcx-recomp.md
  - wiki/sources/descriptions/AksharDP__xc2-recomp.md
  - wiki/sources/descriptions/Lucas-blip-png__dkb-pc-recomp.md
  - wiki/sources/descriptions/STS78721__MKW-THWOMP.md
  - wiki/sources/descriptions/XiONDiGiTaL__EmblemWeave.md
  - wiki/sources/descriptions/Elie-0066__SPR-Recomp-Project.md
  - wiki/sources/descriptions/jenissimo__bottleship.md
  - wiki/sources/descriptions/KamiKitsune420__bgt-decomp-tools.md
  - wiki/sources/descriptions/tamcdonald42__legacy-recreated.md
  - wiki/sources/descriptions/ILFforever__YW4Recomp.md
  - wiki/sources/descriptions/Revivedx__SavageWindRecomp.md
  - wiki/sources/descriptions/orca-zhang__unpack.md
  - wiki/sources/descriptions/marcelkimo778-afk__LodeStar-Recomp.md
  - wiki/sources/descriptions/STS78721__SUNHOUND.md
  - wiki/sources/descriptions/nvd123-YT__SwitchRecomp-Launcher.md
  - wiki/sources/descriptions/idontwannabe520__X-B-HD-android-port.md
  - wiki/sources/descriptions/AngeloAscheri__mario-tennis-fever-recomp.md
  - wiki/sources/descriptions/Lucas-blip-png__smg2-pc-recomp.md
  - wiki/sources/descriptions/Yokimitsuro__khdays-port.md
  - wiki/sources/descriptions/ibuhs__StrayiOS.md
  - wiki/sources/descriptions/denoflionsx__Aura.md
  - wiki/sources/descriptions/digitalpigskin__college-football-2004.md
  - wiki/sources/descriptions/PatrikScully__OpenSpidey.md
  - wiki/sources/descriptions/D4rkFl4sh__RBO-Rebuilt.md
  - wiki/sources/descriptions/leonardo-ferioli__NUE-Engine.md
  - wiki/sources/descriptions/USA-RedDragon__relift.md
  - wiki/sources/descriptions/rages4calm__BreathOfFire4PSXRecomp.md
updated: 2026-12-28
confidence: high
---

# Static–Runtime Evidence

Discipline for separating **static inference** (disassembly, decompilation, diffing, symbolic reachability) from **runtime evidence** (breakpoints, traces, hooks, observed calls) and labeling **protection-induced uncertainty** before drawing security conclusions. Pair with [[binary-evidence]] for question classification and [[research-rigor]] when README tool claims are generalized. (source: wiki/sources/skills/reverse-engineering.md)

## Baseline before interpretation

| Dimension | Why it matters |
|-----------|----------------|
| Artifact hash and provenance | Same filename ≠ same build; diff and offset claims require matched inputs |
| Format and architecture | PE/ELF/Mach-O, bitness, and ABI change calling conventions and layout |
| Tool and analysis configuration | Disassembler version, scripts, and decompiler settings alter recovered structure |
| Environment | OS build, integrity level, debugger presence, and VM/sandbox state affect anti-analysis paths |
| Observed addresses | File offset, RVA, and runtime VA must stay distinct—including relocation assumptions |

Record these fields on every report. A static graph or decompiled function is not proof the path executes under the tested environment. (source: wiki/sources/skills/reverse-engineering.md)

## Static vs runtime findings

| Evidence kind | Typical sources | Limit to state |
|---------------|-------------------|----------------|
| Static structure | Imports, strings, CFG, decompiler output, diff matches | Reachable or present in image ≠ invoked or security-relevant at runtime |
| Runtime observation | Breakpoint hit, trace, hook callback, memory snapshot | Coverage may be partial; instrumentation can alter timing and behavior |
| Protection interaction | Packer stub, VM handler, anti-debug branch | Recovered logic may be incomplete; label uncertainty explicitly |

Decompiler output is a **reconstruction**—validate types, names, prototypes, and boundaries against instructions and ABI constraints before treating pseudocode as ground truth. (source: wiki/sources/skills/reverse-engineering.md)

## Protection-induced uncertainty

Packing, virtualization, control-flow obfuscation, and anti-analysis checks change what static and dynamic tools can observe:

- Unpack/devirt stages may leave handler gaps or synthetic control flow.
- Anti-debug and environment checks can gate code behind conditions not met in the lab.
- Timing, integrity scans, and self-modifying regions can invalidate naive trace interpretation.

State which protections were identified, which recovery steps were applied, and which paths remain unexecuted or unrecovered. Obfuscation or anti-analysis behavior alone does not establish maliciousness or bypass feasibility—pair with [[binary-evidence]] question tables and corroboration rules.

## Reference-trace validation

Static recompilation projects such as [[jsrf-recomp]] (OG Xbox XBE→native macOS ARM64 via xboxrecomp) pair translated C output with an extensive diagnostics harness that validates behavior against reference emulator traces—illustrating how static translation claims should be corroborated with runtime or trace-aligned evidence before treating recompiled builds as faithful. (source: wiki/sources/descriptions/andeecollard__jsrf-recomp.md) [[college-football-2004]] (digitalpigskin; *NCAA Football 2004* static recompilation translating original Xbox x86 machine code into native C++ with Vulkan or D3D12 graphics on the XboxXBERecomp custom host runtime, SDL3 input/audio, hand-written function hooks, and automated regression testing; BYO legal copy) represents another x86 original Xbox static porting workflow. (source: wiki/sources/descriptions/digitalpigskin__college-football-2004.md) [[ngbrecomp]] (gamboozino; *Ninja Gaiden Black* XBE→native Linux/Windows/macOS; xboxrecomp lift plus custom kernel/audio/input/D3D→Vulkan runtime—not full-system emulation) shows the same lift-vs-HLE boundary when the goal is a playable native port with user-supplied disc assets rather than trace harnesses alone. (source: wiki/sources/descriptions/gamboozino__ngbrecomp.md) [[sf33rdsxbrecompo]] (Manya3084; *Street Fighter III: 3rd Strike*; **decompiled** OG Xbox game logic on x86-64 Linux/Windows via the 3s-decomp-ogxb pipeline—not an xboxrecomp XBE lift; C platform services, NV2A-style Vulkan/OpenGL draws, OpenAL XACT cues, SQLite saves, plus shader/stub generators and XBE/XDVDFS/disc readers; BYO disc) illustrates the decomp-to-native boundary: decompilation supplies structure, but fidelity claims still require labeling which draw, audio, and save paths match retail vs remain stubbed. (source: wiki/sources/descriptions/Manya3084__SF33RDSXBRecompo.md) [[saturnkit]] (vs-sr-dev; Python SH-2 analysis + static recomp to C++ with a C++20 Saturn hardware runtime for native PC ports) splits the same static/runtime boundary across analysis tooling and an embedded per-title port submodule model. (source: wiki/sources/descriptions/vs-sr-dev__saturnkit.md) Xbox 360 XenonRecomp ports such as [[dead-rising-2-case-zero-xenon-recomp]] (wivi514; Case Zero XBLA; XenonRecomp + XenosRecomp; kernel high-level emulation with **honest-failure stubs**; jump-table recovery + recompilation-pitfall documentation) and [[mcla-pc]] (Midnight Club: LA; XenonRecomp + Xenos→DXIL replay) show how partially implemented kernel/GPU runtime services must be labeled explicitly when static PPC translation outruns host emulation coverage. (source: wiki/sources/descriptions/wivi514__Dead_Rising_2_Case_Zero_Xenon_Recomp.md) [[motorstorm-mv-recomp]] (robbe1912; PS3 *MotorStorm: Monument Valley* WIP; static PPU/SPU translation via ps3recomp instead of full Cell emulation; **source-coverage auditing** with retail binaries and lift output kept local) illustrates the same uncertainty labeling for incomplete native ports aimed at preservation RE rather than finished gameplay. (source: wiki/sources/descriptions/robbe1912__motorstorm-mv-recomp.md) [[gt5-recomp]] (MormonFTP-hub; PS3 *Gran Turismo 5*; ps3recomp PPU/SPU lift to native Windows/Linux with Cell HLE, hand-written hot SPU natives, and D3D12/Vulkan RSX plus optional DLSS/FSR; BYO disc) shows how a more complete AAA static port still requires explicit labeling of which system services and GPU paths are translated vs emulated when fidelity is compared to RPCS3 reference runs. (source: wiki/sources/descriptions/MormonFTP-hub__gt5-recomp.md)

BBC Micro preservation rebuilds such as [[pipeline-disasm]] (mattgodbolt; annotated 6502 + BBC BASIC reassembly; baron toolchain; Python/Node disc compare; jsbeeb headless runs) treat **byte-identical disc and flux images** plus symbol dumps and execution traces as the baseline that every reassembly step must match—static disassembly claims are not accepted without that retail-aligned output check. (source: wiki/sources/descriptions/mattgodbolt__pipeline-disasm.md) [[frogman]] (same author; unreleased flip-screen platformer) adds **multi-stage VIA-timer XOR loaders** where static images stay opaque until decrypted stages are captured from jsbeeb memory dumps—another static-vs-runtime split for classic copy protection. (source: wiki/sources/descriptions/mattgodbolt__frogman.md)

16-bit DOS preservation RE such as [[sre-re]] (formix; *Solar Realms Elite* 0.994b Borland C++ 3.0 BBS door binary; Ghidra including headless export; **VROOMM overlay flattening** for static study; Python disassembly/string/call annotation; encrypted `.II` save decoders) transcribes turn-by-turn rules from decompiled logic but treats a **DOSBox workflow** that re-runs formulas against the retail executable as the gate before accepting recovered specs—static Ghidra output alone is not sufficient for game-rule claims. (source: wiki/sources/descriptions/formix__sre-re.md)

Win32 PE preservation workbenches such as [[legacy-recreated]] (tamcdonald42; *Septerra Core* 1.04; **M-HT SRW** static recompilation as a runnable behavioral oracle alongside Java Ghidra scripts that inventory functions, walk WinMain call graphs, apply types, and export decompiled C; MSVC/NASM builds and runtime patches for blit logging and presentation study; no bundled retail assets) pair static Ghidra recovery with a rebuilt executable baseline—label which engine behaviors are oracle-validated vs documentation-only before citing game-state or combat-registration claims. (source: wiki/sources/descriptions/tamcdonald42__legacy-recreated.md)

PC decompilation and porting projects such as [[openspidey]] (PatrikScully; *Spider-Man* 2000 PC; rebuilt in C++ using SDL3 and OpenGL for native execution on Windows and Linux while striving for instruction-matching equivalence with the original compiler) represent high-fidelity preservation work targeting classic PC-era commercial titles; separate lifted/decompiled logic from host OS/graphics API shims before evaluating engine behavior. (source: wiki/sources/descriptions/PatrikScully__OpenSpidey.md)

Windows PE32 relink harnesses such as xshxdex98/[[openmcm2]] (*Motocross Madness 2*; fixed-base MSVC 6.0 image; Ghidra export + assembly/link verification) keep **retail sections byte-for-byte** while selectively replacing routines with ported C that must match retail behavior; optional DirectDraw tracing compares renderer calls against the original path. (source: wiki/sources/descriptions/xshxdex98__OpenMCM2.md)

BGT/NVGT blind-audio-game toolkits such as [[bgt-decomp-tools]] (KamiKitsune420; Python) chain **PE overlay** extraction through **AES-256-CBC** and **LZ77** before AngelScript disassembly/lift—engine readers use **trial decryption** and **self-verifying format checks** so static pack recovery is not accepted until decrypted layouts parse cleanly; optional **UPX** runtime unpack and Ghidra headless extend opcode tables when shipped binaries add packers. (source: wiki/sources/descriptions/KamiKitsune420__bgt-decomp-tools.md) Non-executing packer ID and layered static unpack via [[unpack]] (orca-zhang; recursive decode; PE structure/EP repair when full unpack fails) keeps **static** PE claims separate from runtime-generated code paths. (source: wiki/sources/descriptions/orca-zhang__unpack.md)

Win32 PE32 static recompilation such as [[nfsu2recomp]] (TalhaMudo; *Need for Speed: Underground 2* x86→ARM64 macOS; ahead-of-time lift to C plus Win32/D3D9 runtime translation) separates **static discovery** (PE relocation recovery, recursive function discovery, indirect-call dispatch tables) from **runtime fidelity** claims about HLE shortcuts (e.g. D3DX effect framework)—label which API paths are fully lifted vs emulated before treating the native build as a reference port. (source: wiki/sources/descriptions/TalhaMudo__NFSU2Recomp.md)

Win32 PE32 x86 static recompilation such as [[resettlered4]] (fthomys; *The Settlers IV Gold* GOG modules; Capstone lifter with per-module JSON configs and SHA256 identity checks→C; Win32/Direct3D 7/DirectSound HLE on SDL3/SDL_GPU; Make/GCC with optional TinyCC hot-path compile; PE scanners/profilers; BYO game files) applies the same static-vs-HLE split for late-1990s MSVC/DirectX 7 RTS binaries beside [[nfsu2recomp]]. (source: wiki/sources/descriptions/fthomys__ReSettlered4.md)

Win32 PE32 x86-32 static recompilation to native Linux x86_64 such as [[mha2-remastered]] (Mag1cByt3s; *Moorhuhn Adventure 2*; Capstone-based Python lifter discovers functions and switch tables and emits C; runtime emulates flat guest memory and x87 FPU while HLE-ing DirectDraw, DirectInput, DirectSound, and DirectShow-style video behind **OpenGL 3.3 Core** via SDL2/FFmpeg—no Wine or CPU emulator; neural 4K asset upscaling and portable Linux packaging; BYO legal copy) requires the same split—label which Win32/DirectX API families and lifted control flow are oracle-validated vs host-emulated before preservation or renderer claims beside [[nfsu2recomp]]. (source: wiki/sources/descriptions/Mag1cByt3s__mha2-remastered.md)

[[rbo-rebuilt]] (D4rkFl4sh; *Ragnarok Battle Offline*; independent compatibility engine and native runtime recreation operating through static ahead-of-time recompilation of the original Windows x86 game code to native x86-64 Rust binaries with Codex assistance; precise x87 floating-point emulation, Vulkan and Direct3D 11 rendering, widescreen support, and 120Hz simulation) represents another Win32 PE32 static recompilation and modernization effort; label which graphics, audio, and thread subsystem paths are fully lifted vs HLE-bridged before making fidelity claims. (source: wiki/sources/descriptions/D4rkFl4sh__RBO-Rebuilt.md)

Win32 PE32 x86-32 static recompilation to Android ARM64 such as [[sc2-android-recomp]] (elkir0; StarCraft II reference target; per-function differential testing against Unicorn as a lift oracle; offline D3D9 SM2/3→SPIR-V plus Bionic/Vulkan porting helpers; users supply lifted artifacts from legitimate installs) requires the same split—label which graphics, audio, and Win32 runtime paths are translated vs stubbed before treating the ARM64 build as a fidelity reference. (source: wiki/sources/descriptions/elkir0__sc2-android-recomp.md) [[x-b-hd-android-port]] (idontwannabe520; *X-Blades HD* x86 PC version static recompilation and port to 64-bit Android ARM64; custom Python lifting tools with regcache optimizations, custom C/C++ runtime replacing Windows subsystems, and D3D9-to-Vulkan translation via a patched dxvk-native plus libadrenotools Snapdragon driver integration and on-device video transcoding) represents another comprehensive mobile-target static porting workflow; label which Direct3D 9, audio, and thread subsystem paths are fully lifted vs host-reimplemented before making fidelity claims. (source: wiki/sources/descriptions/idontwannabe520__X-B-HD-android-port.md)

Switch AArch64 static recompilation to native Windows x64 such as [[smo-recomp]] (Coz-0; *Super Mario Odyssey* 1.4.1; Python AOT lifter→C with Clang build; Unicorn per-function difftest as lift oracle; custom host runtime for Switch system libraries, file I/O, audio, SDL3 input, and NVN-style graphics on Vulkan with Maxwell→SPIR-V shader translation; users supply decrypted dumps—no bundled assets) illustrates the same boundary between lifted guest code and reimplemented platform services when studying commercial porting without a CPU interpreter or JIT. (source: wiki/sources/descriptions/Coz-0__smo-recomp.md)

[[smo-harmony]] (zpp1103; same title/firmware on **HarmonyOS NEXT**; HLE host runs translated ARM64 modules inside a DevEco HAP with native `nn::*` Horizon shims, NVN→Vulkan on OpenHarmony, and NSO patch/embed automation—research bring-up rather than static x64 lift) shows the same guest-vs-host-service split on an alternate ARM64 mobile OS; label which paths are translated modules vs reimplemented OS/GPU services before citing behavior. (source: wiki/sources/descriptions/zpp1103__smo-harmony.md)

[[letsgo-recomp]] (raulzrrs; *Pokémon Let's Go* Switch 1.0.0 on LAS Recomp; AArch64→x86-64 lift with Horizon system HLE, NVN→Vulkan, Python/Zig one-time per-dump codegen; FSR upscaling, mod hooks, memory watch, profiling, and RenderDoc integration) extends that Switch static-recomp cluster—label which NVN/audio paths are fully reimplemented vs developer-instrumented before treating the Windows build as a renderer reference. (source: wiki/sources/descriptions/raulzrrs__letsgo-recomp.md)

[[lode-star-recomp]] (marcelkimo778-afk; *Pokémon Legends: Arceus* Switch **1.0.0**; Python toolchain lifts ExeFS/NSO ARM64→C; C/C++ runtime HLE for Horizon kernel, memory, threads, IPC, saves, and audio; NVN→Vulkan with Ryujinx-derived shader translation; local LLVM/clang build with PGO; .NET launcher validates dumps, runs one-time compile, mods/rebind/overlays—BYO dump, no keys) extends the Pokémon Switch static-recomp cluster beside [[letsgo-recomp]]—label lifted guest modules vs reimplemented OS/GPU services before fidelity claims. (source: wiki/sources/descriptions/marcelkimo778-afk__LodeStar-Recomp.md)

[[yw4recomp]] (ILFforever; *Yo-kai Watch 4++* Switch **2.2.0**; N64Recomp-style Python AArch64→C lift of verified main **NSO**; C/C++ Horizon **SDK** HLE plus custom **Vulkan** renderer with shader translation; Ghidra recon tooling and golden ARM64 instruction tests; Rust **Tauri** launcher; Windows/Linux; DLSS/FSR/TAA and LayeredFS-style mods—BYO dump) extends the same Switch static-recomp cluster—label lifted guest code vs reimplemented SDK/GPU services before preservation claims. (source: wiki/sources/descriptions/ILFforever__YW4Recomp.md)

[[totk-pc-recomp]] (valentderah; *Tears of the Kingdom* Switch ARM64 **NSO** modules→C via Python lifter/codegen; **Unicorn** differential validation; version-specific retail patch lists; Windows runtime HLE for Horizon kernel, **NVN→Vulkan**, audio, input, filesystem; resolution scaling, ultrawide, frame-rate controls; **llvm-mingw** local compile—no shipped game binaries; BYO assets) extends the Switch static-recomp cluster—separate lifted guest code from reimplemented host services before preservation or modding claims. (source: wiki/sources/descriptions/valentderah__totk-pc-recomp.md)

[[savage-wind-recomp]] (Revivedx; *Breath of the Wild* Switch **1.9.0**; **LAS Recomp**-style WIP AArch64 **NSO**→C lift with version-aware patches; Switch service **HLE**; **Maxwell→Vulkan** (optional **Metal** on macOS); Capstone/Unicorn/Ghidra codegen helpers; profiling, memory scanning, and gameplay/graphics customization—BYO dump; no shipped assets) extends the Zelda/Longshot static-recomp lane beside [[totk-pc-recomp]]—label lifted guest modules vs reimplemented OS/GPU services before preservation or modding claims. (source: wiki/sources/descriptions/Revivedx__SavageWindRecomp.md)

[[timelink]] (HanYolo1; active **Longshot** fork; supported Switch title AArch64→C via Python **nx2** dump/lift/compile; **Horizon OS** + **NVN 2→Vulkan** host replay without CPU emulation; C/C++ runtime, optional upscaling/frame generation, launcher/builder from **BYO** local game files; **Unicorn** instruction checks, shader lowering/**SPIR-V**, pipeline cache, mesh-shader fallbacks; documented status tables; Windows/Linux native targets) extends the Longshot/TotK-line static-recomp cluster—label lifted guest modules vs reimplemented OS/GPU services before fidelity claims. (source: wiki/sources/descriptions/HanYolo1__timeLink.md)

[[xcx-recomp]] (jmars125; *Xenoblade Chronicles X: Definitive Edition*; TotK Recomp fork; Switch ARM64 **NSO**→generated C with jumptable handling and version patch tables; **Unicorn** difftest oracle; SDK service HLE, **NVN→Vulkan** with Maxwell-oriented debug notes, audio/input/filesystem; setup tool from user dumps—no full Switch emulator) applies the same lift-vs-HLE labeling at commercial-title scale for preservation RE rather than online AC study. (source: wiki/sources/descriptions/jmars125__xcx-recomp.md)

[[xc2-recomp]] (AksharDP; *Xenoblade Chronicles 2*; **XCX Recomp** fork; Switch ARM64 **NSO**→generated C via Python lifter; version-specific binary patches; **Unicorn** differential validation; C runtime HLE for Horizon kernel, **NVN→Vulkan**, audio, input, filesystem; optional mod/cheat overlays from user dumps; Python installer from BYO **NSP**/keys—no shipped assets) extends the Xenoblade static-recomp lineage beside [[xcx-recomp]]—label lifted guest code vs reimplemented host services before preservation or overlay claims. (source: wiki/sources/descriptions/AksharDP__xc2-recomp.md)

[[smg2-pc-recomp]] (Lucas-blip-png; *Super Mario Galaxy 2* Switch ARM64; Python lifter/codegen translates guest instructions with Unicorn-driven differential testing; C-based runtime emulates system services and forwards Vulkan calls from the embedded Wii hardware emulator layer directly to the host graphics driver) extends the Switch static-recomp cluster—separate guest execution from host graphics forwarding before preservation claims. (source: wiki/sources/descriptions/Lucas-blip-png__smg2-pc-recomp.md)

[[dkb-pc-recomp]] (Lucas-blip-png; *Donkey Kong Bananza*; **Switch 2** ARM64 main/SDK modules→generated C via Python lifter; TotK/LAS Recomp lineage with jumptable handling, version-specific patches, and **Unicorn** differential tests; runtime **NVN 2→Vulkan** plus **Eglantine** Ampere→Maxwell shader lowering; early tutorial-level progress—BYO dumps) extends the Switch static-recomp cluster toward next-gen Horizon/GPU APIs—label lifted guest code vs reimplemented NVN 2 and service HLE before preservation claims. (source: wiki/sources/descriptions/Lucas-blip-png__dkb-pc-recomp.md)

[[mkw-thwomp]] (STS78721; *Mario Kart World* Switch 2 **1.8.0**; ARM64 machine code→C via Python codegen and Clang/MSYS2 Windows builds; host runtime HLE for Switch 2 services with **NVN 2→Vulkan** and SDL input/audio/filesystem; **Vulkan 1.3**; WIP—not a shipping port; BYO **exefs/romfs**) extends the Switch 2 static-recomp lane beside [[dkb-pc-recomp]]—label lifted guest code vs reimplemented NVN 2 and OS services before preservation claims. (source: wiki/sources/descriptions/STS78721__MKW-THWOMP.md)

[[mario-tennis-fever-recomp]] (AngeloAscheri; *Mario Tennis Fever* Switch 2; AArch64 machine code→C via Python-based analysis and lifting tools; custom runtime HLE for Horizon OS kernel, replacing NintendoSDK with native calls, and NVN2 GPU operations / SM86 shaders translation to Vulkan and SPIR-V) extends the Switch 2 static-recomp lane beside [[mkw-thwomp]]—label lifted guest code vs reimplemented NVN 2 and OS services before preservation claims. (source: wiki/sources/descriptions/AngeloAscheri__mario-tennis-fever-recomp.md)

[[sunhound]] (STS78721; *SteelTemple Star Fox* Switch 2; ARM64 modules→C via static binary lifter with NVN 2 Ampere→Vulkan 1.3 SPIR-V shader translation and Vulkan graphics translation; settings launcher, 4K, SMAA, AMD FSR; WIP—not a shipping port; BYO game assets) extends the Switch 2 static-recomp lane beside [[mkw-thwomp]]—label lifted guest code vs NVN 2 and OS HLE before preservation claims. (source: wiki/sources/descriptions/STS78721__SUNHOUND.md)

[[strayios]] (ibuhs; *Stray* Switch ARM64; native iOS port wrapper and compatibility layer enabling direct ARM64 execution with no CPU emulation; translates Switch NVN graphics calls to Metal 4 via the NX 18 engine, pre-compiles shaders on macOS, and reimplements console system APIs; integrates 13 built-in cheat switches directly into the compiled game binary to bypass iOS code signing restrictions preventing runtime memory patching) represents a mobile-targeted static port and modification environment—label lifted guest modules vs reimplemented OS/GPU services before citing behavior. (source: wiki/sources/descriptions/ibuhs__StrayiOS.md)

General-purpose tooling such as [[switchrecomp-launcher]] (nvd123-YT; general launcher and graphical front-end template built on the SwitchRecomp engine managing local compilation and per-game options on Windows, Linux, and macOS) helps unify these game-specific Switch HLE efforts into structured ports while avoiding shipped retail files. (source: wiki/sources/descriptions/nvd123-YT__SwitchRecomp-Launcher.md) Similarly, general compatibility frameworks such as [[entities/nue-engine | NUE Engine]] (leonardo-ferioli; open-source native C/C++ runtime built on SDL3 and bgfx with upscaling via AMD FSR and NVIDIA DLSS) act as a cross-platform bridge for executing statically recompiled console and PC games natively across Windows, Linux, Android, and iOS by implementing hardware-specific compatibility layers (graphics, audio, memory, input) to standardize preservation efforts. (source: wiki/sources/descriptions/leonardo-ferioli__NUE-Engine.md) Generic translation frameworks like [[entities/relift|relift]] (USA-RedDragon/relift; Rust static recompiler translating machine code executables and libraries ahead of time into portable C11 compiled via Clang or Zig, paired with a C-based runtime providing CPU instruction decoders, emulation services, and graphics/audio renderers) also enforce the same lift-vs-HLE boundary when facilitating cross-platform play and retro-console preservation. (source: wiki/sources/descriptions/USA-RedDragon__relift.md)

[[emblem-weave]] (XiONDiGiTaL; *Fire Emblem: Fortune's Weave*; **Rust** Windows launcher; compressed **NSO** decode, AArch64 control-flow recovery→portable **C** for x64; Horizon **SDK** service HLE; **NVN→Vulkan**; layered verification via reference interpreter and independent **CPU models**; save editor, RomFS mods, in-game menus, Atmosphere/Cheat Engine hooks on live memory—BYO dump) extends the Switch 2 static-recomp lane with explicit multi-oracle lift validation—label lifted guest code vs reimplemented services and cheat/mod host paths before preservation claims. (source: wiki/sources/descriptions/XiONDiGiTaL__EmblemWeave.md)

[[spr-recomp-project]] (Elie-0066; *Splatoon Raiders*; Switch 2 **ARM64**→generated C via Python lifters/codegen and dump-specific patch application; TotK/DKB recomp lineage; **C** runtime HLE for Horizon audio/input/graphics; **NVN2/Maxwell→SPIR-V** on **Vulkan**; **Unicorn** lifter differential tests; local installer compile; BYO dumps—no shipped assets) extends the Switch 2 static-recomp lane—label lifted guest code vs reimplemented OS/GPU services before preservation claims. (source: wiki/sources/descriptions/Elie-0066__SPR-Recomp-Project.md)

Browser-based x86 preservation via [[bottleship]] (jenissimo; **v86** CPU emulation + Win32/COM/DirectDraw–D3D3–9 HLE on WebGPU/WebAudio/OPFS; TypeScript + Rust/WASM; WGB bundles + GOG import; WinAPI modules + installer/archive parsers; automation harness with structured debug snapshots) keeps guest x86 execution in the emulator while graphics/audio/fs are host-reimplemented—label which Win32/D3D API families are faithfully handled vs stubbed before citing renderer or threading behavior. (source: wiki/sources/descriptions/jenissimo__bottleship.md)

PSP MIPS static recompilation to native Windows such as [[nakagawa-recomp]] (Jstar269; sal063 fork lineage; EBOOT→C lift with MIPS guest runtime and VFPU support tables; Vulkan + SDL3 launcher/player; Python codegen, pipeline tests, cosimulation against a reference interpreter, decomp.me export, optional real-PSP verification; BYO disc) applies the same static/runtime split on a handheld MIPS+VFPU target—separate lifted guest code from reimplemented PSP services and GPU paths before citing gameplay or preservation claims. (source: wiki/sources/descriptions/Jstar269__nakagawa-recomp.md) On PlayStation 1, [[breathoffire4psxrecomp]] (rages4calm; *Breath of Fire IV* SLUS-01324; `psxrecomp` MIPS→C; BYO disc) shows why **overlays** need their own identity: code loaded from disc at runtime is keyed by file, load address, SHA-256 hash, and entry points before ahead-of-time compilation, and a small remainder runs in an interpreter—label compiled vs interpreted paths before citing behavior. (source: wiki/sources/descriptions/rages4calm__BreathOfFire4PSXRecomp.md)

PS2 R5900 static recompilation such as [[gow-pc-port]] (danielalves96; *God of War* SCUS-97399; Rust MIPS recompiler + ELF/R5900 tooling with **parity checks** against reference output; C++ IOP/runtime and VU1/texture hooks; OpenGL host; ISO installer helpers—label which EE/IOP/GS paths are fully reimplemented vs developer-instrumented before treating the native build as a fidelity reference beside verified decomp ports like [[ps2-port-engine]]; BYO disc) extends the same lift-vs-HLE boundary on Emotion Engine hardware. (source: wiki/sources/descriptions/danielalves96__gow-pc-port.md)

[[vp2s-recomp]] (TheBozos; *Valkyrie Profile 2: Silmeria* SLUS-21452; **PS2Recomp** + Ghidra Emotion Engine extension; R5900/IOP/overlay modules→C++ with encrypted-module handling; native **OpenGL**/**FFmpeg** while deliberately omitting default GS/VU1/SPU2 HLE—label lifted guest logic vs host-reimplemented media/render paths before preservation claims beside [[gow-pc-port]]; BYO disc) applies the same PS2 static-recomp split on a PS2Recomp toolchain lineage. (source: wiki/sources/descriptions/TheBozos__VP2S_Recomp.md) The same author's [[the-lord-of-the-rings-the-return-of-the-king-recomp]] (BozoEngine; EE code, VU0 microprograms, and IOP sound modules→native; SDL3/OpenGL; BYO disc) adds **address-based function overrides** on top of the lift—label recompiled, overridden, and host-replaced functions separately, because an overridden function may not reflect retail behavior. (source: wiki/sources/descriptions/TheBozos__The_Lord_Of_The_Rings_The_Return_Of_The_King_Recomp.md)

[[mksm]] (lagando; *Mortal Kombat: Shaolin Monks* SLUS-210.87; **PS2Recomp** clone with patch layer; lifts EE while emulating/accelerating IOP, DMA, VIF, VU0/VU1 (**x86-64 JIT**), GIF/**Vulkan GS**, and CDVD/libc/boot HLE—label JIT vs interpreted vs host GPU paths before determinism claims beside [[vp2s-recomp]]; BYO ISO; regression tests) pushes the same lineage toward fuller subsystem fidelity. (source: wiki/sources/descriptions/lagando__MKSM.md)

[[entities/aura | Aura]] (denoflionsx; cross-platform PS2 source port) represents a modern C++20 port and preservation framework for the four classic PlayStation 2 games in the *.hack* IMOQ series (Infection, Mutation, Outbreak, and Quarantine) built on top of the clean-room `IMOQ_Decomp` decompilation project; it targets Windows, Linux, Android, and the web, using Vulkan for rendering and integrating a Lua API for custom player models and user interface mods—illustrating how clean-room decompilations can be leveraged to build native cross-platform preservation solutions. (source: wiki/sources/descriptions/denoflionsx__Aura.md)

[[ultimate-mortal-kombat-3-ios-decompiled]] (MaryNCRT; iOS armv7 Mach-O clean-room Ghidra lift to verified C with armrecomp/differential oracle tests and Win32/SDL2 desktop hosts on OpenGL/Vulkan/D3D12) illustrates mobile fighting-game preservation where lift fidelity is argued via per-function differential checks rather than Switch-style NVN HLE—separate LIME engine/format recovery from GPU backend choice before citing gameplay logic. (source: wiki/sources/descriptions/MaryNCRT__Ultimate-Mortal-Kombat-3-iOS-Decompiled.md)

[[khdays-port]] (Yokimitsuro; Nintendo DS *Kingdom Hearts 358/2 Days* native PC port; built on top of a clean-room decompilation of the original game, replacing retro DS hardware subsystems with a modern C/C++ platform layer targeting Vulkan and Direct3D 12 with widescreen rendering and analog controls; BYO assets) represents another decomp-to-native preservation workflow; label which modern GPU features, high-resolution rendering, and Lua modding interfaces are fully verified vs remaining original game behaviors. (source: wiki/sources/descriptions/Yokimitsuro__khdays-port.md)

[[copyapp]] (everettjf; Python CLI + agent workflow on USB-attached **iOS/macOS** targets) chains device collection (UI/accessibility trees, sandbox, optional Frida traces; FairPlay-related decrypt on jailbroken paths) with optional Ghidra/Hopper/ARM64 static follow-on through **verifiable evidence cases** and playbooks—label which observations came from standard capture vs jailbroken/runtime lanes before treating rebuilt flows as behaviorally equivalent to the original app. (source: wiki/sources/descriptions/everettjf__copyapp.md)

ReXGlue-based Xbox 360 static ports such as [[wwe-svr2009-recomp]] (nefariousjosiah; *WWE SmackDown vs. Raw 2009*; ReXGlue PPC→x86-64 + XenosRecomp ahead-of-time shader conversion + native re:Blue/plume renderer on D3D12 or Vulkan; optional D3D call census and shader dumping for GPU translation RE; BYO disc image) and [[wwe12-pc]] (iMrBurn; unofficial native port of *WWE '12* for Windows and Android; static recompilation via ReXGlue SDK with native Vulkan, DirectX 11, and DirectX 12 renderers; BYO game assets) (source: wiki/sources/descriptions/iMrBurn__wwe12-pc.md), and [[entities/ghwor-ultimate-edition | ghwor-ultimate-edition]] (ElGuslml; *Guitar Hero: Warriors of Rock*; ReXGlue static recompilation with custom Vulkan renderer up to 240 FPS and AI-driven audio/speech animation) (source: wiki/sources/descriptions/ElGuslml__GHWoR-Ultimate-Edition.md) pair lifted guest binaries with explicitly reimplemented graphics/runtime services—label which shader, AI performance, and API paths are translated vs instrumented before treating the native build as a renderer reference beside [[nhl-legacy-remaster]]. (source: wiki/sources/descriptions/nefariousjosiah__WWE-SVR2009-RECOMP.md) [[ng2recomp]] (gamboozino; *Ninja Gaiden II*; ReXGlue PPC lift + custom Vulkan renderer + build-time Xenos→SPIR-V via patched XenosRecomp; documented Ghidra XEX/D3D call-site mapping and shader extract from BYO assets; native Linux/Windows—not full X360 HLE) extends that cluster with explicit graphics-pipeline RE documentation beside other ReXGlue sports/arcade ports. (source: wiki/sources/descriptions/gamboozino__ng2recomp.md) [[cod6-nx]] (GreenieSparkles; WIP Switch homebrew *Modern Warfare 2*; ReXGlue lifts retail `default.xex` to ARM64 C++ while a custom Vulkan renderer on NVK/Mesa interprets PM4 command streams and Xenos GPU behavior with SPIR-V caches—static lift to a different host ISA without wrapping a full-system X360 emulator; BYO assets; WIP) shows the same lift-vs-native-renderer split on Switch bring-up beside PC-target ReXGlue ports. (source: wiki/sources/descriptions/GreenieSparkles__COD6-NX.md)

## Behavioral capability from TTD traces

Full-process **Time Travel Debugging (TTD)** recordings capture executed API calls and unpacked/runtime-generated code paths that static PE analysis may miss. [[ttd-capa-cpp]] replays `.run` traces through the TTD SDK, decodes Win32/native call arguments, and matches observed behavior against capa rules—including optional code-region scanning and capability timelines—so analysts can label **observed calls** vs static import/reachability claims. (source: wiki/sources/descriptions/HullaBrian__ttd-capa-cpp.md)

## Host execution traces vs live process observation

Game-server PC checks often combine **offline host artifacts** (Prefetch, Amcache, BAM, registry/browser traces, DNS cache, file hashes, anti-forensics tampering indicators) with optional **live** module/hook/thread/memory signature probes against a running title. [[custos]] (dybeky; read-only Electron desktop scanner; twenty-one offline artifact lanes plus optional admin Live Scan; integrity-hashed reports) illustrates separating persisted execution-trace evidence from in-session runtime observation—label which lane produced each finding before moderation or appeal decisions (source: wiki/sources/descriptions/dybeky__custos.md). Open-source, portable Rust/Tauri scanners like [[spectra]] (Armatura-Create; declarative system forensics over Prefetch, registry hives, and driver logs with real-time screen sharing and RCE-prevented admin reports) extend this player-check model to self-hosted CS2 community backends. (source: wiki/sources/descriptions/Armatura-Create__spectra.md)

## Related

[[binary-evidence]] · [[binary-diffing]] · [[dynamic-binary-instrumentation]] · [[jsrf-recomp]] · [[college-football-2004]] · [[ngbrecomp]] · [[sf33rdsxbrecompo]] · [[nfsu2recomp]] · [[resettlered4]] · [[mha2-remastered]] · [[rbo-rebuilt]] · [[sc2-android-recomp]] · [[x-b-hd-android-port]] · [[smo-recomp]] · [[smo-harmony]] · [[letsgo-recomp]] · [[lode-star-recomp]] · [[yw4recomp]] · [[totk-pc-recomp]] · [[savage-wind-recomp]] · [[timelink]] · [[xcx-recomp]] · [[xc2-recomp]] · [[smg2-pc-recomp]] · [[dkb-pc-recomp]] · [[mkw-thwomp]] · [[mario-tennis-fever-recomp]] · [[sunhound]] · [[switchrecomp-launcher]] · [[emblem-weave]] · [[spr-recomp-project]] · [[nakagawa-recomp]] · [[breathoffire4psxrecomp]] · [[gow-pc-port]] · [[vp2s-recomp]] · [[the-lord-of-the-rings-the-return-of-the-king-recomp]] · [[mksm]] · [[entities/aura]] · [[entities/relift]] · [[ultimate-mortal-kombat-3-ios-decompiled]] · [[copyapp]] · [[wwe-svr2009-recomp]] · [[wwe12-pc]] · [[ghwor-ultimate-edition]] · [[nhl-legacy-remaster]] · [[ng2recomp]] · [[cod6-nx]] · [[saturnkit]] · [[motorstorm-mv-recomp]] · [[gt5-recomp]] · [[dead-rising-2-case-zero-xenon-recomp]] · [[mcla-pc]] · [[pipeline-disasm]] · [[frogman]] · [[sre-re]] · [[legacy-recreated]] · [[openmcm2]] · [[ttd-capa-cpp]] · [[custos]] · [[spectra]] · [[mixed-boolean-arithmetic]] · [[control-flow-flattening]] · [[research-rigor]] · [[overviews/reverse-engineering]] · [[overviews/windows-kernel]] · [[overviews/game-engine]]
