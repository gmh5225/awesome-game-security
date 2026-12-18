---
title: ida-agent
kind: entity
topics: [reverse-engineering]
sources:
  - wiki/sources/descriptions/jamilahmed2__ida-agent.md
updated: 2026-12-18
confidence: medium
---

# ida-agent

`ida-agent` is a dockable chat window plugin for the IDA Pro disassembler that integrates an interactive AI agent powered by Pydantic AI directly into the disassembly interface to assist with reverse engineering workflows. (source: wiki/sources/descriptions/jamilahmed2__ida-agent.md)

Key features of the plugin include:
- **Direct IDA Database Control:** The AI agent can directly inspect and modify the active IDA database using thirty specialized tools for pseudocode, disassembly, cross-references, strings, renaming, structs, comments, and IDAPython script execution. (source: wiki/sources/descriptions/jamilahmed2__ida-agent.md)
- **Interactive UI:** Features a lightweight PyQt5-based dockable user interface that seamlessly embeds into IDA Pro.
- **LLM Provider Flexibility:** Supports various OpenAI-compatible LLM providers, with optimizations for reasoning models and custom gateway headers.

This tool is designed to assist security researchers, reverse engineers, and malware analysts in automated code analysis and binary inspection. (source: wiki/sources/descriptions/jamilahmed2__ida-agent.md)

Pair with [[overviews/reverse-engineering]] and AI-assisted reverse engineering tools like [[ai-reverse-engineering-toolkit]] and [[awesome-ai-reverse-engineering]].

## Links

- Repo: https://github.com/jamilahmed2/ida-agent

## Related

[[overviews/reverse-engineering]] · [[ai-reverse-engineering-toolkit]] · [[awesome-ai-reverse-engineering]] · [[ida-codedump]] · [[ida-leftovers]]
