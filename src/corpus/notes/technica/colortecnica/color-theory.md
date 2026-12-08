---
tags: [note, technica, color, color-theory]
---

# Color Theory

> **Color Theory** is the study of how colors interact, the visual effects of color combinations, and the psychological, aesthetic and functional roles of color in design and perception. It provides a structured framework for choosing, combining and using colors effectively.

## The Color Wheel

> A **color wheel** is a visual representation of colors arranged by their chromatic relationship. It is the reference diagram behind complementary, analogous and triadic schemes.

- [Canva color wheel](https://www.canva.com/colors/color-wheel/)

## Subjective Properties

| Property | Description | Implication |
| --- | --- | --- |
| **Color harmony** | Harmonious colors create visual balance and aesthetic appeal. | Influences mood, readability and the effectiveness of a design. |
| **Visual weight** | The perceived "heaviness" or importance of an element. | Directs the eye, establishes a focal point and affects balance. |
| **Aesthetic appeal** | The degree to which a design is considered beautiful or pleasing. | Relates to preference, engagement and perceived quality. |
| **Emotional resonance** | The feeling or mood evoked in the viewer. | Creates a connection with the audience and carries the intended message or brand identity. |

## Color Psychology

> **Color psychology** is the study of how colors influence perception, emotion and behavior. Different colors evoke associations that are culturally influenced and context-dependent.

- [Color psychology](https://en.wikipedia.org/wiki/Color_psychology)

## Palettes

> A **color palette** is a set of colors chosen to be used together, ensuring visual harmony and aesthetic consistency.

### Palette Evaluation

| Category | Criterion | Description | Method | Guidance |
| --- | --- | --- | --- | --- |
| **Harmony** | Color harmony | Visual appeal from color relationships. | Color-wheel analysis, HCL/HSV harmony models. | 0–5: 0 = clashing, 5 = highly harmonious. |
| **Contrast** | Luminance contrast | Brightness difference affecting readability. | Contrast ratio $(L_1 + 0.05)/(L_2 + 0.05)$; WCAG. | WCAG AA ≥ 4.5:1, AAA ≥ 7:1. |
|  | Chromatic contrast | Hue and saturation difference. | ΔE in CIELAB or CIEDE2000; hue-angle difference. | ΔE < 2 indistinguishable, > 10 strong contrast. |
| **Accessibility** | WCAG compliance | Combinations accessible to vision-impaired users. | Ratio calculator; color-blindness simulation. | Pass/fail for AA/AAA. |
| **Perceptual uniformity** | ΔE | Perceived difference between palette elements. | ΔE76, ΔE94, ΔE2000. | ΔE < 2 negligible, 2–10 noticeable, > 10 strong. |
| **Mood** | Emotional tone | Psychological impact of the colors. | Surveys, semantic differential, color–emotion models. | 0–5 match to the intended mood. |
| **Versatility** | Cross-media usability | Suitability for print, digital and environmental contexts. | Soft proofing, gamut mapping, device simulation. | 0–5: 0 = poor translation, 5 = fully consistent. |
| **Culture** | Symbolic meaning | Alignment with cultural and contextual connotations. | Cultural research, focus groups, symbolism databases. | 0–5 per audience alignment. |
| **Brand** | Brand fit | Reflects the brand identity. | Color distance to the brand palette; stakeholder evaluation. | ΔE < 5 = good fit; 0–5 subjective rating. |
| **Consistency** | Color cohesion | Visual consistency across applications. | ΔE measurements; hue/saturation/luminance variance. | Low variance = high cohesion; 0–5. |
| **Saturation** | Vibrancy | Richness or dullness of the colors. | Saturation in HSV/HSL against the intended vibrancy. | 0–5: 0 = too dull, 5 = perfectly vibrant. |
| **Temperature** | Warm vs. cool | Balance between warm and cool tones. | Classify hues; calculate the warm/cool ratio. | 0–5: 0 = unbalanced, 5 = balanced. |
| **Hierarchy** | Color dominance | Which colors attract attention first. | Visual saliency models; area proportions. | 0–5: 0 = confusing, 5 = clear dominance. |
| **Palette size** | Number of colors | The optimal number for clarity and usability. | Count primary/secondary/accent colors. | 0–5: 0 = too complex, 5 = optimal. |
| **Neutrals** | Neutral–accent ratio | Balance of neutrals and accents. | Ratio of gray/white/black to chromatic colors. | 0–5: 0 = poor balance, 5 = ideal. |
| **Legibility** | Text/background readability | Text readable against its background. | Contrast ratio; simulated reading tests. | Pass/fail; 0–5 clarity rating. |
| **Gradients** | Transition quality | Smoothness of gradients. | ΔE between gradient steps; uniformity curves. | 0–5: 0 = abrupt, 5 = perfectly smooth. |
| **Impact** | Visual energy | How much the palette attracts or directs attention. | Eye tracking, saliency algorithms, ratings. | 0–5: 0 = weak, 5 = high impact. |

## Techniques

| Category | Technique | Description |
| --- | --- | --- |
| **Color mixing** | Additive mixing | Combining light colors (RGB); all together produce white. |
| **Color mixing** | Subtractive mixing | Combining pigments or inks (CMY/CMYK); all together produce black. |
| **Harmony & contrast** | Complementary colors | Colors opposite each other on the wheel, for strong contrast. |
| **Harmony & contrast** | Analogous colors | Adjacent colors on the wheel, for harmony. |
| **Harmony & contrast** | Triadic scheme | Three evenly spaced colors, vibrant and balanced. |
| **Gradients** | Gradient creation | Blending colors gradually for depth or flow. |
| **Palettes** | Palette development | Curating a harmonious set for a consistent design language. |
| **Tone & value** | Shading | Adding black to darken a color. |
| **Tone & value** | Tinting | Adding white to lighten a color. |
| **Tone & saturation** | Toning | Adding gray to adjust intensity. |
| **Effects** | Duotone | Two colors for a stylized, graphic effect. |
| **Effects** | Color grading | Adjusting colors in images or video for mood or style. |
| **Perception** | Contrast mapping | Adjusting contrast to improve readability, hierarchy or impact. |
| **Perception** | Color context manipulation | Modifying colors by their surroundings (simultaneous contrast). |
| **Perception** | Color temperature | Warm and cool colors for depth, mood or spatial effect. |
| **Accessibility** | Contrast and color-vision testing | Ensuring combinations are readable and distinguishable. |
| **Data** | Color mapping | Assigning colors to quantitative or categorical data. |
| **Representation** | Color models and spaces | RGB, CMYK, HSL, Lab for precise communication. |
| **Representation** | LUTs | Predefined color transformations for a consistent look. |

## Color Accessibility

> **Color accessibility** is ensuring that color usage in design, visualization and interfaces is perceivable, distinguishable and usable by all users, including those with color-vision deficiencies.

| Aspect | Description |
| --- | --- |
| **Contrast ratio** | Sufficient contrast between foreground and background so text and UI elements are readable (WCAG). |
| **Color-vision deficiency support** | Designing for deuteranopia, protanopia and tritanopia; avoiding problematic pairs, using redundant cues. |
| **Perceptual distinction** | Colors that remain distinguishable across devices and lighting conditions. |
| **Redundant encoding** | Patterns, shapes or labels in addition to color, so color is not the sole differentiator. |
| **Focus indicators** | Clear indication of interactive elements, by color and additional cues. |
| **Accessible palettes** | Palettes that keep visual harmony while meeting contrast and distinction standards. |
| **Simulated testing** | Tools and simulators that show the design under different color-vision deficiencies. |
| **Context awareness** | Background, adjacent colors and environment considered across real settings. |
| **Color blindness** | Design accounts for the common types: deuteranopia, protanopia, tritanopia. |

## Related

- [Color Technology](/view.html?p=notes/technica/colortecnica/readme.md) — the shelf master.
- [Colorimetry](/view.html?p=notes/technica/colortecnica/colorimetry.md) — the measurement side: ΔE and appearance.
- [Color Reproduction](/view.html?p=notes/technica/colortecnica/color-reproduction.md) — the device side: models, gamut, profiles.
- [Interior](/view.html?p=notes/technica/general/design/interior.md) — color and material theory in spatial design.
- [Perception](/view.html?p=notes/nature/life/organism/human/perception.md) — the perceptual context.

## References

- [Color theory](https://en.wikipedia.org/wiki/Color_theory)
- [Color psychology](https://en.wikipedia.org/wiki/Color_psychology)
- [Color wheel](https://en.wikipedia.org/wiki/Color_wheel)
- [Web Content Accessibility Guidelines (WCAG)](https://www.w3.org/WAI/WCAG21/quickref/)
- [Coolors — color palette tool](https://coolors.co/)
- [Canva color wheel](https://www.canva.com/colors/color-wheel/)
