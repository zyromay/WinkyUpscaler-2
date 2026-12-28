# WinkyUpscaler 2: Benchmarks

**Winky V2 takes the overall lead, up to 23× faster.** Detailed has the best three-dataset average in LPIPS, PSNR-Y and SSIM-Y, and Winky V2 is first in 7 of 9 single tests. `NMKD-Siax 200k` wins the other two, both on Urban100. Detailed is 5.1× faster than the ESRGAN-class models, Fast up to 23×.

<p>
  <a href="benchmarks/ranking-dark.png#gh-dark-mode-only"><img src="benchmarks/ranking-dark.png" width="880" alt="Overall ranking. Winky V2 Detailed is first for quality and 5 times faster than Real-ESRGAN x4plus. NMKD-Siax 200k is second, HAT-L third, and Winky V2 Fast fourth and 23 times faster."></a>
  <a href="benchmarks/ranking-light.png#gh-light-mode-only"><img src="benchmarks/ranking-light.png" width="880" alt="Overall ranking. Winky V2 Detailed is first for quality and 5 times faster than Real-ESRGAN x4plus. NMKD-Siax 200k is second, HAT-L third, and Winky V2 Fast fourth and 23 times faster."></a>
</p>

## Quality, test by test

<p>
  <a href="benchmarks/quality-dark.png#gh-dark-mode-only"><img src="benchmarks/quality-dark.png" width="880" alt="LPIPS visual error on Set14, BSD100 and Urban100, lower is better. Winky V2 Detailed is first on Set14 and BSD100, and second on Urban100 behind NMKD-Siax 200k."></a>
  <a href="benchmarks/quality-light.png#gh-light-mode-only"><img src="benchmarks/quality-light.png" width="880" alt="LPIPS visual error on Set14, BSD100 and Urban100, lower is better. Winky V2 Detailed is first on Set14 and BSD100, and second on Urban100 behind NMKD-Siax 200k."></a>
</p>

## Speed

`ClearRealityV1` and `Winky V2 Fast` run at practically the same speed. Fast has the lower visual error on all three datasets.

## All the numbers

Best value of each column in **bold**.

<!-- tables:start -->
### LPIPS (lower is better)

| Model | Set14 | BSD100 | Urban100 |
| :--- | ---: | ---: | ---: |
| **Winky V2 Detailed** | **0.1409** | **0.1833** | 0.1587 |
| NMKD-Siax 200k | 0.1648 | 0.2006 | **0.1402** |
| HAT-L (Nomos8k) | 0.1755 | 0.2201 | 0.1697 |
| **Winky V2 Fast** | 0.1766 | 0.2284 | 0.1967 |
| 4x-UltraSharp | 0.2102 | 0.2499 | 0.1949 |
| ClearRealityV1 | 0.2176 | 0.2615 | 0.2178 |
| Real-ESRGAN x4plus | 0.2352 | 0.2841 | 0.2141 |
| Bicubic | 0.4408 | 0.5286 | 0.4724 |

### PSNR-Y (higher is better)

| Model | Set14 | BSD100 | Urban100 |
| :--- | ---: | ---: | ---: |
| **Winky V2 Fast** | 27.02 | **26.27** | 24.32 |
| **Winky V2 Detailed** | **27.15** | 26.23 | **24.76** |
| Bicubic | 26.22 | 26.05 | 23.24 |
| HAT-L (Nomos8k) | 26.50 | 25.92 | 24.30 |
| ClearRealityV1 | 25.83 | 25.61 | 23.59 |
| Real-ESRGAN x4plus | 25.41 | 25.12 | 22.68 |
| NMKD-Siax 200k | 26.07 | 25.12 | 24.35 |
| 4x-UltraSharp | 25.12 | 24.55 | 22.98 |

### SSIM-Y (higher is better)

