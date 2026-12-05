# Calm icon theme — research notes

Kora-based icon theme, built 2026-12-05. Vendored into the repo
2026-12-06 (it was missing from the initial consolidation).

## Provenance

Base: kora (github.com/bikass/kora, GPL-3.0-or-later). The calm pass is
a saturation clamp: every fill brought to HSLuv S <= 44, hue and
lightness preserved. 9,822 files / 94MB (panel 39M, apps 33M,
actions 12M, mimetypes 7M, rest small).

## The do-not-normalize rule (a hard lesson, recorded)

Early on, the index.theme was nearly "normalized" (canonicalized) —
resumed/pruned thinking it was corrupted. The actual spec truth:
icon-theme spec keys are case-sensitive in several readers (GTK
GKeyFile lowercases on read, but writers must not), and kora ships
intentional duplicate `[panel/16]`-style sections that KConfig
tolerates. Verified state: byte-equivalent to kora's index.theme
except Name=Calm + Comment; all 32 Directories exist on disk.
CONSEQUENCE: never rewrite/normalize this file. A configparser
round-trip alone would lowercase keys and break the theme.

## Behavior

- `FollowsColorScheme=true` — icons resolve against the active scheme,
  which is the mechanism that makes one theme work under Calm Day and
  Calm Night (same trick as the plasma theme's scheme-following)
- `Inherits=breeze,hicolor` — falls back to Breeze for anything kora
  doesn't draw (Breeze ships the base system icons on every Plasma
  install)
- Directory declarations: DesktopDefault 48 / ToolbarDefault 22 /
  MainToolbarDefault 22, DisplayDepth 32, overlays and sizes as in kora

## Verification

- structure = kora layout (actions, animations, apps, categories,
  devices, emblems, emotes, mimetypes, panel, places, status)
- index.theme byte-state verified at build time (only Name + Comment
  changed vs kora); the saturation clamp was applied to the SVG fills
  themselves, not to the theme metadata
- install: plain copy; selectable in System Settings > Icons

## Regression probes

- Any icon that looks neon (S > ~50 in UI chrome) means the clamp was
  reverted or the theme was rebuilt from upstream without it
- index.theme keys lowercased or sections merged => normalization
  happened => restore from git and do not "fix" again