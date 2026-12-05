# Theoretical grounding — why these colors

The calm family rests on color-emotion and cognitive-load research
(Wilms & Oberfeld; Song et al.; Xu et al.) plus the WCAG accessibility
standard. Every design rule below maps to a verified finding; the
citations were checked against the published abstracts, not recalled.

## Sources

```
Wilms & Oberfeld (2018)
  "Color and emotion: effects of hue, saturation, and brightness"
  Psychological Research, 82(5), 896-914.  doi 10.1007/s00426-017-0880-8
  N=62, factorial 3 hue x 3 saturation x 3 brightness + 3 achromatic;
  valence/arousal ratings + skin conductance + heart rate.
  Verified findings:
  - saturated and bright colors were associated with higher arousal
  - arousal increased from blue and green to red
  - valence was highest for saturated and bright colors (hue-dependent:
    blue preferred over other hues, but only at high saturation)
  - saturated/bright colors caused stronger skin conductance responses
  - achromatic colors caused short-term heart-rate deceleration;
    chromatic colors caused acceleration

Song et al. (2025)
  "Comparative analysis of color emotional perception in art and
  non-art university students: hue, saturation, and brightness effects
  in the Munsell color system"
  BMC Psychology, 13:650.  doi 10.1186/s40359-025-03034-y
  36 art + 36 non-art students, 7-point valence ratings.
  Verified findings:
  - brightness and saturation significantly influence emotional
    responses to color
  - warmer colors (orange) rated more positive, cooler (blue) less so
  - non-art students responded more strongly to saturation than art
    students did — saturation is the lever for the audience this
    family is built for

Xu et al. (2026)
  "Decoding the Impact of Low-Saturation Color Background on Working
  Memory: Insights From fNIRS, Eye Tracking, and Subjective Assessments"
  Color Research & Application.  doi 10.1002/col.70040
  N=38, 2-back working-memory task under nine background colors.
  Verified findings:
  - low-saturation cyan backgrounds significantly improved performance
    (faster response, higher accuracy) and reduced cognitive strain
  - red and purple backgrounds increased cognitive load (slower,
    less accurate)
  - cyan/blue backgrounds increased dorsolateral-prefrontal activation,
    correlating with the better metrics

Erratum: our research records cited this as "Zhang et al. 2026"; the
verified author list is Xu, Wang, Jin, Cheng & Yu. The claim (low-sat
backgrounds aid working memory) is unchanged.
```

## Research -> design mapping

```
finding (source)                          design decision
saturated+bright = higher arousal         saturation discipline: night
(Wilms & Oberfeld 2018)                   surfaces S <= 41 (HSLuv),
                                          day paper single-digit S;
                                          fg never pure white, bg never
                                          pure black (brightness pole)
arousal: blue/green < red                 hue family H ~240-250 grey-
(Wilms & Oberfeld 2018)                   blue; accents stay desaturated
                                          rose/sage/gold — never pure
                                          high-chroma primaries
achromatic = heart-rate deceleration      near-achromatic background,
(Wilms & Oberfeld 2018)                   flat matte surfaces (plasma
                                          panel opacity 0.9, shadows
                                          zeroed), calm roughly-grey
                                          bases under every accent
low-sat cyan -> better working memory     low-saturation blue-grey is
(Xu et al. 2026)                          the work surface: editor bg,
                                          view bg, terminal bg
saturation is the strong lever for        the day/night schemes (and
non-art users (Song et al. 2025)          derived surfaces) tune
                                          saturation first, hue second
WCAG 1.4.3 / 1.4.6 (contrast floors)      floors: body >= 7:1, tokens
                                          >= 4.5:1, scheme chrome
                                          4.3/4.4:1 — the accessibility
                                          half of "readability-first"
```

One deliberate divergence: Song et al. found cooler colors rated less
positive on valence. Calm chooses the low-arousal / low-cognitive-load
pole (blue-grey) over the maximally-positive pole — the goal is a place
to work, not a place to excite.

## Where this lives

- Scheme header comments reference this lineage (2026-12-05)
- calmwall (satellite repo) applies the same theory to wallpapers
  (Wilms & Oberfeld 2018; Xu et al. 2026)
- Full WCAG floor specification: `palette.md`