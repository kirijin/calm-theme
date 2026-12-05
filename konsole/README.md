# konsole/ — CalmNight terminal scheme

Konsole color scheme for the calm family: the kitty ramp byte-for-byte,
on the calm background/foreground. The 16-color ramp is the family's
terminal anchor — konsole and kitty must agree exactly, and they do.

## Install

```
cp CalmNight.colorscheme ~/.local/share/konsole/
```

then pick it in Konsole: Settings > Edit Current Profile > Appearance >
Color scheme > CalmNight. (No profile file is shipped — the scheme is
selectable from any profile.)

## Mapping rules

- Background #2E3440, Foreground #D8DEE9 (family anchors, 9.25:1)
- Color0..Color7 = kitty.conf colors 0..7; Color0..7 Intense =
  kitty.conf colors 8..15 — the ramp is byte-identical to kitty by
  construction (this is how Konsole encodes the 16 ANSI colors: the
  bright half lives in the Intense slots; official KDE themes ship
  only 0..7 + variants, confirmed against Breeze.colorscheme)
- Bright cyan #8FBCBB and bright white #ECEFF4 deliberately differ
  from their base colors (8FBCBB vs 88C0D0, ECEFF4 vs E5E9F0) —
  that is kitty's own ramp, preserved
- Faint variants = base color mixed 55% toward the background (the
  \e[2m dim pole — keeps hue, quiets lightness)
- BackgroundFaint #262B35 (the scheme's own alternate), BackgroundIntense
  = background (no bright-background surprise)

## Rationale / honest numbers

- Opacity=1: the WCAG floors assume the background is exactly #2E3440;
  transparency breaks that guarantee. Set a per-profile opacity below 1
  if you run calmwall (which keeps the wallpaper under-saturated) —
  the floors argument is why opaque is the shipped default.
- Ramp red #BF616A is 3.05:1 on the background — this is the kitty ramp
  as-is (terminals need hue-coding; the palette's flagged 4.00 negative
  is the UI side). Faint text lands at 3.55:1, intentionally dim.
  Ramp colors are exempt from the editor's 4.5 floors by family rule.

## Verify

No headless renderer exists for Konsole (unlike kate-syntax-highlighter);
the scheme is validated by INI parse + key-set conformance against the
shipped system schemes (Vapor) and by the byte-level equality of the
ramp with kitty.conf. Full story: `../docs/konsole.md`.