| Model | Set14 | BSD100 | Urban100 |
| :--- | ---: | ---: | ---: |
| **Winky V2 Detailed** | **0.7354** | **0.6887** | 0.7414 |
| **Winky V2 Fast** | 0.7318 | 0.6861 | 0.7221 |
| HAT-L (Nomos8k) | 0.7226 | 0.6756 | 0.7383 |
| Bicubic | 0.7087 | 0.6721 | 0.6615 |
| ClearRealityV1 | 0.7133 | 0.6717 | 0.7108 |
| Real-ESRGAN x4plus | 0.6946 | 0.6528 | 0.6853 |
| NMKD-Siax 200k | 0.7074 | 0.6524 | **0.7424** |
| 4x-UltraSharp | 0.6677 | 0.6148 | 0.6825 |

### Speed and size

| Model | 448×448 tile | vs Real-ESRGAN x4plus | Params | FP32 weights |
| :--- | ---: | ---: | ---: | ---: |
| ClearRealityV1 | 65.7 ms | 24.2× faster | 2.24M | 8.6 MiB |
| **Winky V2 Fast** | 67.7 ms | 23.5× faster | 1.62M | 6.2 MiB |
| **Winky V2 Detailed** | 313.2 ms | 5.1× faster | 10.21M | 39.0 MiB |
| Real-ESRGAN x4plus | 1,593.1 ms | reference | 16.70M | 63.9 MiB |
| 4x-UltraSharp | 1,600.7 ms | same speed | 16.70M | 63.8 MiB |
| NMKD-Siax 200k | 1,601.1 ms | same speed | 16.70M | 63.8 MiB |
| HAT-L (Nomos8k) | 5,957.8 ms at 256×256 | not comparable | 40.85M | 157.6 MiB |
<!-- tables:end -->

HAT-L nearly filled the 6 GB of video memory at 448×448, so it was timed at 256×256. Its Urban100 scores were measured later, on a mirror copy of the dataset. On that copy Winky V2 Detailed scores 0.1592 LPIPS, 24.80 PSNR-Y and 0.7426 SSIM-Y, against 0.1587, 24.76 and 0.7414 in the tables.

## Blurry photos

<p>
  <a href="benchmarks/blurry-dark.png#gh-dark-mode-only"><img src="benchmarks/blurry-dark.png" width="880" alt="A clean face and two clean signs, two blurry faces, then a very blurry face and sign, upscaled 4 times by NMKD-Siax, 4x-UltraSharp, HAT-L and Winky V2 Detailed, next to the original. Winky V2 Detailed is the closest to the original."></a>
  <a href="benchmarks/blurry-light.png#gh-light-mode-only"><img src="benchmarks/blurry-light.png" width="880" alt="A clean face and two clean signs, two blurry faces, then a very blurry face and sign, upscaled 4 times by NMKD-Siax, 4x-UltraSharp, HAT-L and Winky V2 Detailed, next to the original. Winky V2 Detailed is the closest to the original."></a>
</p>

We blurred 80 photos (40 with text, 40 skin close-ups) and upscaled them with every model. **Winky V2 Detailed has the lowest visual error in 77 of 80.** The examples above are hand-picked; the table covers all 80 at the "Blurry" level.

<!-- blur:start -->
| LPIPS (lower is better) | 40 skin | 40 text | All 80 |
| :--- | ---: | ---: | ---: |
| **Winky V2 Detailed** | **0.178** | **0.199** | **0.188** |
| **Winky V2 Fast** | 0.215 | 0.257 | 0.236 |
| HAT-L (Nomos8k) | 0.260 | 0.237 | 0.249 |
| 4x-UltraSharp | 0.264 | 0.258 | 0.261 |
| Real-ESRGAN x4plus | 0.313 | 0.252 | 0.283 |
| ClearRealityV1 | 0.301 | 0.342 | 0.322 |
| NMKD-Siax 200k | 0.479 | 0.613 | 0.546 |
<!-- blur:end -->

- **Setup:** 640×640 photo, shrunk to 160×160, then blurred (Gaussian, 1 px for "Blurry", 2 px for "Very blurry", none for "Not blurred").
- **Photos:** from our held-out split, never used in training.
- **Fairness:** Winky V2 was trained to undo this kind of blur. Not every model here was, and NMKD-Siax 200k leaves most of it in.

