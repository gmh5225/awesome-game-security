---
title: fortnite-linux-vm-m1
kind: entity
topics: [anti-cheat, emulation]
sources:
  - wiki/sources/descriptions/MarkWatney04__fortnite-linux-vm-m1.md
updated: 2026-12-13
confidence: medium
---

# fortnite-linux-vm-m1

**fortnite-linux-vm-m1** (MarkWatney04) 是一个用于在 Apple Silicon (M1/M2/M3) macOS 主机上，通过 QEMU 虚拟机运行 PC 窗口版《堡垒之夜》(Fortnite) 的可复现实验性环境配置与脚本集。由于游戏依赖 Epic 的 [[easy-anti-cheat]] (EAC) 进行严格的安全预检，该项目重点研究了如何模拟满足其虚拟化和平台信任策略所需的硬件和固件状态。(source: wiki/sources/descriptions/MarkWatney04__fortnite-linux-vm-m1.md)

## 虚拟化与平台可信配置

为了绕过或满足 EAC 的反虚拟化政策、TPM 2.0、以及 UEFI 安全启动检查，该环境在 QEMU (基于 Hypervisor.framework) 虚拟机中进行了高度定制的固件及硬件拓扑配置：
- **UEFI Secure Boot & TPM 2.0**: 虚拟机内配置并启用了虚拟安全启动和 TPM 2.0 设备。
- **SMMUv3 IOMMU**: 配置了 ARM SMMUv3 内存管理单元，以满足反作弊系统对硬件 IOMMU 状态的校验。(source: wiki/sources/descriptions/MarkWatney04__fortnite-linux-vm-m1.md)

## 跨架构与 API 翻译层

由于游戏运行在 Fedora 架构的 ARM64 虚拟机内，为了执行 x86-64 Windows 版《堡垒之夜》和 Epic Games Launcher，该方案组合使用了多层兼容与翻译技术：
1. **FEX-Emu**: 在 ARM64 Linux 客户机中提供高性能的 x86-64 用户态指令翻译。
2. **Wine & GE-Proton**: 提供 Windows 应用程序接口 (API) 的兼容和系统调用转换，以便在 Linux 下原生启动 Epic 客户端和游戏引擎。(source: wiki/sources/descriptions/MarkWatney04__fortnite-linux-vm-m1.md)

该项目同时配备了 Python 和 Shell 脚本，用于实现 VM 编排、QMP (QEMU Machine Protocol) 管理和日志监控。对于反作弊检测机制、虚拟机逃逸、硬件仿真以及跨架构兼容性研究人员而言，这是一个非常有价值的工程案例研究。

## 链接

- Repo: https://github.com/MarkWatney04/fortnite-linux-vm-m1

## 相关

[[easy-anti-cheat]] · [[concepts/compatibility-layer]] · [[overviews/emulation]] · [[nixos-epic-eac]] · [[gentoo-eac-v2-fortnite]] · [[concepts/iommu]] · [[overviews/anti-cheat]]
