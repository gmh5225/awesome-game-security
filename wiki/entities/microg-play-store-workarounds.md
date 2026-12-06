---
title: microg-play-store-workarounds
kind: entity
topics: [mobile-security, anti-cheat]
sources:
  - wiki/sources/descriptions/D3SOX__microg-play-store-workarounds.md
updated: 2026-12-06
confidence: medium
---

# microg-play-store-workarounds

Documented **Android lab stack** (D3SOX) for running the **real Google Play Store** alongside **microG** on rooted, de-Googled ROMs (for example LineageOS or LineageOS for microG) while working toward **Play Integrity** on **Android 13+**, including strong integrity on reference configurations described in the guide. Ships **Magisk**, **KernelSU**, and **APatch**-style flashable modules: **playstore-base** installs Play Store and optional privileged microG GmsCore as system apps; optional add-ons cover **Xray**-based traffic filtering, repair of Play install provenance metadata, and **OhMyKeymint** keybox updates. Implementation is primarily shell and AWK with Python and JavaScript tests for releases and module behavior. Relevant to researchers studying **device attestation**, Play Integrity, and how mobile games and apps gate access on modified or microG hosts. (source: wiki/sources/descriptions/D3SOX__microg-play-store-workarounds.md)

Sits in the offensive integrity-lab lane beside Play Integrity Fix module catalogs ([[zamr]], [[tee-forge-cd]], [[lianxue-oneclick-hide-pro]]) but focuses explicitly on **microG + stock Play Store** coexistence rather than stock GMS ROMs.

## Links

- Repo: https://github.com/D3SOX/microg-play-store-workarounds

## Related

[[overviews/mobile-security]] · [[mobile-anti-cheat]] · [[magisk]] · [[kernelsu]] · [[apatch]] · [[awesome-android-root]] · [[keyattestation]]