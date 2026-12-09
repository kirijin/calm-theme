# Calm — calm, readability-first theme family

A coherent theme family for the KDE Plasma desktop, born from two color
schemes — **Calm Night** and **Calm Day** — and grown into window/widgets,
cursors, terminal, and editor surfaces on one rule: calm colors that meet
readability floors (WCAG) instead of fighting them. Desaturation is a
design value, not an accident: no neon, no high-chroma accents,
differentiation never color-only (bold, italic, underline carry semantic
weight too).

## Satellite projects

Keep their own repos — this repo links them, it does not vendor them:

- [calmwall](https://github.com/kirijin/calmwall) — palette-coupled calm
  wallpaper plugin for Plasma 6. Grades any image to sit in harmony with
  the active Calm Night / Calm Day scheme.
- [walltz](https://github.com/kirijin/walltz) / walltz-kde — the
  wallpaper-generation research (blur, color extraction, mood grading)
  the palette theory builds on (public).

## Core palette

Two poles, one hue family (H ~240-250 grey-blue) so the day/night flip
keeps hue memory. Seeds come from the color scheme files
(`color-schemes/CalmNight.colors`, `color-schemes/CalmDay.colors`);
derived editor values are hue-preserving lightness lifts that hit the
WCAG floors. The boards below are rendered by
`tools/render_palette_cards.py`, which re-parses the scheme files and
fails if any swatch drifts from them.

![Calm Night core palette](docs/assets/palettes/calm-night.png)

Ratio tags vs bg #2E3440 (WCAG). A dagger marks an editor-lift ratio:
the kate theme raises that token (hue + saturation kept, lightness
only); the raw seed ratios are listed under the board.

![Calm Day core palette](docs/assets/palettes/calm-day.png)

No pure white; the sidebar keeps the night tokens (Complementary group).

Readability floors (enforced by `tools/wcag_contrast_solver.py`, not by
taste):

- body text >= 7.0:1, keywords / functions >= 5.0:1,
  all other tokens >= 4.5:1 vs background (editor)
- selected text >= 4.5:1 on the selection background
- selection / search / replace / bracket backgrounds >= 4.5:1 with Normal
- line numbers >= 3.5:1; current line visible but quiet (>= 1.3:1)
- scheme-level chrome floors are softer (4.3 day / 4.4 night); the two
  known exceptions are measured and flagged, not hidden — see
  `color-schemes/README.md`

## Components

```
color-schemes/  Calm Day & Calm Night — the origin of the family
plasma/   Desktop theme "calm" — Future-dark geometry + Calm Night
          accent corrections; panel surface and text scheme-independent.
cursors/  Calm-Cursors — Breeze geometry recolored to the calm palette;
          SVG sources + compiled set, Breeze drop-shadow stripped.
icons/    Calm — kora-based icon theme, every fill clamped to HSLuv
          S <= 44 (hue + lightness preserved); follows the active scheme.
kitty/    calm-night.conf — eye-comfort terminal theme (Nord family,
          WCAG safety net).
konsole/  CalmNight.colorscheme — terminal scheme, kitty ramp
          byte-identical, opaque for floor guarantees.
ghostty/  CalmNight.conf — ghostty theme, kitty ramp byte-identical,
          spec selection pair; opacity stays personal config.
foot/     CalmNight.ini — foot theme incl. native dim0..7 mapped to
          the calm faint variants.
kate/     CalmNight — Kate/KWrite 26 (KSyntaxHighlighting) theme +
          multi-language samples + rendered previews.
hermes/   calm-night.yaml — Hermes Agent skin (CLI/TUI/desktop in one
          YAML), all text pairs >= 4.5:1 WCAG.
tools/    wcag_contrast_solver.py — palette/theme WCAG verifier.
          render_palette_cards.py — the palette boards in this README
          (self-verifying: re-parses the scheme files, fails on drift).
docs/     Research notes per surface: decisions, verification, metrics.
```

## Install

```
color-schemes/ -> ~/.local/share/color-schemes/
            (System Settings > Colors & Themes > Colors)
plasma/  -> ~/.local/share/plasma/desktoptheme/calm
            (System Settings > Colors & Themes > Global Theme)
cursors/ -> ~/.icons/Calm-Cursors
            (System Settings > Cursors; kcminputrc cursor theme)
icons/   -> ~/.local/share/icons/Calm
            (System Settings > Colors & Themes > Icons)
kitty/   -> add:  include calm-night.conf   (kitty.conf)
konsole/ -> ~/.local/share/konsole/CalmNight.colorscheme
            (Profile > Appearance > Color scheme)
ghostty/ -> ~/.config/ghostty/themes/CalmNight.conf, then
            theme = CalmNight   (ghostty config)
foot/    -> ~/.config/foot/CalmNight.ini, then [include] it in foot.ini
kate/    -> ~/.local/share/org.kde.syntax-highlighting/themes/CalmNight.theme
            (Kate/KWrite Settings > Fonts & Colors > Color Scheme)
hermes/  -> ~/.hermes/skins/calm-night.yaml, then
            hermes config set display.skin calm-night
```

Component READMEs carry the per-surface details and upstream
attribution.

## Research

`docs/` records decisions and the verification each surface shipped
with — contrast ratios, pixel-diff counts, screenshot metrics. Every
claim in the docs is traceable to a probe that would catch a
regression. Start at `color-schemes/` (the origin), then
`docs/theory.md` (the psychology the palette is grounded on) and
`docs/palette.md`.

## Research credits

The palette is grounded in published colour psychology (verified
against the published abstracts; full citations in `docs/theory.md`):

- Wilms & Oberfeld (2018), *Psychological Research* — saturated and
  bright colors raise arousal; blue-green hues sit at the calm end
- Song et al. (2025), *BMC Psychology* — saturation is the strongest
  emotional lever, especially for non-expert viewers
- Xu et al. (2026), *Color Research & Application* — low-saturation
  blue-grey backgrounds improve working-memory performance

Readability floors come from the WCAG 2.x contrast standard (AA/AAA).
Palette saturation analysis builds on the Nord kitty theme's 34%
saturation research. Related work: the walltz wallpaper pipeline, which
applies the same theory to images.

## License

Derived from upstream artwork, so licensing is per-component:

- `plasma/` + `cursors/` — LGPL-2.0-or-later (Future-dark widget geometry
  and Breeze cursor geometry, recolored; upstream links in the component
  READMEs)
- `icons/` — GPL-3.0-or-later (kora base by Bikash Das, saturation-
  clamped; upstream: https://github.com/bikass/kora)
- `color-schemes/`, `kate/`, `tools/`, `docs/`, `kitty/`, `konsole/`,
  `ghostty/`, `foot/`, `hermes/` — MIT (SPDX headers kept where applicable,
  e.g. the theme metadata)