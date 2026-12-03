---
title: Anti-Cheat Ban Report 2026
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/jakub-charkiewicz__anti-cheat-ban-report-2026.md
  - wiki/sources/README-categories.md
updated: 2026-12-03
confidence: high
---

# Anti-Cheat Ban Report 2026

**Anti-Cheat Ban Figures 2026** ([jakub-charkiewicz](https://github.com/jakub-charkiewicz/anti-cheat-ban-report-2026)) is an open **CC BY 4.0** dataset of **publisher-attributed** anti-cheat enforcement numbers for 2026. Figures are copied verbatim from official Steam posts, blogs, or websites—no estimates, cross-period totals, or league-table rankings. (source: wiki/sources/descriptions/jakub-charkiewicz__anti-cheat-ban-report-2026.md)

## Row schema

Structured **JSON** (with matching **CSV** per project docs) includes, per announcement:

- Game and publisher
- Ban count and what was measured
- Time period and optional context
- Primary source metadata (URLs to the publisher’s own disclosure)

Use row **counting metadata** to separate account bans from blocked cheat attempts or device blocks when publishers publish different metrics. (source: wiki/sources/descriptions/jakub-charkiewicz__anti-cheat-ban-report-2026.md)

## Audience and placement

Targets game security researchers, anti-cheat analysts, and journalists who need **citable** enforcement transparency across titles (e.g. Apex Legends, Battlefield 6, Escape from Tarkov). Complements deployment reference data in [[anti-cheat-database]] and dossier-style catalogs such as [[anti-cheat-observatory]]; pair publisher-reported counts with [[research-rigor]]—they describe disclosed enforcement, not live detector performance. (source: wiki/sources/descriptions/jakub-charkiewicz__anti-cheat-ban-report-2026.md)

Listed under **Anti Cheat** (Guide / dataset lane). (source: wiki/sources/README-categories.md)

## Links

- Repo: https://github.com/jakub-charkiewicz/anti-cheat-ban-report-2026

## Related

- [[overviews/anti-cheat]] — commercial AC boundaries and enforcement reporting context
- [[concepts/research-rigor]] — publisher-sourced vs operational claim discipline
- [[anti-cheat-database]] — jakub-charkiewicz sibling CC BY 4.0 per-title AC deployment dataset