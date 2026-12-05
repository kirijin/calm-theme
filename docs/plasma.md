# Plasma desktop theme — research notes

Rebuilt 2026-12-05 from the Future-dark base with subtle corrections
only. Version 1.1.0.

## Design

- Base: Future-dark (kde-look) widget geometry + icon set, LGPL.
  The calm contribution: the `colors` file and accent corrections —
  deliberately small, per the directive "only make subtle corrections
  to accent color and other slight traits".
- `colors` pins ONLY `[Colors:Window]` to Calm Night values
  (bg 46,52,64 / fg 216,222,233; DecorationFocus #7DA2AD; semantic
  rose/sage/gold/link/visited). Everything else in the color scheme
  stays free — the theme follows the active scheme by design.

## Panel scheme-independence (the key finding)

Panel surface + text previously followed the active color scheme, so a
light global scheme broke the calm panel. Resolution: panel text and
surface in Plasma resolve to the Window color group — `theme.textColor`
and the `.ColorScheme-Background` SVG class — so pinning only
[Colors:Window] makes panel chrome scheme-independent.

Verification: screenshot metrics under BreezeLight — panel stayed ~98%
dark with calm-fg text. That metric is the regression probe: switch to a
light global scheme, the panel must not go light.

## Widgets

Corrections applied vs the base: glowbar, panel-background, tooltip.
Before/after renders vs Breeze in `assets/plasma-compare/`
(breeze-* vs calm-*).

## Metadata

plasma/plasma/metadata.json: LGPL-2.0-or-later, "Calm", 1.1.0,
description documents the Future-dark base + Calm Night accent
corrections.

## Install / pairing

`~/.local/share/plasma/desktoptheme/calm` + a Calm Night / Calm Day
color scheme (or any scheme — panel stays calm regardless).