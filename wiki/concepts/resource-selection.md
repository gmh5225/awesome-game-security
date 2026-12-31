---
title: Resource Selection
kind: concept
topics: [overview]
sources:
  - wiki/sources/skills/overview.md
  - wiki/sources/README-categories.md
updated: 2026-12-31
confidence: high
---

# Resource Selection

Workflow for connecting a concrete question to the awesome-game-security collection: start from the user's object and desired output, select the relevant domain skill, then only the resource layers needed to answer it. (source: wiki/sources/skills/overview.md)

For README section names, link totals, and sub-bucket lists (e.g. `Anti Cheat` → `Detection:DMA`) rely on the regenerated projection `wiki/sources/README-categories.md` when you need a lightweight map; pair with [[repository-navigation]] for deterministic owner/repo lookup. Anchor sizes as of 2026-12-31: `Cheat` **3475**, `Anti Cheat` **1118**, `Game Engine` **169**, `Game Develop` **226**, `DirectX` **81**, `Vulkan` **19**, `Renderer` **18**, `Game Network` **41**, `Some Tricks` **120**, `Game Testing` **28**, platform/emulator lanes `WSA` **11** / `Android Emulator` **16** / `IOS Emulator` **7**, console lanes `GameCube/Wii` **3** / `PlayStation` **23** / `Xbox` **23** / `Nintendo Switch` **15** / `Nintendo 3DS` **5** / `Game Boy` **6** (projection `link_count`; discovery not verification). (source: wiki/sources/README-categories.md)

## Principles

- **Repository membership is discovery, not proof.** Listing in a category does not guarantee capability, endorsement, or compatibility.
- **Route before diving.** Use [[overviews/overview]] skill-routing table to pick the domain; do not force security review onto ordinary graphics or gamedev questions.
- **Layer appropriately.** Prefer [[compiled-wiki]] synthesis; descend to descriptions, archives, or upstream only when the question needs repo-specific detail.
- **Pair with [[research-rigor]]** when elevating README, wiki, or archive text into consequential security conclusions.

## Selection output fields

For each chosen resource, document:

| Field | Purpose |
|-------|---------|
| Original identity/URL | Canonical upstream link from README |
| README location | Category and subcategory for provenance |
| Fit reason | Why this resource matches the task |
| Expected artifact | What the user should inspect (source file, doc section, dump) |
| Version/platform scope | Engine, OS, or build constraints |
| Material limitation | Truncated archive, generated summary, stale fork, etc. |

Use a small comparative table when alternatives serve different roles (e.g. DMA firmware vs analysis backend vs HID bridge). Distinguish collection-listed resources from supplemental upstream sources discovered during verification.

## Data layer order

1. Wiki entity/concept/overview (`wiki/index.md`)
2. `description/{owner}/{repo}/description_en.txt`
3. `archive/{owner}/{repo}.txt` (scoped inspection; not a guaranteed complete checkout)
4. README category bullet

Resolve path casing before constructing local or raw URLs. Extract owner/repo from the GitHub URL, omitting a `.git` suffix. For deterministic section/repo lookup, prefer `.claude/skills/overview/scripts/repository_index.py` over loading the full README or archive tree—see [[repository-navigation]]. (source: wiki/sources/skills/overview.md)

## Maintenance (when requested)

Before adding entries: check duplicates, fork relationships, and category placement. Preserve deep links and document meaningful redirects—changing owner alone does not establish equivalent source identity. README bullet convention:

```markdown
## Category
> Subcategory
- https://github.com/owner/project [Purpose; platform/scope; distinctive value or limitation]
```

## Related

[[compiled-wiki]] · [[repository-navigation]] · [[research-rigor]] · [[overviews/overview]] · [AGENTS](../AGENTS.md)
