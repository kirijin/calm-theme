# tools/ — wcag_contrast_solver.py

WCAG contrast verifier/designer for the calm family. Validates a
KSyntaxHighlighting theme (or any `{text-styles, editor-colors}` JSON)
against the calm readability floors, with a hue-preserving lightness
lift for designing colors that hit a floor.

## Use

```
python3 wcag_contrast_solver.py validate <theme.json>
```

Exits nonzero on any violation. Floors enforced (calm spec):

- Normal >= 7.0:1 vs BackgroundColor; Keyword/ControlFlow/Function
  >= 5.0:1; every other role >= 4.5:1 vs background
- selected-text-color >= 4.5:1 vs TextSelection (that is where
  selected text renders)
- Normal >= 4.5:1 over TextSelection, SearchHighlight,
  ReplaceHighlight, BracketMatching (those draw Normal text on a
  colored background)
- LineNumbers >= 3.5:1; CurrentLine >= 1.3:1 vs background (subtle,
  not flat)

Design mode (lift): given a seed color and a floor, raises HSL lightness
with hue + saturation untouched until the floor is met — the mechanism
that produced `kate/CalmNight.theme` from the calm seeds.

See `../docs/kate.md` for the design rationale.