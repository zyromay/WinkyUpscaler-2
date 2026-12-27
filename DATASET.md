# WinkyUpscaler 2 — Dataset & Transparency

The training dataset (~29–31 GB, lossless `640×640` crops) is **not uploaded to GitHub** due to its size. Instead, this document provides the **exact audited counts**, licenses, filtering rules, and degradation pipeline used to construct it.

## Exact Composition (Audited from Manifests)

| Category | License | Unique Source Images | Lossless `640×640` Crops | Training Weight |
| --- | --- | ---: | ---: | ---: |
| **General** *(animals, architecture, interiors, food, vehicles, plants, objects, landscapes)* | CC0 1.0 / Public Domain Mark 1.0 | — | **33,643** | **26%** |
| **Faces** *(adult-only, eyes/brows/mouth/cheek/hair crops)* | CC0 1.0 / Public Domain Mark 1.0 | — | **14,539** | **36%** |
| **Real text** *(PP-OCR detected, CRNN verified ≥ 0.60)* | CC0 1.0 / Public Domain Mark 1.0 | — | **12,826** | **14%** |
| **Bokeh** *(sharp subject + blurry background)* | CC0 1.0 / Public Domain Mark 1.0 | — | **4,920** | **10%** |
| **Subtotal — Real Photos (PD12M)** | **CC0 1.0: 50,339 (76.4%) · PDM 1.0: 15,589 (23.6%)** | **43,103** | **65,928** | **86%** |
| **Synthetic text** *(~280 OFL fonts)* | OFL-1.1 (rendered) | — | **12,000** | **14%** |
| **Grand Total** | | **43,103+** | **77,928** | **100%** |

### Face Crop Sub-Breakdown (`14,539` crops)
- Eyes: **8,596**
- Hair: **2,334**
- Mouth: **2,194**
- Cheek / skin: **1,327**
- Forehead: **88**

### Validation Split
- **1 in every 40** source photos is assigned to a sealed hold-out validation split, never seen during training.

## Licenses & Legal Notes

- **Source imagery:** **PD12M** (Spawning) filtered strictly to:
  - `https://creativecommons.org/publicdomain/zero/1.0/` (**CC0 1.0**) — **50,339 crops (76.4%)**
  - `https://creativecommons.org/publicdomain/mark/1.0/` (**Public Domain Mark 1.0**) — **15,589 crops (23.6%)**
- **Synthetic typography:** rendered locally using ~280 **SIL Open Font License (OFL-1.1)** fonts (documents, tables, graphic layouts, perspective overlays, accents, Greek, Cyrillic).
- **No AI-generated training images:** images from Gemini / Google Flow were explicitly excluded due to their terms of service.
- **Training-only perceptual networks:** Stage 2 used **DINOv2** (Apache-2.0) and standard **VGG/DISTS** perceptual losses strictly during training. None of those weights ship in the exported models.
- **Portrait/likeness caveat:** CC0 covers copyright, not personality or likeness rights. Caption filters were applied to keep face crops adult-only and exclude statues/dolls/masks, though automated text filtering is never 100% perfect.

## Quality Filtering Rules

- **EXIF pre-flight:** only images passing sensor/resolution checks are downloaded, then downscaled by at least `0.5×` (max 9 MP) before cropping `640×640` lossless PNGs into `.tar` shards with JSONL manifests (ID, URL, license, dimensions).
- **Faces:** minimum face size ≥ 260 px after downscale, skin-texture threshold ≥ 1.5, focus measured strictly at crop center (`in_focus >= 0.215`).
- **Real text:** detected with PP-OCR (minimum glyph height 28 px HR / 7 px LR), then verified readable by a CRNN reader (Apache-2.0) with confidence ≥ 0.60 to discard fences/patterns mistaken for text.
- **General:** flat/uniform regions downsampled by 75%; max 2 crops per photo (1 if sourced from portrait photos).

## Degradation Pipeline (LR Pixel Space)

All degradations are measured in **low-resolution pixel space** so blur survives `4×` downsampling:
- **Blur:** Gaussian, defocus, motion blur
- **Resizing & sampling:** random interpolation jitter
- **Noise & compression:** sensor noise, double JPEG, WebP, phone-style denoise, oversharpening
- **Severity mix:** ~18% clean, ~68% mild-to-medium, ~14% severe
- **Blur-only bucket:** **14%** of samples contain blur only (Gaussian `0.5–2.2 px` or defocus) with at most light noise/JPEG
- **Text protection:** text crops only receive mild/compression degradation (6% strong compression only) so the model learns to **recover** characters instead of inventing glyphs.
