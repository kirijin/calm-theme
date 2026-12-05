# cursors/ — Calm-Cursors

Cursor theme with Breeze geometry and the calm palette: soft light body,
soft dark outline `#1e232c`, slate-teal fill, and calm semantic accents
(no-drop rose `#c87d85`, copy sage `#8ca379`, help teal `#7da2ad`).
Visible on both Calm Day and Calm Night.

## Structure

```
cursors/             compiled XCursor set (118 names, 12..72px ladder)
cursors_scalable/    SVG sources + per-cursor metadata.json (115 names)
index.theme          theme metadata
reference/           breeze-dark-palette.txt — the per-name palette
                     pair-map used to recolor Breeze art
```

## Install

```
cp -r cursors ~/.icons/Calm-Cursors
```

then select it in System Settings > Cursors, or:

```
kwriteconfig6 --file kcminputrc --group Mouse --key CursorTheme Calm-Cursors
kwriteconfig6 --file kcminputrc --group Mouse --key CursorSize 24
```

## History (why it looks the way it does)

1. v1 was a soft re-render of Breeze — edge contrast ~50% of the
   original, rejected.
2. v2 recolored Breeze's per-size art (12..72) via the per-name palette
   pair-map: crispness identical to Breeze, calm palette preserved.
3. v2.1 stripped Breeze's translucent drop shadow (pixels with
   32 < alpha <= 200 not 4-adjacent to the opaque core alpha > 200):
   detached pixels = 0, metadata parity, alpha-only pixel diffs.
4. v3 shipped SVG sources (`cursors_scalable/`) matching Breeze's own
   packaging.

The rendered comparisons and shadow-fix evidence are in
`../docs/assets/cursor-compare/`; the full story in `../docs/cursors.md`.

## Upstream

Breeze cursor artwork (LGPL-2.0-or-later): https://github.com/KDE/breeze