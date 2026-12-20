---
title: Kernel Pool Scanning
kind: concept
topics: [anti-cheat, windows-kernel]
sources:
  - wiki/sources/skills/anti-cheat.md
  - wiki/sources/skills/windows-kernel.md
  - wiki/sources/descriptions/kernullist__kn-diff-pool.md
  - wiki/sources/descriptions/ioncodes__pooldump.md
  - wiki/sources/descriptions/hLunaaa__hLunaaa.github.io.md
  - wiki/sources/descriptions/Sentient111__ClearDriverTraces.md
  - wiki/sources/descriptions/gmh5225__Allocating-individual-pages.md
  - wiki/sources/descriptions/starfallreverie__pfnwatch.md
  - wiki/sources/descriptions/hypersenseindia__hypersense-memory-analyzer.md
  - wiki/sources/descriptions/zodiacon__PoolMonXv3.md
  - wiki/sources/README-categories.md
  - wiki/sources/descriptions/Autoplay1999__zDriver.md
updated: 2026-12-20
confidence: high
---

# Kernel Pool Scanning

Anti-cheat and EDR techniques that walk kernel pool allocators to find hidden drivers, shellcode, and executable memory without a matching loaded module. Windows 10 19H1+ **Segment Heap** pool internals materially changed scanner design. Treat allocator internals as hypotheses tied to an exact kernel binary, architecture, configuration, and matching symbols — internal offsets and routing diagrams are not a stable Windows driver interface. Apply [[kernel-evidence-baseline]] before attributing pool tags or table walks to specific drivers; route memory/forensics questions via [[overviews/windows-kernel]]. (source: wiki/sources/skills/anti-cheat.md) (source: wiki/sources/skills/windows-kernel.md)

## Pool allocation contracts

- **`ExAllocatePool2` / `ExAllocatePool3`:** minimum Windows 10 version 2004; Pool2 zero-initializes by default unless `POOL_FLAG_UNINITIALIZED`; at `DISPATCH_LEVEL`, Pool2 requires nonpaged allocation — do not assume Pool2 automatically falls back on older kernels.
- **Attribution:** pool tags are caller-supplied labels for debugging — leads for attribution, not cryptographic driver identities. A rare tag, shared tag, or `pooltag.txt` lookup cannot alone establish which signed binary allocated a buffer or that a hidden driver is present.
- **Forensic tables:** `PiDDBCacheTable`, `MmUnloadedDrivers`, `PoolBigPageTable` require exact-build definitions, collection method, retention/coverage limits, and supporting artifacts — missing or malformed data can reflect incompleteness, stale symbols, reuse, or corruption.
- **KDP / Secure Pool:** historical KDP architecture describes static data protection and dynamic secure-pool allocations using VBS/SLAT — not evidence that every Pool3 allocation on a present machine is protected; establish applicable API, protection state, region lifecycle, and trustworthy hypervisor/policy path.
- **Review evidence:** for an authorized image, record provenance/hash, acquisition time, OS/architecture, symbol identity, parser version, and unavailable regions; keep allocation facts, ownership hypotheses, and security conclusions separate. A negative scan describes parser coverage for the retained snapshot — not proof that all prior driver activity was observed. (source: wiki/sources/skills/windows-kernel.md)

## Why Segment Heap matters

Cheat drivers often allocate in **NonPagedPool** for shellcode, hook tables, and manually mapped images. Segment Heap (19H1+) split allocation paths (kLFH, VS, Segment, Large), XOR-encoded headers via **HeapKey**, and isolated metadata. Scanners must decode chunk headers and traverse allocator structures or risk false positives. (source: wiki/sources/skills/anti-cheat.md)

## Scan targets

1. **BigPool / large allocations** — walk `nt!PoolBigPageTable`; flag large chunks with no corresponding `DRIVER_OBJECT` or loaded module (common manual-map driver footprint).
2. **VS allocator chunks** — traverse `_SEGMENT_HEAP → VsContext → SubsegmentList`; decode `_HEAP_VS_CHUNK_HEADER` with `real_sizes = encoded_header ^ chunk_address ^ HeapKey`; inspect PoolTag and executable content.
3. **kLFH buckets** — `_SEGMENT_HEAP → LfhContext → Buckets[]`; randomized block placement and LfhKey-encoded FreeHint complicate adjacency heuristics; size-bucket grooming patterns can still be anomalous.
4. **Suspicious PoolTag** — cross-reference tags against known-good databases (`pooltag.txt`); tags present in pool but absent from any loaded module are suspicious.
5. **Executable NonPagedPool** — X-permission chunks without a backing module; content scan for cheat signatures, ROP gadgets, syscall stubs.
6. **Heap integrity** — validate build-specific `_SEGMENT_HEAP` layout/signature; verify VS header encoding consistency; tampered metadata may indicate heap exploitation.

## Scanner prerequisites

- `nt!RtlpHpHeapGlobals` (HeapKey, LfhKey) — often via pattern scan
- `nt!ExpPoolQuotaCookie` — ProcessBilled decoding
- Per-pool-type `_SEGMENT_HEAP` instances via `nt!PoolVector`
- Allocation-path routing (size → kLFH / VS / Segment / Large)

## KDP integration

Detection rule tables can live in **Kernel Data Protection (KDP) Secure Pool** (`ExAllocatePool3` + KDP). Correctly configured KDP can protect selected pages from ordinary VTL0 writes—including kernel R/W primitives—while hypervisor and policy paths remain trustworthy. (source: wiki/sources/skills/anti-cheat.md)

