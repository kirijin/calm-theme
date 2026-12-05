# CalmNight ghostty — research notes

Ghostty theme, 2026-12-06. Same mapping discipline as the konsole
scheme; format from ghostty.org/docs/config/reference (the app itself
is not installed here, so no `+list-themes` proof yet).

## Format

ghostty themes are config files (`.conf`) in `~/.config/ghostty/themes/`,
selected by `theme = <name>` in the main config. Theme files use the
normal config keys; colors are `#RRGGBB` or named. Keys this theme uses:

```
background / foreground
selection-background / selection-foreground
cursor-color / cursor-text
palette = 0=#...,1=#...,... (indices 0-15 ANSI; ghostty also supports
                            16/17 = selection, 18/19 = cursor slots)
```

## Mapping

- palette 0..15 = kitty ramp byte-identical (8 = #4C566A,
  bright cyan/white = #8FBCBB / #ECEFF4)
- selection #7DA2AD + #2E3440 text (4.55:1) — the family spec pair
- cursor #81A1C1 + #2E3440 text
- background-opacity deliberately NOT in the theme: it is personal
  config (this user runs 0.90 + blur 90); themes own colors, config
  owns opacity. The opaque-floors argument:
  WCAG floors assume exact #2E3440; any opacity < 1 over a bright
  wallpaper shifts it. calmwall keeps wallpapers under-saturated, which
  is what makes the user's translucent setup safe.

## Verification

- every key present in the ghostty config reference (fetched live)
- palette syntax N=#hex matches the reference examples
- no rendered proof possible: ghostty not installed; update this doc
  the day it is (`ghostty +list-themes` should list CalmNight)