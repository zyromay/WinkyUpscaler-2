"""Upscale an image 4x with WinkyUpscaler 2.

usage: python upscale.py photo.jpg [output.png] [--model detailed|fast] [--device cuda|cpu]
"""
import argparse
from pathlib import Path

import numpy as np
import torch
from PIL import Image, ImageOps
from safetensors.torch import load_file

from winkynet import WinkyNet

MODELS = {
    "detailed": ("WinkyUpscaler2-Detailed_x4.safetensors", dict(dim=192, blocks=20, detail=64, fine=(32, 16))),
    "fast": ("WinkyUpscaler2-Fast_x4.safetensors", dict(dim=128, blocks=7, detail=32, pre=0, post=1, fine=(16, 8))),
}


def load(name: str, device: str) -> WinkyNet:
    file, config = MODELS[name]
    net = WinkyNet(**config).fuse()
    net.load_state_dict(load_file(Path(__file__).parent / "weights" / file), strict=True)
    return net.eval().to(device)


@torch.inference_mode()
def upscale(net: WinkyNet, image: np.ndarray, device: str, tile: int = 384, pad: int = 32) -> np.ndarray:
    """RGB uint8 (H, W, 3) -> (4H, 4W, 3). Works in tiles; `pad` pixels of context around each one are thrown away."""
    h, w = image.shape[:2]
    out = np.empty((h * 4, w * 4, 3), np.uint8)
    for y in range(0, h, tile):
        for x in range(0, w, tile):
            y0, x0, y1, x1 = max(y - pad, 0), max(x - pad, 0), min(y + tile, h), min(x + tile, w)
            part = torch.from_numpy(image[y0:min(y1 + pad, h), x0:min(x1 + pad, w)].copy()).to(device)
            sr = net(part.permute(2, 0, 1)[None].float() / 255)[0].clamp(0, 1)
            sr = sr[:, (y - y0) * 4:(y1 - y0) * 4, (x - x0) * 4:(x1 - x0) * 4]
            out[y * 4:y1 * 4, x * 4:x1 * 4] = (sr * 255).round().byte().permute(1, 2, 0).cpu().numpy()
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Upscale an image 4x with WinkyUpscaler 2.")
    p.add_argument("input", type=Path)
    p.add_argument("output", type=Path, nargs="?", help="default: <input>-x4.png")
    p.add_argument("--model", choices=MODELS, default="detailed")
    p.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    a = p.parse_args()
    source = np.array(ImageOps.exif_transpose(Image.open(a.input)).convert("RGB"))  # transparency is dropped
    target = a.output or a.input.with_name(a.input.stem + "-x4.png")
    Image.fromarray(upscale(load(a.model, a.device), source, a.device)).save(target)
    print(target)
