---
title: Compiled Wiki
kind: concept
topics: [overview]
sources:
  - wiki/sources/skills/overview.md
  - wiki/sources/README-categories.md
  - wiki/AGENTS.md
updated: 2026-12-28
confidence: high
---

# Compiled Wiki

Karpathy-style **compiled knowledge wiki** under `wiki/`, maintained by `scripts/update-wiki-cli.py` (Cursor CLI in CI). It sits between immutable upstream sources (README, `.claude/skills/`, `description/**`) and raw archives, offering citation-aware synthesis for agents and humans. Generated wiki pages are discovery aids—follow their original citations before adopting technical claims. (source: wiki/sources/skills/overview.md) (source: wiki/AGENTS.md)

The orchestrator also projects a **README category map** into `wiki/sources/README-categories.md` (link counts + section names regenerated each scan; sub-buckets such as `Detection:DMA` live under `Anti Cheat`, not as separate top-level README sections). The scan header’s **41** top-level README `##` headings include meta sections (`How to contribute?`, `Skills for AI Agents`, `Contents`, `Donate`) plus resource categories; the projection body lists **37** resource headings (incl. empty `NeverC & NeverD`). Representative graphics/platform sizes in the projection: `Game Engine` **166**, `Game Develop` **226**, `DirectX` **80**, `Vulkan` **18**, `OpenGL` **4**, `Renderer` **18**; console lanes `Nintendo Switch` **15** / `Nintendo 3DS` **5** / `PlayStation` **21** / `Xbox` **23**; platform/emulator lanes `WSA` **11** / `Android Emulator` **16**; security-dense `Cheat` **3461** and `Anti Cheat` **1116** remain the largest buckets; `Game Boy` **6** / `GameCube/Wii` **3**. Use it with [[repository-navigation]] when you need counts or headings without opening the full README. (source: wiki/sources/README-categories.md)

For deterministic section/repo lookup without loading the full README, use `.claude/skills/overview/scripts/repository_index.py`—see [[repository-navigation]]. (source: wiki/sources/skills/overview.md)

## Layout

| Need | Path |
|------|------|
| Catalog | `wiki/index.md` |
| Schema / conventions | `wiki/AGENTS.md` |
| Domain overviews | `wiki/overviews/<topic>.md` (aligned with skill topics) |
| Concepts | `wiki/concepts/<slug>.md` |
| Entities (tools/projects) | `wiki/entities/<slug>.md` |
| Activity log | `wiki/log.md` |
| Raw projections (regenerated) | `wiki/sources/**` |

Projections under `wiki/sources/` are gitignored placeholders regenerated each scan; agents read fresh copies at ingest time.

## Position in repository layers

The collection exposes four discovery layers (layer 0 is this wiki): (source: wiki/sources/skills/overview.md)

| Layer | Path | Role |
|-------|------|------|
| 0 — Compiled wiki | `wiki/` | Topical synthesis and cross-project connections |
| 1 — Resource index | `README.md` | Actual categories, subcategories, URLs, short descriptions |
| 2 — Descriptions | `description/{owner}/{repo}/description_en.txt` | Generated concise summaries (not independent verification) |
| 3 — Archives | `archive/{owner}/{repo}.txt` | Captured source trees (may exclude files or truncate) |

A direct project question can start with its README entry or description; reading the entire wiki is unnecessary. For exact capability claims, verify upstream documentation or source at a known revision. See [[resource-selection]] for provenance fields and [[research-rigor]] for evidence reconciliation when layers disagree.

## Usage

For topical questions (DMA, EAC, Present hooks, HVCI, …): start at [[overviews/overview]] or `wiki/index.md`, then the matching overview and concept pages. Fall back to skills and `description/` summaries if a page is missing. Not every skill has a matching wiki overview—check the catalog or skill directory first.

## Related

[[overviews/overview]] · [[resource-selection]] · [[repository-navigation]] · [[research-rigor]] · [AGENTS](../AGENTS.md)
