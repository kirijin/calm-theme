# Calm-Cursors — research notes

Cursor theme, Breeze geometry + calm palette. Journey in three versions.

## v1 — rejected

Soft re-render of Breeze artwork. Edge contrast ~50% of the original —
mushy. Rejected on sight.

## v2 — recolor of Breeze per-size art

Recolored Breeze's actual per-size frames (12..72px ladder) via a
per-name palette pair-map (`reference/breeze-dark-palette.txt`):

- outline #1e232c (soft dark), body slate-teal, accents from the scheme:
  no-drop rose #c87d85, copy sage #8ca379, help teal #7da2ad

Result: crispness identical to Breeze (geometry untouched), calm palette
preserved. This is the palette-pair-map approach — one map, applied to
per-size art, keeps anti-aliasing edge quality unlike any re-render.

## v2.1 — shadow strip (user caught a real bug)

Breeze's art carries a translucent drop-shadow (detached dark halo,
~16-29px per 48px frame); the recolor inherited it, and on the calm
bg it read as "ugly not transparent grey drop-shadow".

Fix: strip translucent pixels (32 < alpha <= 200) that are not
4-adjacent to the opaque core (alpha > 200). Shadow gone, outline AA
kept. Verified: detached pixels = 0 across all cursors, metadata parity,
alpha-only pixel diffs vs Breeze.

Rollback note: the user deleted the pre-fix backup themselves — one
set, forward only. The fix is reproducible from Breeze upstream.

## v3 — SVG sources

`cursors_scalable/` ships per-cursor SVG + metadata.json, matching
Breeze's own packaging (Breeze ships both compiled cursors and
cursors_scalable SVGs).

## State

- 118 compiled cursor names, 115 SVG sources
- active system cursor: CursorTheme Calm-Cursors, CursorSize 24
  (kcminputrc)
- evidence renders: `assets/cursor-compare/`
  (cursor-compare-* = v2 vs Breeze; shadow-fix-* = pre/post strip)

## Regression probes

- Any cursor visibly softer than Breeze at the same size → the recolor
  touched geometry, revert
- Any detached translucent pixel → shadow came back
- Meta parity vs Breeze (same names, same hotspots) is a hard
  requirement for drop-in behavior