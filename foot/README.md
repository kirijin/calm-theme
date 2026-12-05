# foot/ — CalmNight theme

Foot theme for the calm family: the kitty ramp byte-for-byte plus
foot-native dim colors, family anchors, and the spec selection.

## Install

```
mkdir -p ~/.config/foot
cp CalmNight.ini ~/.config/foot/CalmNight.ini
```

use it via an include, which keeps the theme separate from personal
keybindings:

```
[include]
path=/path/to/CalmNight.ini
```

Reload: hit `ctrl+shift+r` in the running terminal.

## Mapping rules

- background #2E3440, foreground #D8DEE9 (9.25:1)
- regular0..7 = kitty colors 0..7; bright0..7 = kitty colors 8..15
  (bright cyan #8FBCBB / bright white #ECEFF4 preserved — same rule
  as konsole; foot.ini(5) colors are RRGGBB without `#`)
- dim0..7 = the konsole faint variants (base mixed 55% toward the
  background): foot's dimN keys map 1:1 onto the calm dim pole
- selection = the family spec pair #7DA2AD / #2E3440 (4.55:1) —
  the spec, not kitty's documented #FFFACD holdover
- cursor = #81A1C1 with #2E3440 text (`cursor = 2e3440 81a1c1`)
- alpha = 1.0: opaque by default, floors assume #2E3440; lower it
  per-install if you run calmwall — the trade-off is documented in
  ../docs/foot.md

## Verify

Foot is not installed on this machine — validation is key/spelling
conformance against foot.ini(5) (man.archlinux.org) plus value checks;
live rendering is pending a real foot install.