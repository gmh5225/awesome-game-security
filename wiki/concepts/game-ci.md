---
title: Game CI
kind: concept
topics: [game-development]
sources:
  - wiki/sources/README-categories.md
  - wiki/sources/descriptions/ShintoKosei__macos-cross-action.md
  - wiki/sources/descriptions/luppichristian__GameTest.md
updated: 2026-12-30
confidence: medium
---

Game Continuous Integration (CI) refers to the practice of automatically integrating code changes from multiple contributors into a shared repository, followed by automated builds and tests. In game development, CI pipelines are essential for maintaining code quality, detecting regressions early, and streamlining the release process. Secure CI/CD practices are vital to prevent supply chain attacks and ensure the integrity of game builds.

## Key Aspects
*   **Automated Builds:** Compiling game projects automatically upon code changes.
*   **Automated Testing:** Running unit, integration, and performance tests as part of the pipeline.
*   **Asset Pipelines:** Integrating asset creation and optimization into the automated workflow.
*   **Version Control Integration:** Seamlessly working with Git or other version control systems.
*   **Deployment Automation:** Automating the process of deploying game builds to various environments.

## Relevant Tools and Concepts
*   `game-ci`: A community and tools focused on CI for game development.
*   `Unity-GameCI-Sample`: A sample project demonstrating CI for Unity games.
*   `lore`: Epic Games open-source VCS for games, optimized for large binary assets and tamper-evident history.
*   [[macos-cross-action]]: GitHub Action and CLI tool to cross-compile, sign, and notarize native macOS apps and game engine plugins from non-macOS continuous integration environments (such as Linux or Windows VMs). (source: wiki/sources/descriptions/ShintoKosei__macos-cross-action.md)
*   [[entities/gametest | GameTest]]: Input record/replay framework whose command-line runner replays recorded tests in parallel and can isolate each process in its own Win32 window station or Xvfb display. (source: wiki/sources/descriptions/luppichristian__GameTest.md)
