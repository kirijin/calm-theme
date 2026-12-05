# plasma/ — desktop theme "calm"

Plasma 6 desktop theme (API 5.0), rebuilt 2026-12-05 from the Future-dark
theme as base with subtle calibrations only: accent corrections and the
calm semantic palette. Version 1.1.0.

## What calm adds over the base

- `colors` pins only `[Colors:Window]` to Calm Night values
  (bg 46,52,64 / fg 216,222,233, accent #7DA2AD teal, semantic
  rose/sage/gold/link/visited), leaving the rest of the scheme free
- Panel surface + text are scheme-independent: they resolve to the
  Window color group (theme.textColor + the `.ColorScheme-Background`
  SVG class), so the panel stays 98% dark with calm-fg text even under
  a light global scheme (BreezeLight) — verified by screenshot metrics
- Widget corrections vs the base: glowbar, panel-background, tooltip
  (comparison renders in `docs/assets/plasma-compare/`)

## Install

```
cp -r plasma ~/.local/share/plasma/desktoptheme/calm
```

Requires a Calm Night / Calm Day color scheme for the full look (the
theme follows the active scheme via ColorScheme classes by design).

## Upstream

- Future-dark (widget geometry + icon set), kde-look, GPL-compatible
  artwork: https://store.kde.org/p/998928/ — LGPL-2.0-or-later
- Calm palette definition: `../docs/palette.md`