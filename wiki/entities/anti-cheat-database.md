---
title: Anti-Cheat Database
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/jakub-charkiewicz__anti-cheat-database.md
  - wiki/sources/README-categories.md
updated: 2026-12-03
confidence: high
---

# Anti-Cheat Database

**Anti-Cheat Database** ([jakub-charkiewicz](https://github.com/jakub-charkiewicz/anti-cheat-database)) is an open **CC BY 4.0** reference dataset documenting which commercial anti-cheat products protect dozens of popular PC titles and how those protections are configured. Each game ships as structured **JSON** (with **CSV** noted in project docs) rather than informal wiki tables. (source: wiki/sources/descriptions/jakub-charkiewicz__anti-cheat-database.md)

## Per-game fields

Typical rows record:

- Named anti-cheat product (e.g. [[easy-anti-cheat]], [[battleye]], [[vanguard]])
- Whether protection runs at **kernel level**
- Ban policy signals (account vs hardware ID enforcement)
- Editorial **detection-strength** ratings (comparative, not live enforcement telemetry)
- **Valve Steam Deck** compatibility notes
- Publisher statements on **Secure Boot** and **TPM 2.0** requirements
- Citations to official publisher/platform pages plus **last-verified** dates for claim traceability

Researchers can reuse the material in charts, tooling, and comparative studies without scraping ad-hoc lists. Pair editorial ratings with [[research-rigor]]—they are not proof of current client behavior. (source: wiki/sources/descriptions/jakub-charkiewicz__anti-cheat-database.md)

## Audience and placement

Targets game security analysts, anti-cheat researchers, and developers who need **comparable, citable** deployment data across titles. Sibling dataset [[anti-cheat-ban-report-2026]] covers publisher-disclosed 2026 ban figures with source URLs. Complements dossier-style catalogs such as [[anti-cheat-observatory]] and structured research maps such as [[anti-cheat-research-index]]; overlaps host-requirement triage tools such as [[tuxgate]] and [[eac-compliance]] on Secure Boot/TPM dimensions.

Listed under **Anti Cheat** (Guide / dataset lane). (source: wiki/sources/README-categories.md)

## Links

- Repo: https://github.com/jakub-charkiewicz/anti-cheat-database

## Related

- [[overviews/anti-cheat]] — commercial AC product boundaries and platform trust
- [[concepts/research-rigor]] — provenance and editorial vs operational claims