## Driver load forensics

Complementary to pool walks, anti-cheat inspects kernel bookkeeping tables for hostile driver activity. (source: wiki/sources/skills/windows-kernel.md)

| Artifact | Role |
|----------|------|
| **PiDDBCacheTable** | Historical driver load hashes + timestamps; detects BYOVD or test-signed loads; attackers may try post-load entry removal |
| **MmUnloadedDrivers** | Circular buffer of recently unloaded drivers (name + address range); not user-clearable; flags load-unload-reload patterns |
| **PoolBigPageTable** | Maps large (≥ page) pool allocations to owning driver tag; finds manual-map memory without a loaded module |

Offensive **driver trace cleaning** research such as [[hlunaaa-github-io]] documents **CI.dll** and **BigPool cache** artifacts targeted when hiding manual-map / BYOVD loads from PiDDBCache and pool-walk scanners — the hide side of the same forensics table. (source: wiki/sources/descriptions/hLunaaa__hLunaaa.github.io.md) Kernel driver samples such as [[clear-driver-traces]] (Sentient111; MmUnloadedDrivers, PiDDBCacheTable, code-integrity hash caches; build-specific offsets; README Driver Trace Cleaner) and [[zdriver]] (Autoplay1999; major function dispatch hijacking, PiDDBCacheTable and MmUnloadedDrivers footprint removal; driverless module research) (source: wiki/sources/descriptions/Autoplay1999__zDriver.md) implement the same artifact-removal lane for AC / driver forensics research. (source: wiki/sources/descriptions/Sentient111__ClearDriverTraces.md)

**Pool tag forensics:** every `ExAllocatePoolWithTag` / `ExAllocatePool2` allocation carries a 4-byte tag — scan for known cheat-driver signatures via `pooltag.txt`, PoolMon, or WinDbg `!poolfind`. Tags present in pool but absent from any loaded module are suspicious.

## Legacy vs modern pool walks

Pre-19H1 linear traversal via inline `_POOL_HEADER.BlockSize` **no longer works** under Segment Heap — scanners must route by allocation path (kLFH / VS / Segment / Large) and decode XOR-encoded VS headers. (source: wiki/sources/skills/windows-kernel.md)

## Snapshot / diff forensics

Before/after **Big Pool snapshots** compared via driver-backed tooling such as [[kn-diff-pool]] (kernel capture + Go TUI diff) help isolate **new allocations** after a driver load, cheat attach, or suspected leak — complementary to one-shot PoolMon / WinDbg walks when triaging object leaks or manual-map footprints. (source: wiki/sources/descriptions/kernullist__kn-diff-pool.md)

## Interactive enumeration / dump

GUI monitors such as [[poolmonxv3]] poll live pool tags via `NtQuerySystemInformation`, enrich tags from WinDbg’s `pooltag.txt`, and highlight allocation deltas between refreshes — a lightweight alternative to WinDbg `!pool` walks when spotting new driver or cheat pool consumers. (source: wiki/sources/descriptions/zodiacon__PoolMonXv3.md) Tools such as [[pooldump]] scan kernel pool pages to list allocation blocks (tags, sizes, owning drivers) and dump specific pool contents — useful when recovering manually mapped images (e.g. EAC manual-map DLL extraction) or inspecting driver/rootkit pool artifacts without a full live debugger session. (source: wiki/sources/descriptions/ioncodes__pooldump.md)

## Non-pool allocation evasion

Offensive research such as [[allocating-individual-pages]] allocates isolated kernel pages via `MmAllocateIndependentPagesEx` and related non-standard paths to avoid pool-tag tracking and BigPool walks — a complementary hide technique to [[nullmap]] pool cleanup and [[revert-mapper]] post-map scrubbing. (source: wiki/sources/descriptions/gmh5225__Allocating-individual-pages.md)

## Page-table / PFN monitoring

Remote kernel reads that map a protected process's physical pages must install PTEs somewhere in kernel address space. PoCs such as [[pfnwatch]] build a PFN bitmap from the target's page tables and periodically scan kernel PTEs for matches — catching `MmCopyMemory`, `MmMapIoSpace`, and direct PTE manipulation without pool-tag or reference-count heuristics alone. Complementary to BigPool walks and Segment Heap scans, not a drop-in replacement. (source: wiki/sources/descriptions/starfallreverie__pfnwatch.md) Usermode **live-process** Moneta workflows such as [[hypersense-memory-analyzer]] walk virtual regions/subregions on a selected process with PE/.NET parsing and IOC filters—no kernel driver—beside PTE watch PoCs for game-integrity triage on authorized hosts. (source: wiki/sources/descriptions/hypersenseindia__hypersense-memory-analyzer.md)

## Related

[[kernel-evidence-baseline]] · [[driver-trust-boundaries]] · [[kernel-callbacks]] · [[byovd]] · [[hvci]] · [[etw-threat-intelligence]] · [[kernel-codecave-poc]] · [[revert-mapper]] · [[allocating-individual-pages]] · [[pfnwatch]] · [[hypersense-memory-analyzer]] · [[kn-diff-pool]] · [[poolmonxv3]] · [[pooldump]] · [[overviews/windows-kernel]] · [[overviews/anti-cheat]]
