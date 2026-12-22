---
title: Mobile Trust Boundaries
kind: concept
topics: [mobile-security, anti-cheat]
sources:
  - wiki/sources/skills/mobile-security.md
  - wiki/sources/descriptions/regulad__aaoracled.md
  - wiki/sources/descriptions/reveny__Android-Compatibility-Layer.md
  - wiki/sources/descriptions/PallabKumarS__android-mods.md
  - wiki/sources/descriptions/mcxiaochenn__TeeForge-CD.md
  - wiki/sources/descriptions/tickernelz__android_kernel_meizu_mblu21.md
  - wiki/sources/descriptions/KiZakiXD__NZeyMod-Manager.md
  - wiki/sources/descriptions/YuanZ1949__oppo-r9sk-root.md
  - wiki/sources/descriptions/daniil43ru__tecno-bg6-root.md
  - wiki/sources/descriptions/VD171__VD-Google.md
  - wiki/sources/descriptions/arash25363__Universal-Recovery-Manager.md
  - wiki/sources/descriptions/joranemla__hotd0g-files.md
  - wiki/sources/descriptions/xplicit-dev__RebirthRoot.md
updated: 2026-12-22
confidence: high
---

# Mobile Trust Boundaries

Android and iOS game security spans **independent trust surfaces** that fail separately. Repackaging, privileged instrumentation, local-data exposure, request replay, and client assertions affect different boundaries—state whether the scenario requires ordinary app access, a developer build, privileged runtime access, kernel control, or server access before drawing conclusions. (source: wiki/sources/skills/mobile-security.md)

## Baseline before analysis

Record **device, OS build, ABI, package signer, entitlements, privilege state, and collection method** before generalizing root, hook, emulator, or integrity signals:

| Dimension | Why it matters |
|-----------|----------------|
| Device / build / ABI | OEM, GKI kernel, signing, and policy vary by release |
| Package signer & entitlements | Debug vs release, sideload, enterprise profiles, iOS entitlements/capabilities |
| Privilege state | App sandbox vs root/jailbreak vs kernel module vs server-side operator |
| Collection method | Static APK, runtime hook, `/proc`, attestation relay, or backend log—each has blind spots |
| Observation source & limits | Who collected the signal and what they could not see |

Apply [[research-rigor]]—mobile behavior is strongly version-, OEM-, entitlement-, signing-, kernel-, and policy-dependent. A root indicator is not proof of cheating; a valid integrity response does not validate arbitrary game logic.

## Boundary map

| Surface | Typical failure mode | Route elsewhere |
|---------|---------------------|-----------------|
| Package / signing | Repackaged APK/IPA, tampered assets accepted locally | [[overviews/mobile-security]] static lane; supply-chain review |
| Runtime / process | Hook/injection, memory tamper, local-data leak | [[frida]], [[zygisk]], [[mobile-anti-cheat]] |
| Platform / device | Root/jailbreak, emulator, SELinux state, attestation | Play Integrity / Key Attestation; [[keyattestation]] |
| Server authorization | Purchase spoof, entitlement bypass, replayed requests | game-server-security (authority, verified purchases) |
| Build / update provenance | Tampered update channel or third-party content | game-supply-chain-security |

Keep **local indicators**, **verified attestation**, **backend decisions**, and **sanctions** separate in written findings.

## Platform integrity specifics

