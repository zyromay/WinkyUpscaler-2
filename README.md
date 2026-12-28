# WinkyUpscaler 2

**WinkyUpscaler 2 takes the overall lead on the classic 4× benchmarks, up to 23× faster.**

Fast, faithful 4× image super-resolution models trained from scratch for [Winky](https://github.com/zyromay/Winky), the free photo and video app for Windows.

**Just want to upscale a photo?** [Get Winky](#use-it-in-winky): both models are built in, no Python needed.

[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Scale](https://img.shields.io/badge/scale-4x-purple.svg)](#models)
[![Winky](https://img.shields.io/badge/app-getwinky.me-7640F3.svg)](https://getwinky.me)

<p>
  <a href="benchmarks/ranking-dark.png#gh-dark-mode-only"><img src="benchmarks/ranking-dark.png" width="880" alt="Overall ranking. Winky V2 Detailed is first for quality and 5 times faster than Real-ESRGAN x4plus. NMKD-Siax 200k is second, HAT-L third, and Winky V2 Fast fourth and 23 times faster."></a>
  <a href="benchmarks/ranking-light.png#gh-light-mode-only"><img src="benchmarks/ranking-light.png" width="880" alt="Overall ranking. Winky V2 Detailed is first for quality and 5 times faster than Real-ESRGAN x4plus. NMKD-Siax 200k is second, HAT-L third, and Winky V2 Fast fourth and 23 times faster."></a>
</p>

<p>
  <a href="benchmarks/blurry-dark.png#gh-dark-mode-only"><img src="benchmarks/blurry-dark.png" width="880" alt="A clean face and two clean signs, two blurry faces, then a very blurry face and sign, upscaled 4 times by NMKD-Siax, 4x-UltraSharp, HAT-L and Winky V2 Detailed, next to the original. Winky V2 Detailed is the closest to the original."></a>
  <a href="benchmarks/blurry-light.png#gh-light-mode-only"><img src="benchmarks/blurry-light.png" width="880" alt="A clean face and two clean signs, two blurry faces, then a very blurry face and sign, upscaled 4 times by NMKD-Siax, 4x-UltraSharp, HAT-L and Winky V2 Detailed, next to the original. Winky V2 Detailed is the closest to the original."></a>
</p>

The benchmarks in the ranking shrink clean photos. On real camera photos the lead disappears, and Real-ESRGAN x4plus wins on DRealSR: see [all results and limits](BENCHMARKS.md).

## Use it in Winky

<p align="center">
  <a href="https://github.com/zyromay/Winky#gh-dark-mode-only"><img src="assets/winky-banner-night.webp" alt="Winky: free photo and video tools for Windows" width="880"></a>
  <a href="https://github.com/zyromay/Winky#gh-light-mode-only"><img src="assets/winky-banner.webp" alt="Winky: free photo and video tools for Windows" width="880"></a>
</p>

Winky is the free, open source Windows app these models were made for. Press <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>Space</kbd>, drop a photo and choose **Upscale**. It runs on your PC, with no account and no watermark.

| Tool | What it does |
| --- | --- |
| **Upscale** | ×2 or ×4 with WinkyUpscaler 2, Fast or Detailed, on the GPU or the CPU |
| **Remove background** | Transparent PNG, or an editable mask in Photoshop |
| **Compress** | Smaller photos and videos, with a size estimate before you save |
| **Convert** | Photos and videos to other formats and sizes |
| **Download from link** | MP4 video or MP3 audio |

<p align="center">
  <a href="https://getwinky.me/download/winky"><img src="assets/winky-download.png" alt="Download Winky for Windows" width="320"></a>
</p>

<p align="center">
  <a href="https://github.com/zyromay/Winky">Winky on GitHub</a> · <a href="https://getwinky.me">getwinky.me</a>
</p>

## Highlights

- **Custom dual-scale architecture (`WinkyNet`)** built for speed on consumer GPUs (including GPUs without Tensor Cores) and x64 CPUs.
- **First in 7 of 9 classic tests** (LPIPS, PSNR-Y and SSIM-Y on `Set14`, `BSD100`, `Urban100`). `NMKD-Siax 200k` wins the other two, both on `Urban100`. Detailed runs **5.1× faster** than ESRGAN-class models such as `Real-ESRGAN x4plus`, `4x-UltraSharp` and `NMKD-Siax 200k`.
- **`Winky V2 Fast` is only `1.62M` parameters** (`3.1 MiB` FP16 ONNX, `67.7 ms`) and scores better than `ClearRealityV1` and `Real-ESRGAN x4plus` in all nine tests.
- **Clean, auditable data:** `77,928` lossless `640×640` crops (`65,928` from **PD12M** CC0 / Public Domain Mark + `12,000` synthetic text crops with ~280 OFL fonts). Zero AI-generated training images.
- **Two-stage training with fine `×2 → ×2` tail:** strong blur recovery, crisp typography, natural skin/eyes/hair, and preserved bokeh.

## Models

| Model | Params | Fused FP32 safetensors | Dynamic FP32 ONNX | App FP16 ONNX | GPU `448×448` warm (GTX 1660 Ti) |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Winky V2 Detailed** (`g192fine`) | **10.21M** | `38.97 MiB` | `39.01 MiB` | `19.63 MiB` | **313.2 ms** |
| **Winky V2 Fast** (`f128x7fine`) | **1.62M** | `6.17 MiB` | `6.19 MiB` | `3.14 MiB` | **67.7 ms** |

The FP32 weights are in [`weights/`](weights/) with SHA-256 checksums in [`weights/SHA256SUMS.txt`](weights/SHA256SUMS.txt).
The ONNX exports use **dynamic shapes** (`[B, 3, H, W] -> [B, 3, 4H, 4W]`, even `H` and `W`, RGB float32 `[0..1]`, no baked border crop). The FP16 files ship inside the [Winky app](https://github.com/zyromay/Winky).

## Quick Start

```sh
pip install -r requirements.txt
python upscale.py photo.jpg                # Detailed, saves photo-x4.png
python upscale.py photo.jpg --model fast   # Fast
```

It uses the GPU when PyTorch finds one, and works in tiles, so large photos fit in video memory. On Windows, install PyTorch with CUDA from [pytorch.org](https://pytorch.org/get-started/locally/) to use the GPU.

### From Python

```python
import torch
from safetensors.torch import load_file
from winkynet import WinkyNet

# Detailed (10.21M)
net = WinkyNet(dim=192, blocks=20, detail=64, fine=(32, 16)).fuse()
net.load_state_dict(load_file("weights/WinkyUpscaler2-Detailed_x4.safetensors"), strict=True)
net.eval()

# Fast (1.62M)
fast = WinkyNet(dim=128, blocks=7, detail=32, pre=0, post=1, fine=(16, 8)).fuse()
fast.load_state_dict(load_file("weights/WinkyUpscaler2-Fast_x4.safetensors"), strict=True)
fast.eval()

with torch.inference_mode():
    x = torch.rand(1, 3, 256, 256)  # RGB float32 in [0, 1]
    y = net(x).clamp(0, 1)          # -> (1, 3, 1024, 1024)
```

## Documentation

- [`ARCHITECTURE.md`](ARCHITECTURE.md) — Full `WinkyNet` design, `RepConv3`, hardware traps avoided, and 2-stage training recipe.
- [`DATASET.md`](DATASET.md) — Exact audited dataset counts (`77,928` crops), license breakdown, filtering rules, and LR-space degradation pipeline.
- [`BENCHMARKS.md`](BENCHMARKS.md) — Charts, full tables, real camera photos and known limits.

## Transparency & License

- **Code & Weights:** **Apache-2.0** (see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE)). Attribution appreciated: *WinkyUpscaler 2 by Luca Castelli / [getwinky.me](https://getwinky.me)*.
- **Training-only networks:** Stage 2 used **DINOv2** (Apache-2.0) and standard **VGG/DISTS** perceptual losses strictly during training; none ship inside the exported weights.
- **Data:** PD12M (CC0 1.0: `50,339` crops · Public Domain Mark 1.0: `15,589` crops) + OFL-1.1 synthetic text (`12,000` crops). See [`DATASET.md`](DATASET.md) for portrait-rights notes.
