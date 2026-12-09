---
title: Image Codec
kind: concept
topics: [graphics-api, game-development]
sources:
  - wiki/sources/README-categories.md
updated: 2026-12-09
confidence: medium
---

Image codecs (coder-decoders) are essential for compressing and decompressing image data in games, impacting asset size, loading times, and memory usage. Understanding how games handle image data is relevant for asset modification, custom texture injection, or analysis of visual data for cheating.

## Key Areas
*   **Image Compression:** Techniques to reduce the file size of images while maintaining visual quality.
*   **Image Decompression:** The process of restoring compressed image data to its original form for rendering.
*   **Image Manipulation:** Tools and libraries for processing, editing, and converting image formats.

## Relevant Libraries and Tools
*   `stb`: A collection of single-file public domain libraries for C/C++, including image loading and saving.
*   `libjpeg-turbo`: A JPEG image codec that uses SIMD instructions to accelerate baseline JPEG compression and decompression.
*   `tigr`: A tiny imaging library.
*   `olive.c`: A small 2D graphics library.
*   `PaintFE`: Rust raster image editor with GPU filters and scripting.
