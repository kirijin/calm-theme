# CalmNight foot — research notes

Foot theme, 2026-12-06. Same mapping as konsole/ghostty; format from
foot.ini(5) (fetched from man.archlinux.org). Foot is not installed on
this machine — validation is conformance-only, live proof pending.

## Format (from foot.ini(5))

- `[colors]` section; all colors are RRGGBB **without** `#`
- `background`, `foreground`
- `regular0..7`, `bright0..7` (16 ANSI)
- `dim0..7` — foot's native dim handling (foot normally dims toward
  black; setting dimN disables the blend for matching palette colors)
- `selection-foreground`, `selection-background`
- `cursor = <text> <background>` (space-separated pair!)
- `alpha` (0.0-1.0 background transparency)
- foot 1.14+ also has [colors-dark] / [colors-light] with runtime
  switching; this theme uses the universal [colors] section

## Mapping

- regular = kitty 0..7, bright = kitty 8..15 (byte-identical;
  bright cyan #8FBCBB / white #ECEFF4 preserved)
- dim0..7 = konsole faint values (base 55% toward bg) — dimN is the
  exact foot-native equivalent of the konsole Faint variants, so the
  dim pole is byte-identical across emulators too
- selection #7DA2AD / #2E3440 (spec pair, 4.55:1)
- cursor = 2e3440 81a1c1 (dark text on the kitty cursor color)
- alpha = 1.0 (opaque; floors assume exact #2E3440 — lower it only
  with calmwall-grade under-saturated wallpapers)

## Accepted deviations

Ramp deviations as documented for konsole (ramp red 3.05:1 etc. —
terminal ramps exempt from editor token floors by family rule).

## Verification

- keys/format/spelling checked against foot.ini(5), fetched live
- values programmatically checked (hex validity, kitty byte-equality,
  dim = base 55% toward bg)
- no live render (foot not installed); update this doc after a real
  foot session