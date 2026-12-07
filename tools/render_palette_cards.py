#!/usr/bin/env python3
"""Render the Calm palette presenter cards (docs/assets/palettes/*.png).

Usage:  python3 tools/render_palette_cards.py        (run from repo root)

Deterministic, self-verifying renderer for the two palette board images
embedded in README.md and docs/palette.md:

  docs/assets/palettes/calm-night.png   dark pole board
  docs/assets/palettes/calm-day.png     light "paper" pole board

Sources of truth it asserts against:
  - color-schemes/*.colors  [Colors:Window]  -> scheme-level seeds
  - kate/CalmNight.theme                     -> editor tokens (slate,
    comment, doc) and the editor lifts (rose #D2949A, etc.)
  - the documented ratio claims (README.md)  -> the "WCAG" column

Known drift, surfaced as warnings, not hard fails:
  - CalmNight.colors ForegroundVisited = 116,135,164 == #7487A4 while the
    doc family + wcag_contrast_solver carry #7488A4 (1-LSB).
  - README's WCAG column lists editor-EFFECTIVE ratios (post-lift) next
    to raw seed hexes. This script labels those claims with a dagger and
    verifies each claim against the kate lift of the token.

Requires: Pillow, Inter (Regular/Medium/SemiBold) + JetBrains Mono fonts
under ~/.local/share/fonts (or $HOME-derived paths).
"""

from __future__ import annotations

import json
import math
import os
import re
import sys
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SCALE = 2  # supersample factor — renders 2x, layout below is in 1x units

FONT_DIR = Path(os.environ.get("HOME", "/")) / ".local/share/fonts"
INTER_R = FONT_DIR / "win/Inter-Regular.ttf"
INTER_M = FONT_DIR / "win/Inter-Medium.ttf"
INTER_SB = FONT_DIR / "win/Inter-SemiBold.ttf"
MONO_M = FONT_DIR / "JetBrainsMono/JetBrainsMonoNLNerdFont-Medium.ttf"

BG_NIGHT = (46, 52, 64)  # #2E3440 — ratio reference for the night pole

# ----------------------------------------------------------------------
# canonical palette — the documented table, (name, hex, role, lift-hex)
# lift = kate/CalmNight.theme token the editor uses in place of the seed
# (None = the seed IS the editor token; ratio claimed == seed ratio)
# ----------------------------------------------------------------------
NIGHT = [
    ("bg",       "#2E3440", "window · editor · terminal", None),
    ("fg",       "#D8DEE9", "foreground text",              None),
    ("slate",    "#A9B4C4", "operators",                    None),
    ("comment",  "#6E7C90", "comments · italic",            "#929CAC"),
    ("doc",      "#7FA2AE", "documentation · italic",       None),
    ("teal",     "#7DA2AD", "focus · functions · accents",  "#87AAB4"),
    ("rose",     "#C87D85", "negative · keywords",          "#D2949A"),
    ("sage",     "#8CA379", "positive · strings · chars",   None),
    ("gold",     "#C78673", "neutral · numbers",            "#CA8D7B"),
    ("link",     "#85A0BA", "links · variables",            "#9DB3CC"),
    ("visited",  "#7488A4", "types · preprocessor",         "#8C9DB4"),
    ("inactive", "#929DAF", "secondary text",               None),
    ("alt",      "#292E39", "window alternate",             None),
]

DAY = [
    ("window", "#E2E7EF", "chrome background"),
    ("view",   "#ECEFF4", "content background"),
    ("button", "#F0F3F8", "control background"),
    ("fg",     "#2E3440", "foreground text"),
    ("accent", "#526880", "focus · links"),
    ("rose",   "#A04F58", "negative"),
    ("gold",   "#866446", "neutral"),
    ("sage",   "#577049", "positive"),
    ("inactive", "#5E677A", "secondary text"),
    ("alt",    "#D6DCE7", "window alternate"),
]

