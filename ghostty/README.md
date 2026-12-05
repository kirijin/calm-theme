# ghostty/ — CalmNight theme

Ghostty theme for the calm family: the kitty ramp byte-for-byte, the
family background/foreground, and the spec selection (teal + dark text)
instead of kitty's documented stock-Nord holdover.

## Install

```
mkdir -p ~/.config/ghostty/themes
cp CalmNight.conf ~/.config/ghostty/themes/
```

then in ghostty config: `theme = CalmNight` (reload with `ctrl+shift+,`
or restart).

## Mapping rules

- background #2E3440, foreground #D8DEE9 (family anchors, 9.25:1)
- palette 0..15 = kitty.conf ramp, byte-identical (8 = #4C566A;
  bright cyan #8FBCBB and bright white #ECEFF4 preserved, not
  flattened — same rule as the konsole scheme)
- selection = the family spec pair: #7DA2AD background with
  #2E3440 text (4.55:1) — new surfaces join via the spec; kitty's
  #FFFACD selection is a documented upstream holdover, not a
  precedent to copy
- cursor = #81A1C1 with #2E3440 text (kitty's cursor color, dark
  text for contrast)
- colors only: background-opacity/blur are personal config (yours:
  0.90 + blur 90), the opaque floors argument lives in
  ../docs/ghostty.md

## Verify

Ghostty is not installed on this machine, so there is no
`ghostty +list-themes` proof (that CLI exists upstream). Validation:
every key in this file is from ghostty.org/docs/config/reference, and
the palette syntax (N=#hex) matches the reference's own examples.
Install-verification pending real ghostty.