Raw numbers: [`benchmarks/blur_test.json`](benchmarks/blur_test.json). Photo sources, from PD12M:

- Pub sign: [7c5cabd0](https://pd12m.s3.us-west-2.amazonaws.com/images/dd383de4-8509-552c-b269-c1bfb4770030.jpeg) (CC0 1.0)
- Very blurry face: [096f66ff](https://pd12m.s3.us-west-2.amazonaws.com/images/566d78d7-1437-5c2c-9232-b0b33b359422.jpeg) (CC0 1.0)
- Eyes: [ac663379](https://pd12m.s3.us-west-2.amazonaws.com/images/5ec0a682-c537-5eaa-9472-66dd539fb3c4.jpeg) (public domain)
- Smiling eye: [9babdcd1](https://pd12m.s3.us-west-2.amazonaws.com/images/3ac6ff1b-241f-509b-a818-e42dac368e28.jpeg) (CC0 1.0)
- French sign: [f50d8798](https://pd12m.s3.us-west-2.amazonaws.com/images/2cf63b30-bfe1-5053-8a80-0eae8595c8cb.jpeg) (CC0 1.0)
- Trail sign with numbers: [233b925a](https://pd12m.s3.us-west-2.amazonaws.com/images/11d85ebc-4593-5262-829d-3fb6fe5fb7fb.jpeg) (CC0 1.0)

## Real camera photos

The tests above shrink clean photos, which is the easier case. On photos where both versions come from a real camera, the lead disappears: the three models are close on RealSR, and **Real-ESRGAN x4plus wins on DRealSR**.

| LPIPS (lower is better) | RealSR | DRealSR |
| :--- | ---: | ---: |
| Real-ESRGAN x4plus | 0.273 | **0.286** |
| **Winky V2 Fast** | **0.271** | 0.306 |
| **Winky V2 Detailed** | 0.275 | 0.320 |

193 photos in total. On soft or slightly noisy photos, Winky V2 can add grain to smooth surfaces. In PSNR-Y, both Winky V2 models stay ahead of x4plus on both sets.

## Our 18-photo test set

This is our own set, measured in a separate session, so times differ slightly from the ones above.

| Model | LPIPS (lower is better) | 448×448 tile |
| :--- | ---: | ---: |
| 4xNomos2_hq_mosr | **0.122** | 521 ms |
| **Winky V2 Detailed** | 0.124 | 295 ms |
| 4xNomosWebPhoto_RealPLKSR | 0.145 | 1,121 ms |
| **Winky V2 Fast** | 0.152 | 67 ms |
| HAT-L | 0.152 | not measured |
| 4xNomosUni_span | 0.183 | **66 ms** |
| Winky V1 Detailed | 0.183 | 384 ms |
| Winky V1 Fast | 0.240 | 68 ms |

## Other known limits

- Very small text (letters under about 6 px tall in the input) can come out with the wrong letters.
- Dense repeating patterns can look wavy, mostly with Fast.

## How it was measured

- **Hardware:** NVIDIA GeForce GTX 1660 Ti (6 GB), PyTorch CUDA FP32, one model loaded at a time.
- **Data:** official, unmodified `image_SRF_4` pairs from Set14 (14 images), BSD100 (100) and Urban100 (100). The one exception is HAT-L on Urban100, measured on a mirror copy (see the note under the tables).
- **LPIPS** (AlexNet) measures how different the result looks from the original.
- The **ranking** uses the average LPIPS of the three datasets.
- **PSNR-Y and SSIM-Y** measure how close pixels and structure are, on luminance, with a 4 px border removed.
- **Speed** is the warm median on one 448×448 tile.

Raw numbers: [`benchmarks/results.json`](benchmarks/results.json). Charts and main tables are generated from it by [`benchmarks/make_charts.py`](benchmarks/make_charts.py).
