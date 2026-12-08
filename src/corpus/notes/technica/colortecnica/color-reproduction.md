---
tags: [note, technica, color, color-reproduction]
---

# Color Reproduction

> **Color reproduction** is the practice of making a color on one medium match a color on another: capturing it, specifying it, converting it through a device profile, and checking the result against its tolerance. The practice exists because devices do not share a gamut and color spaces are not perceptually uniform.

## Color Models

> A **color model** is a mathematical or perceptual framework for representing colors as coordinates in a structured space.

| Model | Description | Representation | Type | Use |
| --- | --- | --- | --- | --- |
| **RGB** | Colors created by mixing red, green and blue light. | (R, G, B), 0–255 or 0–1 | Additive | Digital displays, web design, computer graphics |
| **CMY (CMYK)** | Colors printed with cyan, magenta and yellow inks; K is black for depth. | (C, M, Y) or (C, M, Y, K) percentages | Subtractive | Printing, publishing, physical media |
| **HSV (HSB)** | Hue, saturation and value/brightness, an intuitive selection model. | (H°, S%, V%) | Cylindrical | Color pickers, graphics software, image editing |
| **HSL** | HSV with lightness instead of value. | (H°, S%, L%) | Cylindrical | Color pickers, design, CSS |
| **CIE XYZ** | Standard tristimulus space based on human vision. | (X, Y, Z) | Device-independent | Color science, conversion reference |
| **CIE Lab** | Perceptually uniform; separates lightness from the color components. | (L\*, a\*, b\*) | Perceptually uniform | Color comparison, quality control, image analysis |
| **YUV (YCbCr)** | Separates luminance from chrominance for compression. | (Y, U, V) or (Y, Cb, Cr) | Luminance–chrominance | Video compression, broadcasting |
| **YIQ** | The NTSC television separation of brightness and color. | (Y, I, Q) | Luminance–chrominance | Analog TV, NTSC video |

## Specification Systems

> A **color specification system** defines, names and communicates colors so they can be reproduced consistently across devices, media and materials. Unlike a mathematical model, it supplies a **reference standard** — a swatch, a code or a name.

| System | Description | Use |
| --- | --- | --- |
| **Pantone Matching System (PMS)** | Numbered swatches for exact matching across print and digital media. | Graphic design, printing, branding, product design |
| **RAL** | European numeric codes for standardized paints and coatings. | Industrial coatings, architecture, product manufacturing |
| **Munsell** | Hue, value and chroma in a perceptually uniform framework. | Education, research, soil and material analysis, design |
| **ANSI / Federal Standard 595** | Standardized color codes for US government and military use. | Aerospace, military equipment, compliance |
| **CIE standards (XYZ, Lab)** | Device-independent specification based on a standard observer and illuminant. | Measurement, calibration, research, cross-device consistency |

## The Reproduction Pipeline

| Stage | What happens | The failure it prevents |
| --- | --- | --- |
| **Capture** | The stimulus is measured or photographed with a characterized sensor. | An uncharacterized capture has no colorimetric meaning. |
| **Characterize** | The source device is profiled against a reference. | Without a source profile the input numbers cannot be converted. |
| **Convert** | The color is transformed through a device-independent space (XYZ or Lab). | A direct device-to-device conversion has no common reference. |
| **Gamut map** | Out-of-gamut colors are mapped into the destination gamut. | Clipping produces flat, banded color. |
| **Proof** | The result is simulated on the destination device. | The first proof is cheaper than the reprint. |
| **Verify** | The achieved difference (ΔE) is measured against the tolerance. | A match is a claim that needs a measurement. |

## Techniques

| Technique | Description |
| --- | --- |
| **Calibration** | Bring a device to a known state (white point, gamma, luminance) before profiling. |
| **Profiling (ICC)** | Record the device's color behavior so conversions can compensate for it. |
| **Soft proofing** | Simulate the destination device on a calibrated display. |
| **Gamut mapping** | Choose what happens to colors the destination cannot reproduce. |
| **Color grading** | Adjust colors in an image or video for mood, continuity or style. |
| **LUTs (look-up tables)** | Apply a predefined color transformation for a consistent look. |
| **Color-space conversion** | Move between RGB, HSV, Lab, YUV and the other models. |

## Related

- [Color Technology](/view.html?p=notes/technica/colortecnica/readme.md) — the shelf master.
- [Colorimetry](/view.html?p=notes/technica/colortecnica/colorimetry.md) — the measurement and observer side.
- [Color Theory](/view.html?p=notes/technica/colortecnica/color-theory.md) — the design side: palettes, contrast, accessibility.
- [Image Processing](/view.html?p=notes/technica/computation/miscelanea/image-procesing.md) — color-space conversion in image pipelines.
- [Computer Vision](/view.html?p=notes/technica/computation/miscelanea/computer-vision.md) — color spaces in machine vision.
- [Visiotecnica](/view.html?p=notes/technica/general/visiotecnica.md) — visualization and vision systems.

## References

- [Color model](https://en.wikipedia.org/wiki/Color_model)
- [Color management](https://en.wikipedia.org/wiki/Color_management)
- [ICC profile](https://en.wikipedia.org/wiki/ICC_profile)
- [Gamut](https://en.wikipedia.org/wiki/Gamut)
- [Pantone](https://en.wikipedia.org/wiki/Pantone)
- [RAL colour standard](https://en.wikipedia.org/wiki/RAL_colour_standard)
- [Munsell color system](https://en.wikipedia.org/wiki/Munsell_color_system)
- [Coating](https://en.wikipedia.org/wiki/Coating)