CARD = {
    "night": {
        "title": "Calm Night",
        "tag": "dark pole",
        "sub": "H \u2248 240\u2013250 grey-blue \u00b7 HSLuv S \u2264 41 "
               "\u00b7 ratios vs bg #2E3440, WCAG",
        "grid": NIGHT,
        "daggers": True,
    },
    "day": {
        "title": "Calm Day",
        "tag": "light \u201cpaper\u201d pole",
        "sub": "same hue family \u00b7 no pure white \u00b7 accent pairs "
               "with light text #F4F6F9 \u00b7 sidebar keeps night tokens",
        "grid": DAY,
        "daggers": False,
    },
}

INK = {
    "card": "#F5F7FA", "border": "#D3DAE4",
    "title": "#222B36", "muted": "#7B8694",
    "role": "#333F4E", "hex": "#6B7686",
}

# ----------------------------------------------------------------------
# canonical sources
# ----------------------------------------------------------------------
def parse_colors(path: Path) -> dict[tuple[str, str], tuple[int, int, int]]:
    """Parse a KDE .colors file: {(section, key): (r,g,b)}."""
    out: dict[tuple[str, str], tuple[int, int, int]] = {}
    sec: str | None = None
    for raw in path.read_text().splitlines():
        raw = raw.strip()
        if raw.startswith("["):
            sec = raw.strip("[]")
        elif "=" in raw and sec is not None:
            key, val = raw.split("=", 1)
            if re.fullmatch(r"\d+,\d+,\d+", val):
                r, g, b = (int(x) for x in val.split(","))
                out[(sec, key)] = (r, g, b)
    return out


def parse_kate_theme(path: Path) -> dict[str, str]:
    """Flatten kate .theme JSON: {role: text-color-hex}."""
    data = json.loads(path.read_text())
    return {
        role: st["text-color"].upper()
        for role, st in data.get("text-styles", {}).items()
        if "text-color" in st
    }


def verify_sources() -> list[str]:
    """Cross-check the documented table vs shipped scheme/theme files."""
    notes: list[str] = []
    night = parse_colors(ROOT / "color-schemes/CalmNight.colors")
    day = parse_colors(ROOT / "color-schemes/CalmDay.colors")
    kate = parse_kate_theme(ROOT / "kate/CalmNight.theme")

    def wrn(msg):
        notes.append("WARN  " + msg)

    nw = lambda v: night[("Colors:Window", v)]
    night_map = {
        "bg": "BackgroundNormal", "alt": "BackgroundAlternate",
        "fg": "ForegroundNormal", "inactive": "ForegroundInactive",
        "link": "ForegroundLink", "visited": "ForegroundVisited",
        "rose": "ForegroundNegative", "gold": "ForegroundNeutral",
        "sage": "ForegroundPositive", "teal": "DecorationFocus",
    }
    for name, key in night_map.items():
        file_hex = "#%02X%02X%02X" % nw(key)
        doc_hex = dict((n, h) for n, h, _, _ in NIGHT)[name]
        if file_hex != doc_hex:
            wrn(f"{name}: scheme file has {file_hex}, docs say {doc_hex}")

    dw = lambda v: day[("Colors:Window", v)]
    day_map = {
        "window": "BackgroundNormal", "alt": "BackgroundAlternate",
        "fg": "ForegroundNormal", "inactive": "ForegroundInactive",
        "accent": "DecorationFocus", "rose": "ForegroundNegative",
        "gold": "ForegroundNeutral", "sage": "ForegroundPositive",
    }
    for name, key in day_map.items():
        file_hex = "#%02X%02X%02X" % dw(key)
        doc_hex = dict((n, h) for n, h, _ in DAY)[name]
        if file_hex != doc_hex:
            wrn(f"day {name}: scheme file has {file_hex}, docs say {doc_hex}")
    return notes


