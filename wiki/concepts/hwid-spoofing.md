---
title: HWID Spoofing
kind: concept
topics: [game-hacking, anti-cheat]
sources:
  - wiki/sources/skills/game-hacking.md
  - wiki/sources/descriptions/SamuelTulach__negativespoofer.md
  - wiki/sources/descriptions/Th3Spl__PerfectSMBios.md
  - wiki/sources/descriptions/gmh5225__HWID-Kernel-Spoofer.md
  - wiki/sources/descriptions/GJR787878__DeviceResetSpoofer.md
  - wiki/sources/descriptions/odzhan__hwid.md
  - wiki/sources/descriptions/divagr18__gpu-instance-fingerprint.md
  - wiki/sources/descriptions/CashierScissors__HWID-Spoofer-robrun-rust-tarkov-fortnite.md
  - wiki/sources/descriptions/rhinkcaff__The-Void.md
  - wiki/sources/descriptions/TyTonTech__TyTonDetector.md
  - wiki/sources/descriptions/faynekitty__FortniteSpoofer.md
  - wiki/sources/descriptions/cellirays__Umbrella-HWID-Tool.md
  - wiki/sources/descriptions/AlbertCodex__kry-identity-shield.md
  - wiki/sources/descriptions/Umbrella-Spoofer__UmbrellaSpoofer.md
  - wiki/sources/descriptions/AliElKassem0__hwid-shield.md
updated: 2026-12-25
confidence: medium
---

# HWID Spoofing

Techniques that **replace or mask hardware identifiers** queried by anti-cheat, launcher, or platform ban systems. Spoofing targets the *reported* identity seen by user-mode collectors—not necessarily the underlying firmware or bus topology. A changed serial in one API response does not prove all observers see the same value or that gameplay misconduct occurred. (source: wiki/sources/skills/game-hacking.md)

## Common targets

| Identifier | Typical query path |
|------------|-------------------|
| Disk serial | `IOCTL_STORAGE_QUERY_PROPERTY`, SMART |
| NIC MAC | NDIS `OID_802_3_PERMANENT_ADDRESS` |
| SMBIOS | Motherboard serial, system UUID, BIOS vendor |
| GPU | Registry or NVAPI/ADL serial queries; CUDA compute output may also distinguish identical chips (see [[gpu-instance-fingerprint]]) |
| Monitor | EDID display serial |
| Volume | `NtQueryVolumeInformationFile` |
| TPM | Endorsement Key fingerprint |

## Technique classes

- **Filter driver IOCTL interception** — return substituted serial/MAC in driver responses
- **Registry cache patching** — modify cached hardware IDs the OS or AC reads
- **SMBIOS table patching** — edit raw SMBIOS memory region before query
- **NIC driver hook** — replace MAC in NDIS miniport responses
- **Coordinated spoofers** — rotate multiple identifiers together to defeat composite fingerprints

