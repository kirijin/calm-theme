# CalmNight Konsole scheme — research notes

Terminal scheme built 2026-12-06. This is the first surface that ports
the kitty ramp directly — the family rule: terminal 16-color ramps are
byte-identical across emulators (kitty == konsole), because scripts and
shell prompts render hue-coded output and the codes must mean the same
color everywhere.

## Format

Konsole `.colorscheme` INI: [Background][BackgroundFaint]
[BackgroundIntense], [Color0..15] with per-color [Faint] and [Intense]
variants, [Foreground][ForegroundFaint][ForegroundIntense], [General]
(Description, Opacity, Wallpaper). Grounded on the shipped system
schemes (e.g. /usr/share/konsole/Vapor.colorscheme).

## Mapping

```
color      base (kitty 0..7)  faint (55% -> bg)  intense (= kitty 8..15)
0  black   #3B4252            #343A48            #4C566A
1  red     #BF616A            #6F4853            #BF616A
2  green   #A3BE8C            #637262            #A3BE8C
3  yellow  #EBCB8B            #837862            #EBCB8B
4  blue    #81A1C1            #53657A            #81A1C1
5  magenta #B48EAD            #6A5C71            #B48EAD
6  cyan    #88C0D0            #567381            #8FBCBB <- kitty bright
7  white   #E5E9F0            #80858F            #ECEFF4 <- kitty bright
fg         #D8DEE9            #838994 (3.55:1)   #ECEFF4
bg         #2E3440            #262B35            #2E3440
```

Konsole encodes the 16 ANSI colors in 8 slots + Intense variants: the
bright half (kitty 8..15) lands in Color0..7 Intense. Official KDE
themes ship only 0..7 + variants (verified against Breeze.colorscheme in
the konsole repo) — Color8..15 sections are not part of the format.

Decisions:

- ramp bytes == kitty.conf, exact, by construction: base = kitty 0..7,
  intense = kitty 8..15 (verified by value-level diff)
- kitty's own brights differ from base in two slots (cyan #8FBCBB,
  white #ECEFF4) — preserved, not flattened
- faint = hue-preserving mix toward bg (same discipline as the
  editor's lightness lift, inverted for dimming)
- Opacity=1 — floors assume an opaque #2E3440; transparency is a
  profile-level choice, documented trade-off

## Accepted deviations (documented, not hidden)

- ramp red 3.05:1, ramp yellow/others vary below 4.5:1 — terminal
  ramps are exempt from the editor token floors by family rule
  (hue-coding beats per-color contrast in terminals); the editor and
  UI surfaces keep the strict floors

## Verification

- INI parse (configparser) + full key-set conformance vs shipped scheme
- byte-equality of ramp vs kitty.conf
- live install to ~/.local/share/konsole/, selectable in profile
  appearance (no headless renderer exists — naming that limitation
  here rather than pretending otherwise)