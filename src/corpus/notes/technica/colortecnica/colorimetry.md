---
tags: [note, technica, color, colorimetry]
---

# Colorimetry

> **Colorimetry** is the science of quantifying and describing human color perception using standardized models and observer functions. It bridges physical light measurement (radiometry) and human perception, enabling reproducible color specification in printing, displays and lighting.

## The Stimulus

> **Radiometry** is the quantitative measurement of electromagnetic radiation in terms of absolute power, independent of human perception. It deals with physical energy, not color sensation.

> A **spectral power distribution (SPD)** is the intensity of light as a function of wavelength. It is the physical description of the stimulus, independent of any observer.

## The Observer

> **Photoreceptor response** is how the eye's rods and cones respond to light of different wavelengths and intensities. The three cone classes (S, M, L) are the basis of trichromatic color.

> **Color perception** is the process by which the visual system interprets light of different wavelengths and intensities to produce the subjective experience of color. It is not a direct mapping of physical light, but a function of the spectral composition, the observer's physiology and the cognitive context.

$F\Big(\underbrace{I(\lambda)}_{\text{SPD}}, \underbrace{S_i(\lambda)}_{\text{cone sensitivity}}, \underbrace{O}_{\text{optics}}, \underbrace{N}_{\text{neural processing}}, \underbrace{C}_{\text{context}}\Big)$

- **SPD $I(\lambda)$** — the light's intensity at each wavelength entering the eye.
- **Optics $O$** — the lens and cornea modify the incoming light before it reaches the retina.
- **Cone sensitivity $S_i(\lambda)$** — the retinal cones convert light into three signals (S, M, L).
- **Neural processing $N$** — the brain transforms cone signals into opponent channels and interprets contrast.
- **Context $C$** — surroundings, memory and cognition adjust the perceived color.

## Color as a Representation

> In color science, **color representation** is the method and model used to describe colors numerically in a consistent, reproducible way. Color is both a physical phenomenon and a perceptual experience, so the representation has to state which of the two it carries.

Formally, a color is a vector in a color space — the response of the photoreceptors to the SPD of the incident light — or a mapping:

$C = f(S(\lambda))$

where $S(\lambda)$ is the spectral power distribution, $f$ models the human visual system (cone sensitivities and neural processing), and $C$ is the resulting color stimulus, typically in a tristimulus space such as CIE XYZ.

## Representation Types

| Category | Type | Description | Representation | Limit |
| --- | --- | --- | --- | --- |
| **Physical level** | Spectral | The complete physical specification, independent of observers: the light energy at each wavelength. | Spectral power distribution (SPD), intensity vs. wavelength. | Does not account for human perception; cannot be used directly for display or print. |
| **Perception** | Tristimulus / colorimetric | Color as perceived, based on cone responses and visual processing. | CIE XYZ, CIE xyY. | Device-independent but limited by the observer model; not perceptually intuitive. |
| **Perception** | Perceptual / appearance-based | Color by perceptual attributes: lightness, chroma, hue. | CIE Lab (L\*, a\*, b\*), CIE Luv, Munsell. | Approximate; can be inconsistent under different lighting. |
| **Perception** | Chromaticity | Color independently of brightness; hue and saturation only. | CIE xy, u′, v′. | Ignores lightness; cannot represent full color appearance. |
| **Hybrid / device-dependent** | Device models | Mathematical models for digital or print devices; the numbers depend on the device. | RGB, CMYK, HSV, HSL. | Device-specific; colors vary between devices; not perceptually uniform. |
| **Hybrid / specification** | Standardized systems | Reference systems that provide reproducible colors across media. | Pantone, RAL, ANSI, NCS. | Requires a physical reference; limited by the standard palette. |

## Color Properties

| Property | Description | Tag |
| --- | --- | --- |
| **Hue** | The attribute that classifies a color as red, green, blue, etc.; corresponds to the dominant spectral component. | Perceptual, appearance |
| **Saturation (chroma)** | The intensity or purity of a color; how much it differs from gray of the same brightness. | Perceptual, appearance |
| **Lightness (brightness, luminance)** | The perceived intensity of light emitted or reflected. | Perceptual, appearance |
| **Opacity (transparency)** | The degree to which light passes through a material. | Physical, material |
| **Reflectance (absorption)** | How a surface reflects or absorbs specific wavelengths. | Physical, material |
| **Metamerism** | Two physically different colors that look identical under one illuminant but different under another. | Perceptual, context-dependent |
| **Color temperature** | The association of a color with "warm" (reds, yellows) or "cool" (blues, greens). | Perceptual, contextual |

## Difference and Appearance

| Measure | What it answers |
| --- | --- |
| **Tristimulus integration** | Which XYZ values does this spectrum produce against the standard observer? |
| **Chromaticity coordinates** | What are the hue and saturation, independently of brightness? |
| **ΔE (CIEDE2000 and predecessors)** | How different do two colors look? |
| **Color appearance models (CAMs)** | What will this color look like under a different illuminant, surround or adaptation state? |

## QA

### Can mathematical color representations be device-dependent?

> Yes. A mathematical representation maps abstract color values to the physical characteristics of a specific device. An RGB triplet does not uniquely define a perceived color: its appearance depends on the spectral emission curves of the device's primaries, its gamma response and its luminance range. Two monitors calibrated to the same nominal RGB values can render visually distinct colors because their transfer functions differ.

> Device dependence also arises because spaces such as RGB and CMYK are not perceptually uniform. Transformations between devices require device profiles (for example ICC profiles) that map device-dependent coordinates to a device-independent space such as CIE XYZ or CIE Lab. Without those profiles, identical numerical values can produce very different visual results.

## Related

- [Color Technology](/view.html?p=notes/technica/colortecnica/readme.md) — the shelf master.
- [Color Reproduction](/view.html?p=notes/technica/colortecnica/color-reproduction.md) — the device side: models, gamut, profiles.
- [Color Theory](/view.html?p=notes/technica/colortecnica/color-theory.md) — the design side: palettes, contrast, accessibility.
- [Color Science](/view.html?p=notes/miscellanea/discipline/engineering/color-science.md) — the discipline reading.
- [Light](/view.html?p=notes/nature/light.md) — the stimulus.
- [Human Vision System](/view.html?p=notes/nature/life/organism/human/human-vision-system.md) — the observer.

## References

- CIE. *Commission Internationale de l'Éclairage Proceedings* and the CIE 15 colorimetry standard.
- Wyszecki, G., & Stiles, W. S. *Color Science: Concepts and Methods, Quantitative Data and Formulae.* Wiley.
- Hunt, R. W. G., & Pointer, M. R. *Measuring Colour.* Wiley.
- Fairchild, M. D. *Color Appearance Models.* Wiley.
- Berns, R. S. *Billmeyer and Saltzman's Principles of Color Technology.* Wiley.
- [Colorimetry](https://en.wikipedia.org/wiki/Colorimetry)
- [Color science](https://en.wikipedia.org/wiki/Color_science)
