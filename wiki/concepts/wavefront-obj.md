---
title: Wavefront Obj
kind: concept
topics: [game-development, graphics-api]
sources:
  - wiki/sources/README-categories.md
updated: 2026-12-09
confidence: medium
---

Wavefront OBJ is a widely adopted geometry definition file format for 3D graphics. It is a simple, human-readable format that represents 3D geometry—namely, the position of each vertex, the UV position of each texture coordinate vertex, vertex normals, and the faces that make each polygon. Understanding and parsing OBJ files is important for handling 3D game assets, especially for modding or reverse engineering.

## Key Aspects
*   **3D Model Representation:** How vertices, normals, texture coordinates, and faces are stored.
*   **Asset Import/Export:** Tools and libraries for reading and writing OBJ files within game engines or asset pipelines.

## Relevant Libraries
*   `tinyobjloader`: A tiny C++ OBJ loader.
*   `tobj`: A Rust OBJ loader.
