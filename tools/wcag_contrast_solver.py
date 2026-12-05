#!/usr/bin/env python3
"""WCAG contrast validation/solver for KSyntaxHighlighting Kate themes.

usage:
  python3 wcag_contrast_solver.py validate theme.json
      validate every role and editor-color pair against the floors below;
      exit 1 with the FAIL lines if any check misses.

  python3 wcag_contrast_solver.py solve
      solve the calm seeds against the floors (hue-preserving lightness
      lift) and print the resulting role table + editor-colors.

Floors (readability-first): body >= 7.0 on BackgroundColor, keywords
>= 5.0, everything else >= 4.5, line numbers >= 3.5, current line >= 1.3
vs background, and every role's selected-text-color >= 4.5 on
TextSelection. Backgrounds that draw Normal text (SearchHighlight,
ReplaceHighlight, BracketMatching, TextSelection) are checked with Normal
fg on them.
"""

import colorsys
import json
import sys


def lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = f(r), f(g), f(b)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def lift(hexcol, bg, target):
    """Raise HSL lightness until contrast vs bg >= target; hue/sat preserved."""
    if ratio(hexcol, bg) >= target:
        return hexcol
    h, l, s = colorsys.rgb_to_hls(*(int(hexcol[i : i + 2], 16) / 255 for i in (1, 3, 5)))
    lo_l, hi_l = l, 1.0
    for _ in range(28):
        mid = (lo_l + hi_l) / 2
        r, g, b = colorsys.hls_to_rgb(h, mid, s)
        cand = "#%02X%02X%02X" % (round(r * 255), round(g * 255), round(b * 255))
        if ratio(cand, bg) >= target:
            hi_l = mid
        else:
            lo_l = mid
    r, g, b = colorsys.hls_to_rgb(h, hi_l, s)
    return "#%02X%02X%02X" % (round(r * 255), round(g * 255), round(b * 255))


def darken(fg, hexcol, target):
    """Lower HSL lightness of a background until contrast(fg, bg) >= target."""
    if ratio(fg, hexcol) >= target:
        return hexcol
    h, l, s = colorsys.rgb_to_hls(*(int(hexcol[i : i + 2], 16) / 255 for i in (1, 3, 5)))
    lo_l, hi_l = 0.0, l
    for _ in range(28):
        mid = (lo_l + hi_l) / 2
        r, g, b = colorsys.hls_to_rgb(h, mid, s)
        cand = "#%02X%02X%02X" % (round(r * 255), round(g * 255), round(b * 255))
        if ratio(fg, cand) >= target:
            lo_l = mid
        else:
            hi_l = mid
    r, g, b = colorsys.hls_to_rgb(h, lo_l, s)
    return "#%02X%02X%02X" % (round(r * 255), round(g * 255), round(b * 255))


def validate(theme):
    ed = theme["editor-colors"]
    bg = ed["BackgroundColor"]
    sel = ed["TextSelection"]
    normal = theme["text-styles"]["Normal"]["text-color"]
    checks = []

    def check(label, fg, b, target):
        r = ratio(fg, b)
        checks.append((label, fg, b, r, target, r >= target))

    # chrome pairs: Normal drawn over these backgrounds
    for key, tgt in (("TextSelection", 4.5), ("SearchHighlight", 4.5),
                     ("ReplaceHighlight", 4.5), ("BracketMatching", 4.5)):
        check("Normal on " + key, normal, ed[key], tgt)
    check("Normal on Background", normal, bg, 7.0)
    check("LineNumbers", ed["LineNumbers"], bg, 3.5)
    check("CurrentLineNumber", ed["CurrentLineNumber"], bg, 7.0)
    check("CurrentLine distinct", ed["CurrentLine"], bg, 1.3)

    for role, st in theme["text-styles"].items():
        tgt = 7.0 if role == "Normal" else (5.0 if role in ("Keyword", "ControlFlow", "Function") else 4.5)
        check(role, st["text-color"], bg, tgt)
        check(role + " selected", st.get("selected-text-color", st["text-color"]), sel, 4.5)

    fails = [c for c in checks if not c[5]]
    for label, fg, b, r, tgt, ok in checks:
        print("%s %-30s %s on %s ratio %5.2f need>=%.2f"
              % ("OK " if ok else "FAIL", label, fg, b, r, tgt))
    print("\n%d checks, %d FAIL" % (len(checks), len(fails)))
    return not fails


