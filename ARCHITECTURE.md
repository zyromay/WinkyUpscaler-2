# WinkyUpscaler 2 — Architecture (`WinkyNet`)

`WinkyNet` is a custom **dual-scale convolutional neural network** designed from scratch for fast, faithful **4× image super-resolution** on consumer GPUs (including older GPUs without Tensor Cores) and modern CPUs.

## Why Dual-Scale?

Standard flat SR networks run every convolution at full low-res size `(H, W)`, which is expensive in FLOPs and memory bandwidth. `WinkyNet` splits the work:

1. **Full-resolution detail branch (`detail` channels):** stays at `(H, W)` to preserve crisp edges, typography, eyelashes, and fine textures.
2. **Half-resolution context trunk (`dim` channels):** operates at `(H/2, W/2)` — **4× cheaper per channel** — to give a large receptive field for faces, JPEG blocking, and defocus/motion blur.

## Model Configurations

| Variant | Config | `dim` | `blocks` | `detail` | `pre` / `post` | Fine tail | Params | FP16 ONNX | FP32 safetensors |
| --- | --- | ---: | ---: | ---: | :---: | :---: | ---: | ---: | ---: |
| **Detailed** | `g192fine` | 192 | 20 | 64 | 1 / 2 | `(32, 16)` | **10.21M** | 19.63 MiB | 38.97 MiB |
| **Fast** | `f128x7fine` | 128 | 7 | 32 | 0 / 1 | `(16, 8)` | **1.62M** | 3.14 MiB | 6.17 MiB |

## Key Design Decisions (Measured, Not Guessed)

1. **Only fast native ops:** `3×3` conv, `1×1` conv, `7×7` depthwise conv, `ReLU`, `Sigmoid`, `PixelShuffle`. No dilated convs, no `5×5` dense convs, no global statistics (`SE`, `InstanceNorm`) that would cause tile seams.
2. **`ReLU` instead of `SiLU`:** with small signals and gating, `SiLU` stayed nearly linear in early training (matching a bilinear filter after 3,000 steps). Switching to `ReLU`, centering/scaling input as `(x - 0.45) * 4.0`, and initializing residual projections at `0.3×` fixed this immediately.
3. **Two separate `1×1` convs for gating (no `Split`):** DirectML graph fusion produces numerical errors (up to 24/255) on `Split -> Sigmoid -> Mul -> Conv`. Separate `value` and `gate` convolutions completely avoid this bug.
4. **`RepConv3` reparameterization:** during training, each `3×3` block is `3×3 + (1×1 -> 3×3 expanded) + 1×1`. At export (`fuse()`), linear branches are folded into a single equivalent `3×3` convolution with zero runtime overhead.
5. **Progressive `×2 → ×2` fine tail:** replacing a single `×4` `PixelShuffle` with two `×2` upsampling stages plus a final `3×3` conv (ICNR-initialized) drastically reduces `4×4` periodic grid artifacts.
6. **Fixed `3×3` conv bilinear residual skip:** ONNX `Resize` at FP16 on Vulkan/ncnn introduces coordinate drift above 1024 px. Implementing the bilinear skip as a fixed `3×3` depthwise conv + `PixelShuffle(4)` makes the export numerically clean across backends.

## Fused Inference Convention

When loading the fused `.safetensors` weights:
- Input: RGB float32 tensor in `[0.0, 1.0]`, shape `[B, 3, H, W]` (even `H` and `W` required for ONNX).
- Output: RGB float32 tensor, shape `[B, 3, 4*H, 4*W]` (clamp to `[0.0, 1.0]`).
- `gain = 4.0` is already folded into `head.weight`; only `x - 0.45` is applied at runtime.

```python
import torch
from safetensors.torch import load_file
from winkynet import WinkyNet

# Detailed
net = WinkyNet(dim=192, blocks=20, detail=64, fine=(32, 16)).fuse()
net.load_state_dict(load_file("weights/WinkyUpscaler2-Detailed_x4.safetensors"), strict=True)
net.eval()

# Fast
fast = WinkyNet(dim=128, blocks=7, detail=32, pre=0, post=1, fine=(16, 8)).fuse()
fast.load_state_dict(load_file("weights/WinkyUpscaler2-Fast_x4.safetensors"), strict=True)
fast.eval()
```

## Two-Stage Training Recipe

- **Hardware:** Google Colab L4 (`BF16` autocast).
- **Stage 1 (fidelity):**
  - Detailed: 260,000 steps (Charbonnier + spectral loss + intermediate `×2` loss), restarted from an early healthy checkpoint after a first run diverged.
  - Fast: 240,000 steps, distilled from Stage-1 Detailed.
- **Stage 2 (perceptual + anti-grid):**
  - Paired **UNet discriminator** (pixel-wise RpGAN comparing real vs fake at the same coordinates, fed both the image and 16× high-pass residuals, with R1/R2-style regularization).
  - Additional losses: LDL, anti-grid loss, VGG/DISTS (training-only), and **DINOv2 feature guidance** (Apache-2.0, training-only).
  - Realism/GAN loss is **disabled on synthetic text** and lowered to `0.35` on real text so the model recovers real letters instead of hallucinating glyphs.
  - Detailed Stage 2 was not a single run: it ended with four rounds in a row (8,000, 6,000, 10,000 and 7,500 steps). From the second one on, each round kept the discriminator already trained by the previous one.
  - Fast Stage 2 (20,000 steps) is distilled from the final Stage-2 Detailed teacher (`0.5` imitation weight).
- **Guardrails:** automatic gradient spike capping (`3×` running norm), step skipping (`>10×`), and rollback on divergence.

## Engineering Traps Documented

- **Grid/checkerboard artifacts in Stage 2:** caused by both a weak ("blind") discriminator and a single-step `4×4` `PixelShuffle` tail. Fixed by pairing high-pass residuals + RpGAN + progressive `×2 → ×2` tail.
- **Blur vanishing on downscale:** degradations must be computed in **LR pixel space**, otherwise realistic blur is erased during `4×` downsampling.
- **DirectML FP16 on older NVIDIA GPUs (e.g., GTX 1660 Ti):** DirectML does not leverage `half2` vectorization on Turing GTX cards, making FP16 slower than FP32. Custom **DirectX 12 FP16** compute shaders in Winky unlock ~2× throughput and much lower VRAM.
