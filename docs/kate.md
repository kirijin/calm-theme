# CalmNight (Kate/KWrite) — research notes

Readability-first editor theme on the calm palette, 2026-12-06.
Kate 26.x / KF6 uses KSyntaxHighlighting JSON themes — the legacy
`.colorscheme` INI format is dead in modern Kate (verified: this user's
Fedora remix ships zero system themes; the official kf6-ktexteditor RPM
contains none either; canonical examples live in the KDE/syntax-
highlighting repo).

## Role -> color (vs bg #2E3440)

```
family    base     applied   roles                                    WCAG
body      #D8DEE9  #D8DEE9   Normal, CurrentLineNumber                   9.25
slate     #A9B4C4  #A9B4C4   Operator                                    5.95
comment   #6E7C90  #929CAC   Comment, CommentVar (italic)                4.50
doc       #7FA2AE  #7FA2AE   Documentation (italic)                      4.57
rose      #C87D85  #D2949A   Keyword, ControlFlow (bold)                 5.02
rose-lit  #E0707D  #E37E89   SpecialChar, Alert (bold), Error (underl)   4.53
sage      #8CA379  #8CA379   String, Char, VerbatimString                4.54
sage-lit  #A9C29A  #A9C29A   Import, SpecialString, Annotation (ital)    6.47
teal      #7DA2AD  #87AAB4   Function, RegionMarker; BuiltIn #90B7C2     5.02
blue      #85A0BA  #9DB3CC   Variable, Attribute, Extension              5.80
peri      #7488A4  #8C9DB4   DataType, Preprocessor                      4.52
gold      #C78673  #CA8D7B   DecVal, BaseN, Float, Constant (bold)       4.52
gold-lit  #C98F74  #C98F74   Information, Warning                        4.56
```

31 text styles + 28 editor colors are the canonical KSyntaxHighlighting
sets (union of the official breeze-dark / nord themes — never invent
keys).

## Editor chrome (#2E3440 bg)

- CurrentLine #3A4658 (1.31:1 — present, not loud)
- LineNumbers / CodeFolding #7A899C (3.50:1)
- TextSelection #3D5670 (Normal on it 5.63:1)
- SearchHighlight #6B4A52 (5.70:1), ReplaceHighlight #586546 (4.62:1)
- BracketMatching #46636F (4.75:1)
- IconBorder #292E39; IndentationLine/TabMarker/WordWrapMarker/Separator
  #3A4354
- marks: bookmark teal; breakpoints rose/gold; execution/saved sage;
  modified/warning gold; error/spellcheck rose-lit

## Solver floors

See `../tools/wcag_contrast_solver.py`. Design method: seeds from the
calm spec, hue-preserving lightness lift until the floor. A token that
fails is lifted, never re-hued, never dimmed below the floor.

## Per-language role mapping (syntax-side, verified live)

- C++: doxygen `/** */` maps to Comment, NOT Documentation
- Rust: `//!` and `///` map to Documentation
- Python: docstrings are String; `@decorator` is Annotation
- HTML: tags -> Keyword; `<!DOCTYPE>` -> Preprocessor; attribute names
  do not hit the Attribute role in kate's html rules

A role absent from one language's render is NOT a theme bug; prove a
role with a language whose syntax maps it.

## Verification workflow

```
kate-syntax-highlighter --list-themes                    # registered?
kate-syntax-highlighter -t CalmNight -o out.html f.ext   # real render
grep for expected hexes in the HTML                      # role applied?
```

Renders for 6 languages ship in `../kate/preview/`.

## Pitfalls recorded

- `-o out.html` appends nothing: `basename f .ext` clobbers outputs in
  loops — derive output from the full basename
- selection/search/replace/bracket bgs draw Normal text → check those
  FG-on-bg pairs, not only role-vs-background
- selected-text-color renders on TextSelection, verify against it
- Kate must restart to see a new theme