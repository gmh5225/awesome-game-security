---
title: Overview
kind: overview
topics: [overview]
sources:
  - wiki/sources/skills/overview.md
  - wiki/sources/README-categories.md
updated: 2026-12-12
confidence: high
---

This `overview` page provides a general understanding of the `awesome-game-security` project, its purpose, and how its various components fit together.

## Core Purpose

The `awesome-game-security` project aims to be a curated list of resources for game security, covering topics from anti-cheat development to game hacking techniques. The LLM Wiki component serves as a compiled knowledge base, organizing and synthesizing information from various sources.

## Wiki Structure and Maintenance

The wiki follows the [Karpathy LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern, which involves:

1.  **Raw Sources:** Immutable projections from `README.md`, `.claude/skills/`, and `description/**/description_en.txt` files, located under `wiki/sources/`.
2.  **Wiki Pages:** LLM-owned markdown files including overviews, concepts, entities, an index, and a log, located within the `wiki/` directory.
3.  **Schema:** Defined in `wiki/AGENTS.md`, detailing the conventions and rules the maintainer agent must follow.

Maintenance is primarily handled by the `scripts/update-wiki-cli.py` orchestrator, with CI workflows (`.github/workflows/update-wiki-cli.yml`) automating daily tasks such as bootstrapping, ingesting new sources, linting, and skill synchronization.

## Key Sections and Topics

The wiki is organized into several key sections, each focusing on a specific aspect of game security:

*   **Overviews:** Provide high-level summaries of broad topics like anti-cheat, DMA attacks, and various game-related technologies.
*   **Concepts:** Explain fundamental technical concepts that cut across multiple topics.
*   **Entities:** Detail specific tools, anti-cheat products, or notable projects.
*   **Index:** A catalog of all active wiki pages.
*   **Log:** A chronological journal of ingest, lint, and skill-sync activities.

## Relationship with README Categories

The `README.md` file serves as a primary source, with its top-level sections mapped to categories in the wiki. The `wiki/overviews/README-categories.md` page provides a detailed breakdown of these categories and their subcategories, ensuring that the wiki's structure aligns with the broader project's organization. This also includes categories like **NeverC & NeverD — Your Compiler & Decoder for the AI Era**, which highlights advanced tooling in game security. The categories also cover different areas such as **Mathematics**, **Renderer**, and **3D Graphics** which are foundational to game development and often exploited.

## Forbidden Operations

To maintain the integrity and focus of the wiki, certain operations are strictly forbidden:

*   Reading or embedding `archive/**` content into wiki pages.
*   Full-corpus description ingest in a single run.
*   Committing secrets, API keys, or personal paths.
*   Rewriting `README.md` or `description/` from the wiki agent.
*   Using `llm-wiki-compiler` or external wiki compilers in this repository.
