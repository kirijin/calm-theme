# kitty — calm-night.conf

Eye-comfort terminal theme for kitty, applied 2026-12-03 and shipped as a
standalone include so the rest of kitty.conf stays personal.

## Install

```
include calm-night.conf
```

anywhere in `~/.config/kitty/kitty.conf` (relative to the config file
directory). Reload with `ctrl+shift+F5`.

## What it contains

- The calm core: bg `#2E3440`, fg `#D8DEE9`, cursor `#81A1C1`
- Full Nord-family 16-color ramp (matches walltz color research: low
  palette saturation ~34%, blue-grey background, fg not pure white to
  avoid halation)
- `text_fg_override_threshold 4.5 ratio` — HSLuv-based safety net that
  adjusts perceived lightness only (hue + saturation preserved), so the
  palette never defeats readability
- `url_color #0087BD`, selection `#FFFACD` (stock Nord selection — the
  one surface that kept its upstream color)
- `background_opacity 0.8` — makes kitty's `background_blur` engage

Research rationale is kept as comments in the conf itself.