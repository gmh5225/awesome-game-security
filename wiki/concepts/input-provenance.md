---
title: Input Provenance
kind: concept
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/skills/anti-cheat.md
  - wiki/sources/descriptions/AtakanKeser__BlastScale.md
  - wiki/sources/descriptions/GloriousBrendon__rearguard.md
  - wiki/sources/descriptions/DoomSalat__PEAK-mode-AntiCheat-Sentinel.md
  - wiki/sources/descriptions/Ajitha-2001__aimguard.md
  - wiki/sources/descriptions/multiplayeragent__chompchomp-io.md
  - wiki/sources/descriptions/ToldByNun__earlybuffering-gd.md
  - wiki/sources/descriptions/Sasha-cyn__lolollbot.md
  - wiki/sources/descriptions/kyzoeth__bitgeist.md
  - wiki/sources/descriptions/DMN-Software__dmn_minigame.md
  - wiki/sources/descriptions/eric-rolph__serverless-time-trial-racing-game.md
  - wiki/sources/descriptions/KoJesko__PlasmaTrack-Dev.md
  - wiki/sources/descriptions/irev1ak1n__mobile-anticheat-research.md
  - wiki/sources/descriptions/buptanswer__LeftUsbGuard.md
  - wiki/sources/descriptions/realkevonporter__sevyn-anticheat.md
  - wiki/sources/descriptions/Verqs000__ANARCHY-CHECKER.md
updated: 2026-12-28
confidence: high
---

# Input Provenance

Discipline for labeling **where input telemetry came from** and **what it actually measures** before using it in behavioral detectors, replay analysis, or enforcement. Client-uploaded fields are adversarial; server authority improves trust but does not eliminate clock, replication, schema, or game-logic errors. (source: wiki/sources/skills/anti-cheat.md)

## Observation coverage

| Observation | Can establish | Remains separate |
|-------------|---------------|------------------|
| Raw input on client | Values reported through that local path | Human intent, collector integrity, game interpretation |
| Client-uploaded fields | What the protocol supplied to the receiver | Hardware origin and completeness |
| Server-observed state | State recorded at that server stage | Every input sample and rendered view |
| Replication replay or video | Content the capture path retained | Omitted states, transforms, original timing |
| Callback/provider event | Observation within that channel's scope | Coverage of other operations or the whole host |

Server storage does not turn a client-supplied field into an independently measured fact; movement pipelines may combine, correct, or smooth data. (source: wiki/sources/skills/anti-cheat.md)

## Trust labels

For each telemetry field record:

| Label | Meaning |
|-------|---------|
| Server-observed | Measured or derived on authoritative server state |
| Server-derived | Computed from trusted server inputs |
| Client-reported | Uploaded by client; treat as untrusted until validated |
| Reconstructed | Interpolated or inferred from partial samples |

Separate **server tick records** from **raw-device or sub-tick coverage**—tick logs alone do not establish HID polling granularity.

## Measurement prerequisites

Before measuring reaction time, time-to-lock, or aim trajectories:

- Declare coordinate spaces (device-relative, normalized absolute, viewport pixels, view-angle degrees); pixel metrics require supported pixel data or documented conversion.
- Record origin, units, sample rate, aggregation, and validation per field.
- Use the highest reliable timestamp precision supported by input, engine, transport, and clock sync.
- Distinguish **world**, **replicated**, **replay**, and **displayed** visibility when defining target-visibility intervals.

## Replay fidelity

Server-side replay reconstruction must:

- Preserve missing intervals, transformations, and interpolation uncertainty.
- Reconstruct only the sampled trajectory supported by recorded data.
- Pair with [[research-rigor]] time/ordering checks before interpreting trajectories or latency distributions.

Mobile puzzle backends such as [[blastscale]] issue level seeds and replay submitted moves through a deterministic board engine before a chain-of-responsibility pipeline validates timing, score bounds, and move sequences—treat replayed server state as **server-derived**, not client-reported scoring. (source: wiki/sources/descriptions/AtakanKeser__BlastScale.md)

## Missing-event discipline

Before interpreting absent callbacks, ETW events, or input samples as evasion:

- Record provider enablement, collector continuity, schema compatibility, observation window, and buffer-loss statistics—empty output may reflect collection failure.
- Treat undocumented cross-subsystem effects as unverified unless supported for the actual build and provider.
- Losing one callback channel (e.g. `ObRegisterCallbacks` handle operations) does not prove all independent evidence sources are unavailable.

Behavioral features remain hypotheses until provenance, units, and collector coverage are documented. (source: wiki/sources/skills/anti-cheat.md)

Open-source SDKs such as [[rearguard]] (GloriousBrendon; Rust server + Godot 4 GDExtension; per-match server-seeded probes in mouse sensitivity and recoil parameters—clients reacting to hidden cues expose automation; treat probe parameters as **server-derived** gameplay state and client input reactions as **client-reported** evidence requiring corroboration) illustrate probe-based input-trust labeling without kernel drivers. (source: wiki/sources/descriptions/GloriousBrendon__rearguard.md)

BepInEx host plugins such as [[peak-mode-anticheat-sentinel]] attribute PEAK item-spawn RPCs and network instantiations to the **Photon message sender** assigned by the server—label that sender as **server-observed** network identity before blocking forged pickups or inventory rewrites on the host. (source: wiki/sources/descriptions/DoomSalat__PEAK-mode-AntiCheat-Sentinel.md)

Server-side AC prototypes such as [[aimguard]] apply grid-based **potential visibility sets (PVS)** to cap client replication—treat aim/movement features validated through lag-compensated server rules as **server-derived** while keeping replication-bound visibility intervals separate from raw **client-reported** aim samples. (source: wiki/sources/descriptions/Ajitha-2001__aimguard.md)

