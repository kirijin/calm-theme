# Surface status map

What is themed, what is not, and why — an honest inventory.

```
surface            status   notes
color-schemes      done     Calm Night + Calm Day — the origin of the
                            family (2026-12-05); two-pole spec in
                            palette.md
plasma (widgets)   done     Future-dark base, calm colors, v1.1.0
cursors            done     Breeze geometry, calm palette, SVG sources
icons              done     kora base, every fill clamped to HSLuv
                            S <= 44; follows the active scheme; see
                            docs/icons.md (do-not-normalize rule)
kitty              done     calm-night.conf include (Nord family + WCAG
                            safety net); selection keeps stock Nord
                            #FFFACD — the one surface with an upstream
                            holdover, documented in kitty/README.md
konsole            done     CalmNight.colorscheme — kitty ramp
                            byte-identical, opaque; ramp colors exempt
                            from editor floors by family rule
ghostty            done     CalmNight.conf — kitty ramp, spec selection
                            pair, opacity stays personal config; not
                            installed here (conformance-verified only)
foot               done     CalmNight.ini — kitty ramp + native dim0..7
                            = calm faint variants; not installed here
                            (conformance-verified only)
kate / kwrite      done     CalmNight, 6-language rendered proof
calmwall           satellite own repo, linked in README/calmwall.md
zathura            not done zathurarc has no palette entries; it uses
                            system defaults today. If it joins the
                            family, it enters through docs/palette.md.
gnome editors      not done gtk surfaces untouched (incl. gnome-text-
                            editor); same rule.
```

Dark surfaces (kitty, editor, cursors) consume the night pole; the day
pole governs desktop chrome under Calm Day. The panel stays dark under
both by design (plasma.md).

## Cross-surface consistency rules (the audit checklist)

1. seed bytes agree with color-schemes/*.colors (spot: kitty.conf vs
   plasma colors vs CalmNight.theme vs scheme files = #2E3440 / #D8DEE9)
2. accent semantics agree (rose = negative/control, sage = positive/
   strings, teal = focus/functions)
3. no surface ships a color that fails its floor — run
   tools/wcag_contrast_solver.py on any new editor theme
4. a new surface counts as done only with its regression probe named
   (contrast ratio set, pixel-diff count, screenshot metric)