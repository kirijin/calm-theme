# icons/ — Calm icon theme

Kora-based icon theme, every fill clamped to HSLuv saturation <= 44 with
hue and lightness preserved. Pairs with the Calm Night / Calm Day
schemes (`FollowsColorScheme=true` — the theme follows the active
scheme, which is what makes it calm under both poles).

## Install

```
cp -r Calm ~/.local/share/icons/
```

then select it in System Settings > Colors & Themes > Icons > Calm.
kora's original installs (`kora`, `kora-grey`, `kora-yellow`) can stay
installed — Calm inherits `breeze,hicolor` like its base.

## What calm changed over the base

- every fill's saturation clamped to HSLuv S <= 44 (hue + lightness
  preserved) — the same saturation discipline as `../docs/palette.md`
- index.theme: `Name=Calm`, updated Comment; structure, directory
  declarations and file layout otherwise follow kora exactly

## DO NOT normalize index.theme

The index.theme was deliberately kept in kora's original formatting:
icon-theme spec keys are case-sensitive in several readers (GTK
GKeyFile) and kora ships intentional duplicate `[panel/16]`-style
sections that KConfig tolerates. Anything that rewrites the file
(lowercasing keys, merging sections, dedup) breaks the theme. If you
reformat it, the theme breaks in ways that are hard to notice.

## Upstream & license

Base: kora icon theme by Bikash Das — https://github.com/bikass/kora
GPL-3.0-or-later. Calm is a derived work under the same license.