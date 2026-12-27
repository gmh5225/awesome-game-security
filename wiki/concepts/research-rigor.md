---
title: Research Rigor
kind: concept
topics: [overview]
sources:
  - wiki/sources/skills/anti-cheat.md
  - wiki/sources/skills/overview.md
  - wiki/sources/skills/game-engine.md
  - wiki/sources/skills/mobile-security.md
  - wiki/sources/skills/reverse-engineering.md
  - wiki/sources/skills/windows-kernel.md
  - wiki/sources/descriptions/xihedun-2026__Ponytail-Risk-.md
  - wiki/sources/descriptions/thatskriptkid__re-harness.md
  - wiki/sources/descriptions/P4nda0s__IDA-NO-MCP.md
  - wiki/sources/descriptions/2akouwu__reverify.md
  - wiki/sources/descriptions/IZxMD__ac-compat-research.md
  - wiki/sources/descriptions/0111-0222__uc-mcp.md
  - wiki/sources/descriptions/JoasASantos__REA-Prompts.md
  - wiki/sources/descriptions/ANTI-CHEAT-OBSERVATORY__ANTI-CHEAT-OBSERVATORY.github.io.md
  - wiki/sources/descriptions/jakub-charkiewicz__anti-cheat-ban-report-2026.md
  - wiki/sources/descriptions/jakub-charkiewicz__anti-cheat-database.md
  - wiki/sources/descriptions/smoothjazzchazz__game-integrity-code.md
  - wiki/sources/descriptions/bgrubbs1__ida-proofmark.md
  - wiki/sources/descriptions/Leeksov__ace-security-research.md
updated: 2026-12-03
confidence: high
---

# Research Rigor

Cross-cutting evidence discipline for factual synthesis, detector assessment, and consequential security claims in the awesome-game-security corpus. Pair the matching domain skill (e.g. [[overviews/anti-cheat]], [[overviews/dma-attack]]) with research-rigor when converting README listings, wiki prose, or archive snippets into actionable conclusions. Use with the selected domain skill when the task asks for technical conclusions—not merely resource discovery. (source: wiki/sources/skills/overview.md)

## Principles

- Treat README entries, generated descriptions, [[compiled-wiki]] pages, and archives as **discovery/provenance** layers—not automatic proof of embedded claims.
- Verify citation identity: confirm the source text supports the exact claim being stated.
- **Evidence reconciliation:** when generated layers (wiki, description, archive) or historical snapshots disagree, inspect primary documentation or source at a known revision; keep collection revision and capture/generation dates separate from upstream version. Multiple generated layers from one source are not independent corroboration; missing archive content does not establish upstream absence. (source: wiki/sources/skills/overview.md)
- Separate **observation**, **finding**, **attribution**, and **action** in written output.
- Separate **automated scoring** from **enforcement action** when evaluating operator AC stacks—platforms such as [[ponytail-risk]] default to shadow mode so rule/AI signals feed human review rather than immediate bans. (source: wiki/sources/descriptions/xihedun-2026__Ponytail-Risk-.md)
- Do not import fixed detection thresholds or confidence values without representative calibration and validation for the target environment.
- Narrow the conclusion or report it as inconclusive when evidence is missing or contradictory.
- Retain complete **evidence packages** for detector findings: raw artifact or immutable reference, timestamps/ordering, schema/game/detector versions, feature transforms, threshold/model version, sample counts, provenance, contradictory evidence, limitations, and the exact rule that fired. (source: wiki/sources/skills/anti-cheat.md)

## When to apply

| Query type | Pair with |
|------------|-----------|
| Claim validation, citation checks | matching domain overview |
| Detector evaluation, false-positive rates | [[overviews/anti-cheat]] or relevant detection lane |
| Engine globals, offsets, SDK dumps | [[overviews/game-engine]] + [[unreal-object-model]] / [[il2cpp]] / [[source-netvars]] |
| Mobile root/hook/emulator/integrity claims | [[overviews/mobile-security]] + [[mobile-anti-cheat]] |
| RE tool stealth/coverage, deobfuscation claims | [[overviews/reverse-engineering]] + [[dynamic-binary-instrumentation]] / [[mixed-boolean-arithmetic]] |
| Kernel offsets, pool layouts, callback/ETW bypass claims | [[overviews/windows-kernel]] + [[driver-trust-boundaries]] / [[kernel-pool-scanning]] |
| Evidence conflicts across sources | domain skill + this page |
| Linux kernel AC architecture feasibility | [[overviews/anti-cheat]] + [[ac-compat-research]] |

Architecture feasibility studies such as [[ac-compat-research]] (IZxMD; vendor-agnostic Linux kernel AC hosting without virtualization as the primary approach) subject non-virtualized design options to **rigorous falsification** and document LSM/signing/isolation/ABI constraints from public sources—pair with [[research-rigor]] when elevating such dossiers into platform conclusions. (source: wiki/sources/descriptions/IZxMD__ac-compat-research.md)

Early formal game-semantics work such as [[game-integrity-code]] (smoothjazzchazz; Lean 4 manuscript mirror) models how an authoritative implementation might accept only histories matching an abstract legal state-transition spec under adversarial conditions—pair with [[research-rigor]] before treating exploratory definitions as deployment or security theorems. (source: wiki/sources/descriptions/smoothjazzchazz__game-integrity-code.md)

