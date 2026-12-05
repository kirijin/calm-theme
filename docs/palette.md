# The calm palette — canonical spec

One family, two poles (Calm Night / Calm Day), four dark surfaces, one
rule: calm colors that respect readability floors. The color scheme
files in ../color-schemes/ are the origin — every seed byte here comes
from them; the surfaces (plasma, cursors, kitty, editor) consume the
night pole.

## Two poles

```
NIGHT (dark)                    DAY (light, "paper")
fg   #D8DEE9  (S33.3)           fg   #2E3440
bg   #2E3440  window/view       bg   #E2E7EF window / #ECEFF4 view,
                                      #F0F3F8 button — no pure white
accent #7DA2AD (+ dark text)    accent #526880 (+ light text #F4F6F9)
link #85A0BA / visited #7488A4  link #526880 (deep)
semantics (same hue family, H~240-250):
  rose  #C87D85  negative         #A04F58
  gold  #C78673  neutral          #866446
  sage  #8CA379  positive         #577049
inactive #929DAF                  #5E677A
alt bg  #292E39                   #D6DCE7
```

Design rule: same hue family so the day/night flip keeps hue memory —
the room changes light, not identity. Calm Day's complementary/sidebar
group deliberately keeps the night tokens (dark sidebar in a light
scheme; no second palette invented).

## Semantic role table (night pole = surface seeds)

```
family    hex       semantic role                        surfaces
bg        #2E3440   BackgroundNormal (46,52,64)          plasma window/panel,
                                                         kitty bg, editor bg
fg        #D8DEE9   ForegroundNormal (216,222,233)       body text everywhere
teal      #7DA2AD   DecorationFocus / selection          panel accent, cursor
                                                         help, selection bg
sage      #8CA379   ForegroundPositive                   strings, cursor copy,
                                                         saved-lines marker
rose      #C87D85   ForegroundNegative                   errors, no-drop
gold      #C78673   ForegroundNeutral                    numbers, warnings
link      #85A0BA   ForegroundLink                       variables, url
visited   #7488A4   ForegroundVisited                    types, preprocessor
inactive  #929DAF   ForegroundInactive                   secondary text
alt       #292E39   BackgroundAlternate (41,46,57)       icon border, subtle
```

## Research basis (why calm, why these numbers)

Full citations, verified abstracts and the finding->decision map:
`theory.md`. In brief:

- Wilms & Oberfeld 2018 (Psychological Research): low saturation ->
  low arousal; blue < green < red (hue order preserved in both poles)
- Zhang* -> Xu et al. 2026: low-saturation backgrounds improve working
  memory (blue-grey family; red/purple increase cognitive load)
- Song et al. 2025: saturation is the strongest lever for non-art users
- kitty analysis: Nord-family saturation ~34% beats 60-75% rivals
- All night surfaces S <= 41 (HSLuv); day paper sits at single-digit
  saturation; bg never pure black / pure white (halation)
- zathura lesson: no toggle machinery — schemes are static, switching
  is system-level; good day/night pairs flip well without automation

## Verified contrast (measured from the shipped scheme files)

NIGHT, claimed floor >= 4.4:1 — 5/6 pairs pass. Exception:
ForegroundNegative #C87D85 = 4.00:1 on background (flagged in
color-schemes/README.md). The editor surface compensates: rose lifted
to #D2949A for keyword/control tokens, see kate.md.

DAY, claimed floor >= 4.3:1 — 9/10 pairs pass. Exception:
ForegroundVisited #6A7C95 = 3.70:1 (deliberate dim visited pole, below
the blanket claim; also flagged).

Selection pairs: night #2E3440 on #7DA2AD = 4.55:1 (dark text on teal);
day #F4F6F9 on #526880 = 5.31:1.

## Floors (WCAG, applied per surface)

- body >= 7.0:1 vs bg; keywords/functions >= 5.0:1; other tokens
  >= 4.5:1 vs bg (editor — enforced by tools/wcag_contrast_solver.py)
- selected text >= 4.5:1 vs selection bg
- selection/search/replace/bracket pairs >= 4.5:1
- line numbers >= 3.5:1; current line visible, quiet (>= 1.3:1)
- scheme-level floors are softer (4.3/4.4) because desktop chrome is not
  text-dense; the editor is where the strict floors apply
- Never neon: raising a color to hit a floor raises lightness only,
  hue + saturation stay

## Consistency anchors (spot-check targets)

- seed bytes come from color-schemes/*.colors — if a scheme file
  changes, the surface tables must be re-checked against it
- bg/fg must equal kitty bg/fg and plasma [Colors:Window]
- accents must equal plasma semantic roles and cursor accent pairs
- dark surfaces (kitty, editor, cursors) consume the night pole; the
  day pole governs desktop chrome under Calm Day
- any new surface (zathura, gnome editor, ...) joins through this spec,
  not through a fresh palette

## Derived values

Applied values elsewhere are seeds run through the lift: editor rose
#C87D85 -> #D2949A, teal #7DA2AD -> #87AAB4, gold #C78673 -> #CA8D7B,
etc. Lifting preserves hue and saturation; only lightness moves. Full
per-role editor table: kate.md.