---
title: Tokitauhid Tailscale on Rooted Android
kind: entity
topics: [mobile-security]
sources:
  - wiki/sources/descriptions/tokitauhid__tailscale-on-rooted-android.md
updated: 2026-12-09
confidence: medium
---
# Tokitauhid Tailscale on Rooted Android

This project transforms a rooted Android device into a persistent, "always-on" home network gateway using Tailscale. It achieves this by running Tailscale as a system daemon via Magisk, bypassing Android's aggressive battery management for 24/7 operation. Key features include subnet routing, exit node functionality, secure SSH remote management, and automated battery charging control to prevent degradation. The project also incorporates a Go-based monitoring dashboard and a POSIX shell watchdog for robust LAN and tunnel stability. This solution targets users seeking reliable remote access to their home network and geo-blocked media through an Android-powered gateway.

## README entry

- https://github.com/tokitauhid/tailscale-on-rooted-android [Utilizes Magisk on rooted Android devices to create a persistent Tailscale gateway, relevant to mobile game security due to Magisk usage.]