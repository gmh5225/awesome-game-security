---
title: KernelBrowser
kind: entity
topics: [reverse-engineering, windows-kernel, linux-kernel]
sources:
  - wiki/sources/descriptions/zodiacon__KernelBrowser.md
updated: 2026-12-09
confidence: medium
---
KernelBrowser is a Linux kernel source browser for Windows, written in C++23/WTL. It provides Scintilla views with Lexilla's C lexer, offering features like Ctrl+Click/F12 for go-to-definition, backed by a SQLite index built with tree-sitter. It can read any kernel version directly from Git through libgit2, making it useful for reverse engineering and kernel development. The project focuses on efficient indexing, call hierarchy analysis, and detailed struct layout information.

(source: wiki/sources/descriptions/zodiacon__KernelBrowser.md)