- **SELinux** — mandatory access control applies to root processes too. Record enforcement state, domain, build, and relevant policy denials instead of assigning universal trust or stealth ratings to framework names. (source: wiki/sources/skills/mobile-security.md) For instance, in-memory root utilities like [[rebirthroot]] bypass standard controls by targeting CVE-2026-143466 and CVE-2026-143204 to temporarily overwrite capability settings and SELinux enforcing states for non-destructive security research. (source: wiki/sources/descriptions/xplicit-dev__RebirthRoot.md)
- **OEM install / sideload policy** — vendor ROMs may block modified or re-signed APK installs even after root (ColorOS install gates, KingRoot blacklists, engineer-mode checks). Documented handset studies such as [[oppo-r9sk-root]] treat install-policy bypass as a **separate platform boundary** from Magisk grant or bootloader unlock—record which gate failed (package manager, OEM daemon, or policy file) before attributing “rooted” to full modding eligibility. (source: wiki/sources/descriptions/YuanZ1949__oppo-r9sk-root.md)
- **AVB boot / vbmeta layout** — Magisk-patched `boot` on some OEMs still requires preserving stock **vbmeta** blobs and AVB hash footers inside fixed partition sizes (e.g. full 64 MiB `boot_a` on Unisoc TECNO BG6). Treat boot-image assembly as a **separate platform boundary** from bootloader unlock—incorrect vbmeta/footer handling causes bootloops even when unlock and Magisk patch are otherwise valid. Documented runbooks such as [[tecno-bg6-root]] record those layout constraints for repeatable lab roots. (source: wiki/sources/descriptions/daniil43ru__tecno-bg6-root.md)
- **Dedicated recovery partition** — On devices with a separate recovery image, firmware maintenance is a distinct flashable surface from `boot`/`vendor_boot`. Rooted module tooling such as [[universal-recovery-manager]] performs partition discovery, backup, image validation, controlled flashes, and SHA-256 read-back verification with explicit write confirmation—record whether lab state depends on custom recovery versus recovery-only maintenance when attributing platform integrity. (source: wiki/sources/descriptions/arash25363__Universal-Recovery-Manager.md)
- **Play Integrity** — validate request details, identity, binding, and freshness on the backend before interpreting app/device/account verdicts. Research modules such as [[pif-config-generator]] and [[zamr]] catalog attestation-spoof configs for controlled testing—not proof that production backends accept them. Bundled Magisk/KernelSU + LSPosed suites such as [[android-mods]] ship Play Integrity / Tricky Store AIO packages that spoof build props and hardware keystore attestation on HyperOS/MIUI/AOSP lab devices—the same platform signal family many mobile games consult. (source: wiki/sources/descriptions/PallabKumarS__android-mods.md) [[tee-forge-cd]] (Rust module + WebUI/CLI) refreshes Tricky Store/TEESimulator/OHKM targets on boot, optional bootloader/verified-boot resetprop masking, and user-triggered Keybox sync from a public pool or Qualcomm **RKP** on arm64 lab hardware. (source: wiki/sources/descriptions/mcxiaochenn__TeeForge-CD.md) Device-specific GKI kernel trees such as [[android-kernel-meizu-mblu21]] document measured Play Integrity / key attestation behavior and keybox modes on unlocked Meizu mBlu 21 hardware alongside SUSFS root-hide—lab reference for what verdicts remain on vendor GKI + unlocked boot chains, not a guarantee of production backend acceptance. (source: wiki/sources/descriptions/tickernelz__android_kernel_meizu_mblu21.md) [[nzeymod-manager]] orchestrates NZeyMod ROM import into repackaged Virtual Master guests (Android 11 / Pixel 5 profile) with SHA-256-checked images, spoofed identity profiles, Magisk module sets, and keybox handling—treat as a **virtual collection environment** distinct from physical handsets when recording attestation evidence. (source: wiki/sources/descriptions/KiZakiXD__NZeyMod-Manager.md) [[vd-google]] (VD171; Kotlin Compose rooted app + optional WebUI module; superuser SQLite reads of local RCS/Wallet/DroidGuard/Play Integrity caches; cached attestation expiry + per-app Play Integrity request history; JSON export; zero declared permissions incl. no internet) records **on-device Google integrity artifacts** for lab evidence without live API calls. (source: wiki/sources/descriptions/VD171__VD-Google.md)
- **App Attest (iOS)** — requires server verification of attestations/assertions, including challenge and counter handling; keep development and production context separate. Jailbroken-device oracle tooling such as [[aaoracled]] (OracledDCPatch hooks `devicecheckd` to forge bundle IDs; REST daemon mints attestations for arbitrary App IDs) demonstrates userspace App-ID binding on compromised hardware—not Secure Enclave proof. (source: wiki/sources/descriptions/regulad__aaoracled.md)
- **iOS Application Sandbox** — iOS strictly isolates application data containers, app groups, and extension data. On non-jailbroken devices, escaping this sandbox has traditionally been considered highly difficult. However, developer proof-of-concept exploits like [[bad-query]] and full-featured utilities like [[hotd0g-files]] leverage vulnerabilities like `hotd0g` and `worse_query` on iOS 15 to 27 to successfully escape container restrictions, enabling raw sandbox read/write, cache clearing, and app-data manipulation without requiring a full jailbreak or kernel exploitation. (source: wiki/sources/descriptions/joranemla__hotd0g-files.md)
- **Network trust configuration** — for owned-app transport tests, distinguish debug-only trust anchors from release configuration. Android Network Security Configuration defaults change with target SDK; a successful debug capture does not establish release-build trust or pinning behavior. Custom/native TLS stacks need their own contracts and evidence. See [[mobile-network-trust-evidence]].

Include supported emulators, stock devices, developer builds, OS updates, and service/attestation errors as **controls**. Record unavailable evidence separately from a verified negative result. Linux host APK translation such as [[android-compatibility-layer]] (non-VM Dex on AOSP ART + translated native code; optional seccomp/Landlock namespaces) is a distinct **collection environment** from QEMU emulators or full containerized Android stacks—record whether findings depend on that host-native graphics and translation path. (source: wiki/sources/descriptions/reveny__Android-Compatibility-Layer.md)

## Privilege and instrumentation limits

KernelSU and APatch grant root through kernel components, but a root-enabled app does not execute all code in kernel mode—distinguish user-space credentials, privileged services, kernel components, and their interfaces. Do not infer universal stock-kernel compatibility, interchangeable module APIs, or detectability from a framework name alone.

For dynamic instrumentation, Frida injected/embedded/preloaded modes are **integration modes**, not universal stealth tiers. Bind reports to exact tool revision, target build, entry point, required privilege, and actual evidence source. See [[frida]] observation-limit table and [[mobile-anti-cheat]] detection-finding review.

## Evidence report fields

When documenting mobile security findings, include:

1. **Boundary crossed** — package, runtime, platform, or server
2. **Prerequisite** — device/build, privilege level, signing identity
3. **Artifact** — APK hash, attestation payload, trace, or local indicator
4. **Backend interpretation** — how server policy used (or ignored) the signal
5. **False-positive alternatives** — developer build, custom ROM, stale artifact, unavailable visibility
6. **Unresolved limits** — collection gaps and counterevidence retained

## Related

[[research-rigor]] · [[mobile-anti-cheat]] · [[mobile-network-trust-evidence]] · [[frida]] · [[keyattestation]] · [[android-hardware-attestation-demo]] · [[detector-operations]] · [[overviews/mobile-security]] · [[overviews/anti-cheat]]