Curated AC catalogs such as [[anti-cheat-observatory]] keep **version-scoped claims**, evidence origins, and dispute state explicit in Git-backed JSON rather than treating RSS or GitHub discovery hits as verified findings—use as a reference map, not as standalone proof of live product behavior. (source: wiki/sources/descriptions/ANTI-CHEAT-OBSERVATORY__ANTI-CHEAT-OBSERVATORY.github.io.md)

Publisher enforcement transparency datasets such as [[anti-cheat-ban-report-2026]] (jakub-charkiewicz; CC BY 4.0 JSON/CSV of 2026 ban figures) record only **verbatim** publisher disclosures with per-row source URLs and counting metadata—do not conflate disclosed ban totals with blocked cheat attempts, device blocks, or cross-title rankings. (source: wiki/sources/descriptions/jakub-charkiewicz__anti-cheat-ban-report-2026.md)

Comparable deployment datasets such as [[anti-cheat-database]] (jakub-charkiewicz; CC BY 4.0 JSON/CSV rows for ~72 PC titles) attach **official-source citations** and **last-verified** dates to kernel-level flags, ban/HWID policy, Steam Deck notes, and publisher Secure Boot/TPM statements; treat bundled **editorial detection-strength** ratings as comparative metadata, not operational detector scores. (source: wiki/sources/descriptions/jakub-charkiewicz__anti-cheat-database.md)

Authorized vendor **control-plane** assessments such as [[ace-security-research]] (Leeksov; Tencent ACE developer console/CDN/backend) separate **confirmed** vs **blocked** findings, attach stepwise reproduction and impact analysis, and ship automation only as evidence helpers—pair with [[research-rigor]] before generalizing IDOR/OAuth/CDN conclusions across environments or disclosure timelines. (source: wiki/sources/descriptions/Leeksov__ace-security-research.md)

Engine globals, object layouts, metadata formats, and helper APIs vary by engine branch, build configuration, platform, and game modifications—verify the exact version and binary artifacts before generalizing signatures or offsets. (source: wiki/sources/skills/game-engine.md)

Mobile root visibility, hook detection, emulator heuristics, and attestation outcomes vary by Android/iOS version, OEM policy, GKI kernel, signing, and entitlement state—verify device/build before generalizing detector or bypass conclusions. (source: wiki/sources/skills/mobile-security.md)

DBI coverage, trap-and-emulate latency, deobfuscation completeness, and anti-debug bypass effectiveness vary by binary build, Windows version, integrity checks, and timing defenses—record hash, tool version, and measured evidence before generalizing stealth or recovery claims. (source: wiki/sources/skills/reverse-engineering.md)

Undocumented kernel structures, offsets, globals, and allocator internals vary by Windows build, architecture, and configuration — verify against symbols and runtime observations for the exact target before generalizing PoCs, pool parsers, or forensic heuristics; distinguish documented contracts, observed host state, and inferred internals. (source: wiki/sources/skills/windows-kernel.md)

LLM-assisted static RE should ground conclusions in disassembler/decompiler evidence (pseudocode, xrefs, FLIRT IDs) from tool APIs rather than model speculation—read-only agent harnesses such as [[re-harness]] enforce IDA/IDASQL-backed workflows for auditable outputs (source: wiki/sources/descriptions/thatskriptkid__re-harness.md); file-export bridges such as [[ida-no-mcp]] materialize decompilation, xref metadata, and call graphs as plain files for AI IDEs without live MCP, keeping analysis anchored to IDA output rather than model invention (source: wiki/sources/descriptions/P4nda0s__IDA-NO-MCP.md); byte-level claim checkers such as [[reverify]] run deterministic VERIFIED/REFUTED/INCONCLUSIVE gates against PE/ELF/Mach-O bytes in a reconstruction-agent loop with an established-facts ledger, refuting model hallucinations before they propagate (source: wiki/sources/descriptions/2akouwu__reverify.md); IDA-local [[ida-proofmark]] stores analyst notes with ≤16-byte anchors in a JSON sidecar and re-verifies unchanged/moved/ambiguous/not-found status across IDB revisions without network or IDB writes. (source: wiki/sources/descriptions/bgrubbs1__ida-proofmark.md) Curated agent instruction templates such as [[rea-prompts]] encode the same evidence discipline—static analysis first, explicit fact vs hypothesis separation—for REA workflows spanning games, AC/DMA, kernels, and mobile targets. (source: wiki/sources/descriptions/JoasASantos__REA-Prompts.md)

Community forum knowledge retrieved via MCP bridges such as [[uc-mcp]] (0111-0222; read-only UnknownCheats search via session cookies; UTC timestamps + staleness labels flag outdated offsets and bypass write-ups) remains **discovery/provenance**—verify against live binaries, patches, and primary documentation before acting on offset or bypass claims. (source: wiki/sources/descriptions/0111-0222__uc-mcp.md)

## Skill quality baseline

The 2026-09-09 skill quality review corrected legacy firmware-tier, EPT/DMA, attestation, kernel layout, WHP, graphics capture, and input-concealment overgeneralizations across domain skills. Limited routing evaluation (38/40 primary matches on 40 public cases) measures agreement with predefined acceptable routes—not task-answer accuracy or production error rates. See [[overviews/overview]] catalog-maintenance section for coverage-roadmap gaps. (source: wiki/sources/skills/overview.md)

## Related

[[compiled-wiki]] · [[resource-selection]] · [[repository-navigation]] · [[driver-trust-boundaries]] · [[input-provenance]] · [[detector-operations]] · [[mobile-anti-cheat]] · [[overviews/overview]] · [[overviews/anti-cheat]] · [[overviews/mobile-security]] · [AGENTS](../AGENTS.md)