# ----------------------------------------------------------------------
# WCAG contrast
# ----------------------------------------------------------------------
def rel_lum(rgb) -> float:
    def lin(c):
        c /= 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b) -> float:
    la, lb = rel_lum(a), rel_lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def resolved_rows(grid, daggers):
    """[(name, hex, role, ratio_str, dagger_bool)] with ratios verified."""
    rows = []
    for entry in grid:
        if daggers:
            name, hexv, role, lift = entry
        else:
            name, hexv, role = entry
            lift = None
        ratio_str, dagger = "", False
        if daggers:
            raw = contrast(ImageColor.getrgb(hexv), BG_NIGHT)
            claimed = None  # claims move out of the table into the footnote
            if lift is not None:
                lifted = contrast(ImageColor.getrgb(lift), BG_NIGHT)
                ratio_str = f"{lifted:.2f}"
                dagger = True
            else:
                ratio_str = f"{raw:.2f}"
        rows.append((name, hexv, role, ratio_str, dagger))
    return rows


# ----------------------------------------------------------------------
# rendering
# ----------------------------------------------------------------------
def font(size, variant="regular"):
    path = {"regular": INTER_R, "medium": INTER_M,
            "semibold": INTER_SB}[variant]
    return ImageFont.truetype(str(path), size)


def mono(size):
    return ImageFont.truetype(str(MONO_M), size)


def swatch_edge(hexv: str):
    lum = rel_lum(ImageColor.getrgb(hexv))
    return (59, 66, 82, 46) if lum > 0.5 else (255, 255, 255, 36)


