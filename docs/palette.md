# The calm palette — canonical spec

One palette, four surfaces (plasma, cursors, kitty, editor), one rule:
calm colors that respect readability floors. This doc is the reference
the component docs build on.

## Tokens

```
family    hex       semantic role (plasma)          surfaces
bg        #2E3440   BackgroundNormal (46,52,64)     plasma window/panel,
                                                    kitty bg, editor bg
fg        #D8DEE9   ForegroundNormal (216,222,233)  everywhere body text
teal      #7DA2AD   DecorationFocus / active        panel accent, function
                                                    color, cursor help
sage      #8CA379   ForegroundPositive              strings, cursor copy,
                                                    saved-lines marker
rose      #C87D85   ForegroundNegative              keywords/control flow,
                                                    no-drop cursor, errors
gold      #C78673   ForegroundNeutral               numbers, warnings,
                                                    modified lines
link      #85A0BA   ForegroundLink                  variables/attributes,
                                                    url accents
visited   #7488A4   ForegroundVisited               types, preprocessor
inactive  #929DAF   ForegroundInactive              secondary text,
                                                    comment vars
alt       #292E39   BackgroundAlternate (41,46,57)  icon border, subtle
                                                    surfaces
```

## Where the seeds come from

The plasma `calm` theme pins seeds ([Colors:Window], v1.1.0). kitty,
cursors, and the editor theme pick the same tokens for the same semantic
roles — the bytes agree across surfaces. Historical note: the earlier
kitty theme (and this family's base) is Nord; calm is Nord's structure
with a stricter desaturation discipline and accent alignment.

## Why calm (the research basis)

- walltz research: low-saturation palettes reduce visual noise; bg not
  pure black, fg not pure white (halation); ~34% average palette
  saturation is the comfort zone (kitty config comment, 2026-12-03)
- readability is non-negotiable: calm may quiet a hue, never the
  contrast. Hence floors below, enforced by tools/wcag_contrast_solver.py

## Floors (WCAG, applied on every dark surface)

- body >= 7.0:1 vs bg; keywords/functions >= 5.0:1; everything else
  >= 4.5:1 vs bg
- selected text >= 4.5:1 vs selection bg
- selection/search/replace/bracket-match pairs >= 4.5:1
- line numbers >= 3.5:1; current line visible, quiet (>= 1.3:1)
- Never neon: raising a color to hit a floor raises lightness only,
  hue + saturation stay (hue-preserving lift)

## Consistency anchors (spot-check targets)

- bg/fg must equal kitty bg/fg and plasma [Colors:Window]
- accents must equal plasma semantic roles and cursor accent pairs
- any new surface (zathura, gnome editor, ...) joins through this spec,
  not through a fresh palette

## Derived values

Applied values in the tables elsewhere are seeds run through the lift:
`rose #C87D85 -> #D2949A`, `teal #7DA2AD -> #87AAB4`, `gold #C78673 ->
#CA8D7B`, etc. Lifting preserves hue and saturation; only lightness
moves. Full per-role table: `kate.md`.