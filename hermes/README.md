<!--
SPDX-License-Identifier: MIT
-->

# Calm Night — Hermes Agent skin

One-surface YAML skin for the [Hermes Agent](https://hermes-agent.nousresearch.com)
CLI/TUI/desktop, themed every surface from the Calm Night palette. The skin
covers chrome (prompt, status bar, borders), semantics (ok/warn/critical),
diff colors, and code syntax in one file.

Palette provenance:

- background `#2E3440` — `color-schemes/CalmNight.colors` `[Colors:Window]`
  BackgroundNormal
- accent `#7DA2AD` — ForegroundActive frost blue
- syntax tokens — `kate/CalmNight.theme` text-styles (string greens, warm
  sand numbers, muted comments)
- status tokens are hue-preserving lightness lifts of the scheme's
  Positive/Neutral/Negative roles, raised to clear WCAG AA

Readability: every text pair audited with the contrast audit from the
Hermes themes skill — all pairs >= 4.5:1 vs their backgrounds, floor
4.52:1 (body text `ui_text` 9.25:1, status bar 10.51:1).

## Install

    calm-night.yaml -> ~/.hermes/skins/calm-night.yaml
    hermes config set display.skin calm-night

Revert with `hermes config set display.skin default` (or `/skin default`
inside Hermes).

## License

MIT (see the repo LICENSE notes — same terms as the rest of the
MIT-licensed components).
