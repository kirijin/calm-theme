# Calm — calm, readability-first theme family

A coherent dark theme family for the KDE Plasma desktop: window/widgets,
cursors, terminal, and editor surfaces built on one palette and one rule —
calm colors that meet readability floors (WCAG) instead of fighting them.
Desaturation is a design value, not an accident: no neon, no high-chroma
accents, differentiation never color-only (bold, italic, underline carry
semantic weight too).

## Satellite projects

Keep their own repos — this repo links them, it does not vendor them:

- [calmwall](https://github.com/kirijin/calmwall) — palette-coupled calm
  wallpaper plugin for Plasma 6 (private). Grades any image to sit in
  harmony with the active Calm Night / Calm Day scheme.
- [walltz](https://github.com/kirijin/walltz) / walltz-kde — the
  wallpaper-generation research (blur, color extraction, mood grading)
  the palette theory builds on (public).

## Core palette

Calm Night (dark) family. Seeds come from the Plasma scheme's semantic
color roles and agree across kitty, plasma, cursors, and the editor theme.
Derived values are hue-preserving lightness lifts that hit the WCAG floors.

```
family    base     applied   semantic role                       WCAG
bg        #2E3440  #2E3440   window / editor / terminal bg
fg        #D8DEE9  #D8DEE9   foreground text                       9.25
slate     #A9B4C4  #A9B4C4   operators                              5.95
comment   #6E7C90  #929CAC   comments (italic)                      4.50
doc       #7FA2AE  #7FA2AE   documentation (italic)                 4.57
rose      #C87D85  #D2949A   negative / keywords / control flow     5.02
rose-lit  #E0707D  #E37E89   special chars, alert, error            4.53
sage      #8CA379  #8CA379   positive / strings / chars             4.54
sage-lit  #A9C29A  #A9C29A   imports, annotations, special strings  6.47
teal      #7DA2AD  #87AAB4   focus / functions / accents            5.02
blue      #85A0BA  #9DB3CC   links / variables / attributes         5.80
visited   #7488A4  #8C9DB4   types / preprocessor                   4.52
gold      #C78673  #CA8D7B   neutral / numbers / constants          4.52
gold-lit  #C98F74  #C98F74   information / warning                  4.56
inactive  #929DAF  #929DAF   secondary text, comment vars           4.56
```

Readability floors (enforced by `tools/wcag_contrast_solver.py`, not by
taste):

- body text >= 7.0:1, keywords / functions >= 5.0:1,
  all other tokens >= 4.5:1 vs background
- selected text >= 4.5:1 on the selection background
- selection / search / replace / bracket backgrounds >= 4.5:1 with Normal
- line numbers >= 3.5:1; current line visible but quiet (>= 1.3:1)

## Components

```
plasma/   Desktop theme "calm" — Future-dark geometry + Calm Night
          accent corrections; panel surface and text scheme-independent.
cursors/  Calm-Cursors — Breeze geometry recolored to the calm palette;
          SVG sources + compiled set, Breeze drop-shadow stripped.
kitty/    calm-night.conf — eye-comfort terminal theme (Nord family,
          WCAG safety net).
kate/     CalmNight — Kate/KWrite 26 (KSyntaxHighlighting) theme +
          multi-language samples + rendered previews.
tools/    wcag_contrast_solver.py — palette/theme WCAG verifier.
docs/     Research notes per surface: decisions, verification, metrics.
```

## Install

```
plasma/  -> ~/.local/share/plasma/desktoptheme/calm
            (System Settings > Colors & Themes > Global Theme)
cursors/ -> ~/.icons/Calm-Cursors
            (System Settings > Cursors; kcminputrc cursor theme)
kitty/   -> add:  include calm-night.conf   (kitty.conf)
kate/    -> ~/.local/share/org.kde.syntax-highlighting/themes/CalmNight.theme
            (Kate/KWrite Settings > Fonts & Colors > Color Scheme)
```

Component READMEs carry the per-surface details and upstream
attribution.

## Research

`docs/` records decisions and the verification each surface shipped
with — contrast ratios, pixel-diff counts, screenshot metrics. Every
claim in the docs is traceable to a probe that would catch a
regression. Start at `docs/palette.md`, then per-surface.

## License

Derived from upstream artwork, so licensing is per-component:

- `plasma/` + `cursors/` — LGPL-2.0-or-later (Future-dark widget geometry
  and Breeze cursor geometry, recolored; upstream links in the component
  READMEs)
- `kate/`, `tools/`, `docs/`, `kitty/` — MIT (SPDX headers kept where
  applicable, e.g. the theme metadata)