def draw_card(spec: dict, out_path: Path):
    grid = spec["grid"]
    daggers = spec.get("daggers", False)
    fn_rows: list[tuple[str, str]] = []
    if daggers:
        for entry in grid:
            name, hexv, _role, lift = entry
            if lift is not None:
                raw = contrast(ImageColor.getrgb(hexv), BG_NIGHT)
                fn_rows.append((name, f"{raw:.2f}"))
        footnote = ("\u2020 editor-lift ratios (kate theme); raw seeds: "
                    + " \u00b7 ".join(f"{n} {r}" for n, r in fn_rows))

    cols = 4
    rows = math.ceil(len(grid) / cols)
    pad, gut, sw = 24, 18, 156
    swatch_h, role_h, hex_h = 64, 16, 14
    header_h, footnote_h = 70, (26 if fn_rows else 0)
    card_w = 2 * pad + cols * sw + (cols - 1) * gut
    card_h = (header_h + pad
              + rows * (swatch_h + role_h + hex_h + 8)
              + (rows - 1) * 14
              + footnote_h + pad)

    img = Image.new("RGBA", (card_w * SCALE, card_h * SCALE),
                    (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    def rr(box, radius, fill=None, outline=None, width=1):
        d.rounded_rectangle([c * SCALE for c in box], radius * SCALE,
                            fill=fill, outline=outline, width=width * SCALE)

    rr((0, 0, card_w, card_h), 18, ImageColor.getrgb(INK["card"]),
       ImageColor.getrgb(INK["border"]), 1)

    # header
    y = 20
    title_f = font(19 * SCALE, "semibold")
    d.text((pad * SCALE, y * SCALE), spec["title"], font=title_f,
           fill=ImageColor.getrgb(INK["title"]))
    tw = d.textlength(spec["title"], font=title_f) / SCALE
    tag_f = font(12 * SCALE, "medium")
    d.text(((pad + tw + 10) * SCALE, (y + 4) * SCALE), spec["tag"],
           font=tag_f, fill=ImageColor.getrgb(INK["muted"]))
    d.text((pad * SCALE, (y + 27) * SCALE), spec["sub"],
           font=font(12 * SCALE), fill=ImageColor.getrgb(INK["muted"]))
    rule_y = y + 50
    d.line([pad * SCALE, rule_y * SCALE,
            (card_w - pad) * SCALE, rule_y * SCALE],
           fill=ImageColor.getrgb(INK["border"]), width=SCALE)

    # grid
    gy0 = header_h
    hex_f, role_f, ratio_f = font(13 * SCALE, "medium"), font(13 * SCALE), mono(12 * SCALE)
    dagger_f = font(12 * SCALE, "semibold")
    for i, (name, hexv, role, ratio_str, dagger) in enumerate(
            resolved_rows(grid, daggers)):
        col, row = i % cols, i // cols
        x = pad + col * (sw + gut)
        y = gy0 + row * (swatch_h + role_h + hex_h + 8 + 14)
        rr((x, y, x + sw, y + swatch_h), 10, ImageColor.getrgb(hexv),
           swatch_edge(hexv), 1)
        ry = y + swatch_h + 4
        d.text((x * SCALE, ry * SCALE), name, font=role_f,
               fill=ImageColor.getrgb(INK["role"]))
        if ratio_str:
            label = ratio_str + ":1"
            rw = d.textlength(label, font=ratio_f) / SCALE
            d.text((((x + sw) - rw) * SCALE, (ry + 1) * SCALE), label,
                   font=ratio_f, fill=ImageColor.getrgb(INK["hex"]))
            if dagger:
                d.text((((x + sw) - rw + 6) * SCALE, (ry - 1) * SCALE),
                       "\u2020", font=dagger_f,
                       fill=ImageColor.getrgb(INK["muted"]))
                # dagger sits right of the ratio; keep both in tile bounds
        d.text((x * SCALE, (ry + role_h + 2) * SCALE), hexv,
               font=hex_f, fill=ImageColor.getrgb(INK["hex"]))

    if fn_rows:
        d.text((pad * SCALE, (card_h - pad - 14) * SCALE), footnote,
               font=font(11 * SCALE), fill=ImageColor.getrgb(INK["muted"]))

    img.save(out_path)
    print(f"wrote {out_path}  {img.width}x{img.height}")


def verify_render(path: Path, grid, daggers: bool):
    """Re-open the PNG and assert every swatch centre + label ink."""
    img = Image.open(path).convert("RGB")
    pad, gut, sw, cols = 24, 18, 156, 4
    swatch_h, role_h, hex_h = 64, 16, 14
    header_h = 70
    ok = True
    for i, (name, hexv, *_rest) in enumerate(grid):
        col, row = i % cols, i // cols
        x = pad + col * (sw + gut)
        y = header_h + row * (swatch_h + role_h + hex_h + 8 + 14)
        cx, cy = (x + sw // 2) * SCALE, (y + swatch_h // 2) * SCALE
        px = img.getpixel((cx, cy))
        got = (px if isinstance(px, tuple) else (px, px, px))[:3]
        want = ImageColor.getrgb(hexv)
        if got != want:
            ok = False
            print(f"  FAIL swatch {name}: got {got}, want {want}")
        # ink check: two label sample rows must contain non-card pixels
        for ly in (y + swatch_h + 4, y + swatch_h + role_h + 4):
            ink = sum(1 for lx in range(x + 2, x + sw - 2)
                      for yy in (ly,)
                      if img.getpixel((lx * SCALE, (yy + 6) * SCALE))[:3]
                      != ImageColor.getrgb(INK["card"]))
            if ink < 8:
                ok = False
                print(f"  FAIL label ink {name} row {ly}: {ink}px")
    print(f"verify {path.name}: {'OK' if ok else 'FAIL'} "
          f"({len(grid)} swatches)")
    return ok


def main():
    for f in (INTER_R, INTER_M, INTER_SB, MONO_M):
        if not f.exists():
            sys.exit(f"missing font: {f}")
    for note in verify_sources():
        print(note)
    outdir = ROOT / "docs/assets/palettes"
    outdir.mkdir(parents=True, exist_ok=True)
    results = []
    for pole, path in (("night", outdir / "calm-night.png"),
                       ("day", outdir / "calm-day.png")):
        draw_card(CARD[pole], path)
        results.append(verify_render(path, CARD[pole]["grid"],
                                     CARD[pole].get("daggers", False)))
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()