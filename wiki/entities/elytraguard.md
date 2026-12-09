---
title: ElytraGuard
kind: entity
topics: [anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/superhelten__elytraguard.md
updated: 2026-12-09
confidence: medium
---
ElytraGuard is an open-source Windows tool designed to stop the Elytra anti-cheat service for the game WARDOGS when the game is not actively running. It uses PowerShell scripts and Windows scheduled tasks to monitor WARDOGS's running status and automatically halts the highly-privileged Elytra service, ensuring the anti-cheat only operates during gameplay. The tool tracks changes to Elytra's installation for security and logs its actions, providing transparency for users concerned about background processes. Developed for Windows 10 and 11, ElytraGuard aims to enhance game security and user privacy by preventing unnecessary anti-cheat activity.
