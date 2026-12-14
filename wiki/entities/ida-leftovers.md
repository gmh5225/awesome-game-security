---
title: ida-leftovers
kind: entity
topics: [reverse-engineering, static-analysis]
sources:
  - wiki/sources/descriptions/lab313ru__ida_leftovers.md
updated: 2026-12-14
confidence: medium
---

# ida-leftovers

`ida_leftovers` (Leftovers) is an IDAPython plugin for IDA Pro 9.5+ designed to identify unreferenced functions, unreferenced data, loose instructions, and code with no execution path in binary databases. (source: wiki/sources/descriptions/lab313ru__ida_leftovers.md)

Written in Python and utilizing the PySide6 library, the plugin categorizes analysis findings into:
- **Loose Code**
- **Unreachable Code**
- **Embedded Data**
- **Undefined Bytes**
- **Suspicious Function Boundaries**

It also features interactive capabilities allowing users to record custom manual data links, such as sequential animation frames or script commands, without creating native IDA cross-references. This tool is primarily designed for reverse engineers, security researchers, and ROM hackers analyzing game binaries to uncover hidden or orphaned code and data. (source: wiki/sources/descriptions/lab313ru__ida_leftovers.md)

## Links

- Repo: https://github.com/lab313ru/ida_leftovers

## Related

[[overviews/reverse-engineering]] · [[concepts/static-analysis]] · [[ida-pro-autosave]] · [[ida-better-reverse]] · [[flirt-loader]]