Browser `.io` reference [[chompchomp-io]] narrows the client protocol to validated **steer, boost, and fire** commands at 20 Hz while authoritative simulation covers movement, pickups, bullets, collisions, and scoring—label those commands **client-reported** and treat world/combat outcomes as **server-derived** unless independently measured. (source: wiki/sources/descriptions/multiplayeragent__chompchomp-io.md)

Geode timing-assist mod [[earlybuffering-gd]] holds slightly early jump presses until an internal **shadow physics** tick still classifies release as safe—label emitted jump events **client-reported**; the planner, buffer state machine, and optional per-level learning run entirely on the client with no server corroboration of raw HID timing or shadow-tick decisions. (source: wiki/sources/descriptions/ToldByNun__earlybuffering-gd.md)

Geode macro bot [[lolollbot]] records frame-aligned clicks during record mode and **re-injects** them on playback through PlayLayer/input hooks—label replayed inputs **client-injected**; per-level macro files and practice checkpoint rewinds are entirely local, with no independent timing or HID attestation beside in-game checks such as spike-based death validation. (source: wiki/sources/descriptions/Sasha-cyn__lolollbot.md)

Browser retro speedrun platform [[bitgeist]] ingests **60 Hz run-length-encoded joypad logs** as **client-reported** submit payloads, samples player position and finish state from **emulated Libretro WASM RAM** on the client, and promotes leaderboard acceptance only after a **headless deterministic WASM replay** reproduces movement against game-specific rules (wall climbs, air dashes)—treat verified replay outcomes as **server-derived** integrity evidence, not raw client RAM reads. (source: wiki/sources/descriptions/kyzoeth__bitgeist.md)

Async sim-racing reference [[serverless-time-trial-racing-game]] treats **Ed25519-signed steering/throttle input logs** as **client-reported** evidence, runs the same **400 Hz Box3D WASM** kernel on the native client and on a **Cloudflare Worker** referee, and accepts leaderboard lap times only when replay **state hashes** match and telemetry heuristics pass—label validated lap times **server-derived**, not client finish timestamps. (source: wiki/sources/descriptions/eric-rolph__serverless-time-trial-racing-game.md)

Embeddable minigame suite [[dmn-minigame]] accepts only **tick-aligned input logs** as **client-reported** telemetry, then derives leaderboard scores from a **server-side replay** of the shared seeded TypeScript simulation—label final scores **server-derived** and treat direct client score POSTs as untrusted unless replay-validated. (source: wiki/sources/descriptions/DMN-Software__dmn_minigame.md)

VTC haul tracker [[plasmatrack-dev]] treats SCS/TruckersMP telemetry chunks uploaded from the Windows client as **client-reported** evidence, then rebuilds each job timeline through shared Rust **pt-core** on the Cloudflare Workers ingest path—label reconstructed haul scores and rule outcomes **server-derived**; local SQLite logging is a transport/cache layer, not authoritative scoring. (source: wiki/sources/descriptions/KoJesko__PlasmaTrack-Dev.md)

On Android, accessibility **`dispatchGesture`** injections produce **platform-synthesized** touch streams distinct from physical digitizer samples—record MotionEvent flag fields, virtual device ID, tool type, and **InputManager** cross-checks before treating taps as **client-reported** HID-equivalent evidence. Case study [[mobile-anticheat-research]] pairs an overlay auto-fire PoC with defender-side enumeration, blocking, and injected-vs-real touch benchmarks for validation experiments (no game memory access). (source: wiki/sources/descriptions/irev1ak1n__mobile-anticheat-research.md)

Windows diagnostics utilities such as [[entities/left-usb-guard | LeftUsbGuard]] assess mouse polling rates and sub-tick interval metrics on local devices using standard **Foreground Raw Input** to keep telemetry collection entirely passive and avoid global Win32 hooks that trigger competitive game anti-cheat filters—label these hardware interval reports as **client-reported** diagnostics with high measurement precision but separate from in-game input interpretation. (source: wiki/sources/descriptions/buptanswer__LeftUsbGuard.md)

Similarly, the open-source, non-kernel anti-cheat [[entities/sevyn-anticheat|Sevyn Anti-Cheat]] runs a deterministic fixed-point simulation using integer math on the server to re-simulate player actions, verifying client-reported inputs and generating SHA-256 hash-chained replay evidence to make cheating provably verifiable without a Ring 0 driver. (source: wiki/sources/descriptions/realkevonporter__sevyn-anticheat.md)

VR tracking adds a runtime layer between the device and the game. [[entities/anarchy-checker]] (Verqs000) monitors SteamVR settings and tracking for extra prediction on the player's PC, while its in-game guard undoes play space abuse (source: wiki/sources/descriptions/Verqs000__ANARCHY-CHECKER.md). Label such poses **client-reported** and record the tracking settings and prediction configuration with them.

## Related

[[ai-aimbot-detection]] · [[blastscale]] · [[rearguard]] · [[peak-mode-anticheat-sentinel]] · [[chompchomp-io]] · [[earlybuffering-gd]] · [[lolollbot]] · [[bitgeist]] · [[serverless-time-trial-racing-game]] · [[dmn-minigame]] · [[plasmatrack-dev]] · [[mobile-anticheat-research]] · [[entities/left-usb-guard]] · [[entities/sevyn-anticheat]] · [[entities/anarchy-checker]] · [[hardware-input-injection]] · [[research-rigor]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]] · [[overviews/mobile-security]]