Kernel-mode samples such as [[hwid-kernel-spoofer]] (gmh5225; C/C++; kernel driver development; cheat / HWID), [[cashierscissors-hwid-spoofer-robrun-rust-tarkov-fortnite]] (CashierScissors; kernel-driver; bypasses BattlEye, Xenuine, Easy Anti-Cheat; for Robrun, Tarkov, Fortnite, Rust) and user-mode/registry-oriented tools such as [[negativespoofer]] (SamuelTulach; C++; cheat / HWID) illustrate common implementation lanes. Integrated utilities like [[umbrella-hwid-tool]] (cellirays; TypeScript/React Vite UI + kernel driver; disk serial, MAC, and SMBIOS spoofing with registry/tracing file cleanup targeting EAC/BE) combine interactive, modern frontends with low-level kernel driver and registry spoofing logic. Multi-vector, temporary/permanent hybrid spoofers such as [[the-void]] (rhinkcaff; C#/C++; boot-session and permanent modes; targets SMBIOS, disk volume, NIC MAC, GPU details, and registry with snapshotted pre-apply rollbacks; bypasses Vanguard, EAC, and BattlEye) offer coordinated hardware evasion across multiple layers. UEFI pre-boot SMBIOS spoofing such as [[perfectsmbios]] (Th3Spl; UEFI; cheat / HWID) operates before the OS loads. Mobile post-clear identity rotation such as [[device-reset-spoofer]] (GJR787878; Android; cheat / HWID) sits in a parallel mobile ban-evasion lane. Temporary user-mode and registry identity cyclers like [[fortnitespoofer]] (faynekitty; C++/C; rotates MAC, performs storage serialization, registry cleaning, TempFS operations, and timestamp desync via MinHook; targets Fortnite/EAC) study how to temporarily mask hardware profiles while sanitizing forensic and telemetry traces. (source: wiki/sources/descriptions/gmh5225__HWID-Kernel-Spoofer.md) (source: wiki/sources/descriptions/SamuelTulach__negativespoofer.md) (source: wiki/sources/descriptions/Th3Spl__PerfectSMBios.md) (source: wiki/sources/descriptions/GJR787878__DeviceResetSpoofer.md) (source: wiki/sources/descriptions/CashierScissors__HWID-Spoofer-robrun-rust-tarkov-fortnite.md) (source: wiki/sources/descriptions/rhinkcaff__The-Void.md) (source: wiki/sources/descriptions/faynekitty__FortniteSpoofer.md) (source: wiki/sources/descriptions/cellirays__Umbrella-HWID-Tool.md)

## Defensive inventory

Read-only baseline collectors such as [[odzhan-hwid]] (odzhan; C++20 console; WMI/SetupAPI/IP Helper/TBS/CNG/NVML; per-field provenance, confidence, mutability, availability, and JSON output; no composite fingerprint) help AC analysts map which identifiers Windows exposes and how reliably each can be queried before designing spoof detection. (source: wiki/sources/descriptions/odzhan__hwid.md) Hardware verification and auditing suites like [[umbrellaspoofer]] (Umbrella-Spoofer; Go) capture and compare pre- and post-workstation snapshots of SMBIOS details, disk serials, volume GUIDs, and MAC addresses to audit and diff hardware modifications side-by-side. (source: wiki/sources/descriptions/Umbrella-Spoofer__UmbrellaSpoofer.md) Multi-source fingerprinting and verification toolkits such as [[hwid-shield]] (AliElKassem0; C++20; 5-layer detection engine including timing analysis, registry scans, and hook detection; integrated inline-hooking spoofer and web dashboard) enable dual-sided hardware profiling and evasion auditing. (source: wiki/sources/descriptions/AliElKassem0__hwid-shield.md) Compute-side research such as [[gpu-instance-fingerprint]] (divagr18; CuPy atomic-contention probe + passive PyTorch `index_add` channel; separates physically identical NVIDIA GPUs from CUDA numeric results; bundled forgery/reboot/defense experiments) shows identity signals that bypass registry serial reads—relevant to cloud GPU tenancy and shared-fleet side-channel study. (source: wiki/sources/descriptions/divagr18__gpu-instance-fingerprint.md) Integrative host diagnostic scanners like [[tytondetector]] (Rust/egui) perform cross-layer analysis on PCIe devices, USB connections, system configurations, and driver signatures to spot mismatched hardware identifiers, identify setup history for unplugged hardware, and flag HWID spoofers. (source: wiki/sources/descriptions/TyTonTech__TyTonDetector.md) User-mode identity and anti-spoofing SDKs like [[kry-identity-shield]] (AlbertCodex; C++; physical unclonable function timing, clock drift, firmware integrity, and OS timeline correlation with an eight-model neural network ensemble) uniquely identify machines and detect hardware spoofers, virtual machines, or cloud environments without requiring kernel-mode drivers or administrator privileges. (source: wiki/sources/descriptions/AlbertCodex__kry-identity-shield.md)

## Defensive limits

- Compare **multiple independent sources** (WMI, driver IOCTL, firmware tables, attestation) before treating a mismatch as spoofing
- Spoofed values may revert after reboot unless firmware or driver persistence is established
- Shared hardware profiles, VMs, and legitimate repair workflows produce overlapping signals
- Pair with [[network-environment-evidence]] for account/device association—not serial substitution alone

## Related

[[network-environment-evidence]] · [[the-void]] · [[device-reset-spoofer]] · [[hidemyandroid]] · [[byovd]] · [[tytondetector]] · [[fortnitespoofer]] · [[umbrella-hwid-tool]] · [[umbrella-hwid-resp-tool]] · [[umbrellaspoofer]] · [[hwid-shield]] · [[overviews/game-hacking]] · [[overviews/anti-cheat]]