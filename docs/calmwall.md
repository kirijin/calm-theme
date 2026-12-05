# calmwall — satellite project

Own repo: https://github.com/kirijin/calmwall (private). This repo links
it as the wallpaper half of the calm family; calmwall is developed
independently and versioned there (v0.3.0 at time of writing).

## What it is

Plasma 6 wallpaper plugin that grades any image to sit in harmony with
the active Calm Night / Calm Day scheme: automatic blur, desaturation
and a slight hue pull toward the palette. Parameters are computed from
the walltz research and from the scheme's own anchors — no fixed
presets.

## Architecture (reconstruction from the project record)

```
image -> 64x64 cover-crop decode -> walltz 5 metrics (CalmAnalyzer, C++)
       -> parameter solver vs palette
       -> full-res x DPR decode -> 2x supersampled mipmapped
          ShaderEffectSource -> MultiEffect (blur blurMax 48,
          saturation = satMult - 1) -> hue/dither ShaderEffect
          (NTSC YIQ, Q-row +0.3112) -> Rectangle overlay
          (scheme bg, alpha <= 0.25)
```

Key invariants:

- the wallpaper may never out-saturate the UI palette
  (target 0.8x scheme accent saturation, clamped)
- blur sigma 3-9 picked by the solver from the walltz metrics, not fixed
- palette source: C++ QML extension (KConfigWatcher on kdeglobals),
  regrades on scheme change ~500 ms animated
- no image set -> renders the scheme's own background color

## Relationship to this repo

Same palette spec (`docs/palette.md`), same calm discipline; separate
codebase, separate license, separate CI. The overlay tint rule
(alpha <= 0.25 over the theme bg) is the wallpaper-side echo of the
"never out-saturate, never out-contrast" family rule.