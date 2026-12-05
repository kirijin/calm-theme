# color-schemes/ — Calm Day & Calm Night

The origin of the family. Two KDE color schemes, created 2026-12-05 from
the walltz / kitty / zathura color research — everything else in this
repo derives its seed bytes from these files.

- CalmNight.colors — low-arousal dark scheme (polar-night grey-blues,
  every surface S <= 41 HSLuv)
- CalmDay.colors — low-arousal light scheme (desaturated grey-blue
  "paper", no pure white, no glare)

## Install

```
cp CalmNight.colors CalmDay.colors ~/.local/share/color-schemes/
```

then pick one in System Settings > Colors & Themes > Colors. The desktop
theme pairs with both; the panel stays dark by design (see
../docs/plasma.md).

## Pairing design

- Same hue family (H ~240-250 grey-blue) so the day/night flip keeps hue
  memory — the room "changes light", not identity
- Calm Day's complementary/sidebar group keeps the night tokens — dark
  sidebar in a light scheme, no extra palette invented
- Schemes are static files: no toggle machinery (the zathura lesson —
  automatic day/night switching was considered and rejected; switching
  is a system-level choice, the schemes just need to flip well)

## Verified floors

Both claim all-text contrast >= 4.3:1 (day) / 4.4:1 (night). Measured:

- night: 5/6 pairs >= 4.4; exception — ForegroundNegative #C87D85 is
  4.00:1 on background (the readability-first editor theme compensates
  by lifting rose to #D2949A, see docs/kate.md)
- day: 9/10 pairs >= 4.3; exception — ForegroundVisited #6A7C95 is
  3.70:1 (dim "already visited" pole, below the blanket claim)

Both exceptions are flagged, not hidden: full numbers in
../docs/palette.md.

## License

Original work, MIT (see ../LICENSE).