CALM_SEEDS = {
    "bg": "#2E3440", "fg": "#D8DEE9", "sel": "#3D5670",
    "teal": "#7DA2AD", "sage": "#8CA379", "rose": "#C87D85",
    "gold": "#C78673", "link": "#85A0BA", "visited": "#7488A4",
    "inactive": "#929DAF", "op": "#A9B4C4", "cmt": "#6E7C90",
    "doc": "#7FA2AE", "sage2": "#A9C29A", "rose2": "#E0707D",
    "gold2": "#C98F74", "link2": "#9DB3CC", "teal2": "#90B7C2",
}


def solve():
    s = CALM_SEEDS
    bg, sel = s["bg"], s["sel"]

    def rol(seed, tgt, bold=False, ital=False):
        c = lift(seed, bg, tgt)
        st = {"text-color": c, "selected-text-color": lift(c, sel, 4.5)}
        if bold:
            st["bold"] = True
        if ital:
            st["italic"] = True
        return st

    styles = {
        "Normal": rol(s["fg"], 7.0),
        "Comment": rol(s["cmt"], 4.5, ital=True),
        "CommentVar": rol(s["inactive"], 4.5, ital=True),
        "Documentation": rol(s["doc"], 4.5, ital=True),
        "Keyword": rol(s["rose"], 5.0, bold=True),
        "ControlFlow": rol(s["rose"], 5.0, bold=True),
        "Preprocessor": rol(s["visited"], 4.5),
        "String": rol(s["sage"], 4.5),
        "VerbatimString": rol(s["sage"], 4.5),
        "Char": rol(s["sage"], 4.5),
        "SpecialString": rol(s["sage2"], 4.5),
        "SpecialChar": rol(s["rose2"], 4.5),
        "Import": rol(s["sage2"], 4.5),
        "Others": rol(s["sage2"], 4.5),
        "Annotation": rol(s["sage2"], 4.5, ital=True),
        "Function": rol(s["teal"], 5.0),
        "BuiltIn": rol(s["teal2"], 4.5),
        "Extension": rol(s["link"], 4.5),
        "Variable": rol(s["link2"], 4.5),
        "Attribute": rol(s["link2"], 4.5),
        "DataType": rol(s["visited"], 4.5),
        "DecVal": rol(s["gold"], 4.5),
        "BaseN": rol(s["gold"], 4.5),
        "Float": rol(s["gold"], 4.5),
        "Constant": rol(s["gold"], 4.5, bold=True),
        "RegionMarker": rol(s["teal"], 4.5, bold=True),
        "Information": rol(s["gold2"], 4.5),
        "Warning": rol(s["gold2"], 4.5),
        "Alert": rol(s["rose2"], 4.5, bold=True),
        "Error": rol(s["rose2"], 4.5),
        "Operator": rol(s["op"], 4.5),
    }
    theme = {
        "metadata": {"name": "CalmNight", "license": "SPDX-License-Identifier: MIT", "revision": 1},
        "text-styles": styles,
        "editor-colors": {
            "BackgroundColor": bg, "CurrentLine": "#3A4658", "IconBorder": "#292E39",
            "IndentationLine": "#3A4354", "TabMarker": "#3A4354", "WordWrapMarker": "#3A4354",
            "Separator": "#3A4354", "LineNumbers": "#7A899C", "CurrentLineNumber": s["fg"],
            "CodeFolding": "#7A899C", "BracketMatching": "#46636F", "TextSelection": sel,
            "SearchHighlight": "#6B4A52", "ReplaceHighlight": "#586546", "SpellChecking": "#E08790",
            "MarkBookmark": "#7DA2AD", "MarkBreakpointActive": "#C87D85",
            "MarkBreakpointReached": "#C78673", "MarkBreakpointDisabled": "#55606F",
            "MarkExecution": "#8CA379", "MarkWarning": "#C78673", "MarkError": "#E08790",
            "ModifiedLines": "#C78673", "SavedLines": "#8CA379", "TemplateBackground": "#3A4658",
            "TemplatePlaceholder": "#46636F", "TemplateFocusedPlaceholder": "#5B7C8C",
            "TemplateReadOnlyPlaceholder": "#6B4650",
        },
    }
    return theme


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "validate":
        theme = json.load(open(sys.argv[2]))
        sys.exit(0 if validate(theme) else 1)
    elif len(sys.argv) == 2 and sys.argv[1] == "solve":
        theme = solve()
        print(json.dumps(theme, indent=4))
        ok = validate(theme)
        sys.exit(0 if ok else 1)
    else:
        print(__doc__)
        sys.exit(2)
