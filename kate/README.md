# kate/ — CalmNight editor theme

Kate/KWrite 26+ (KF6) color scheme for the calm family: readability-first
syntax highlighting on the calm palette. KSyntaxHighlighting JSON format
(not the legacy `.colorscheme` INI — the modern engine ignores those).

## Install

```
cp CalmNight.theme ~/.local/share/org.kde.syntax-highlighting/themes/
```

Restart Kate/KWrite if it was running, then
Settings > Fonts & Colors > Color Scheme > CalmNight.
KWrite and all katepart-based editors share the file.

## Verify

```
kate-syntax-highlighter --list-themes              # CalmNight listed?
kate-syntax-highlighter -t CalmNight -o out.html samples/sample.cpp
```

## Layout

```
CalmNight.theme      the theme (31 text styles, 28 editor colors)
samples/             C++, Python, HTML, Shell, Markdown, Rust sources
preview/             real highlights rendered by kate's own engine
```

## Notes

- Role mapping is per-language (syntax-XML side): C++ doxygen comments
  render as Comment, Rust doc comments as Documentation; a role absent
  from one language's render is not a theme bug.
- Fonts carry semantics: italic comments/annotations, bold
  keywords/control flow/constants, underlined errors — safe for
  color-vision deficiencies.
- WCAG floors and the solver are in `../docs/kate.md` and
  `../tools/wcag_contrast_solver.py`.