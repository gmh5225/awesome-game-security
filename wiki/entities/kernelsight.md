---
title: KernelSight
kind: entity
topics: [mobile-security, reverse-engineering]
sources:
  - wiki/sources/descriptions/husoelrey__kernelsight.md
updated: 2026-12-20
confidence: high
---

# KernelSight

**KernelSight** is a VPN-less Android firewall, bandwidth shaper, and application traffic inspector powered by Linux kernel-level **eBPF** (extended Berkeley Packet Filter) technology and root privileges. Running directly at the kernel boundary via Kotlin, Jetpack Compose, and native ARM64 eBPF engines, it manages per-app rules without occupying the device's single local VPN slot. (source: wiki/sources/descriptions/husoelrey__kernelsight.md)

Key features of KernelSight include:
- **Background Internet Blocker:** Blocks network traffic for specified applications running in the background.
- **Per-App Foreground Speed Limiter:** Imposes bandwidth-shaping policies and speed limits on specific applications.
- **Connection Telemetry Viewer:** Offers a live tracepoint-based traffic viewer with integrated DNS and endpoint resolution.

KernelSight is specifically designed for security researchers, reverse engineers, and advanced users looking to audit, control, and analyze network activities on rooted Android devices. It operates on modern **GKI (Generic Kernel Image) 6.6** kernels using `cgroup skb` and tracepoints without modifying system partitions. (source: wiki/sources/descriptions/husoelrey__kernelsight.md)

It fits the Android network auditing and eBPF tooling lane beside other mobile kernel-level monitors and traffic capture instruments such as [[ebpf-analyzer]], [[peetch]], [[stackplz]], and the [[android-ebpf]] example corpus.

## Links

- Repo: https://github.com/husoelrey/kernelsight

## Related

[[overviews/mobile-security]] · [[mobile-network-trust-evidence]] · [[ebpf-analyzer]] · [[peetch]] · [[stackplz]] · [[android-ebpf]]
