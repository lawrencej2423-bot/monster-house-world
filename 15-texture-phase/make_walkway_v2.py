#!/usr/bin/env python3
"""Derive MH_WalkwayV2 from Poly Haven concrete_floor_damaged_01 (CC0).

Fixes the walkway value-separation failure (LJ 2026-12-18 yard shot):
the V1 diffuse mean RGB (79,67,53) is dark warm concrete; in the house's
moon shadow with near-zero ambient it renders the same near-black as the
lawn, so the path disappears. The film walkway is cracked PALE concrete,
lighter than the dead lawn. This bake gamma-lifts the diffuse toward pale
grey and desaturates the warm stain, keeping cracks/chips, so the
material can run white tint + a modest emission lift (see
LAWN_V3_2026-12-18.md) and separate from the lawn by value and hue.
Deterministic, no randomness. Output: textures/walkway-v2/.
"""
import os
import shutil

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "textures", "walkway",
                   "concrete_floor_damaged_01_diff_1k.jpg")
NSRC = os.path.join(HERE, "textures", "walkway",
                    "concrete_floor_damaged_01_nor_gl_1k.jpg")
OUT = os.path.join(HERE, "textures", "walkway-v2")


def main():
    os.makedirs(OUT, exist_ok=True)
    im = Image.open(SRC).convert("RGB")
    a = np.asarray(im, dtype=np.float32) / 255.0
    # Gamma lift: mean 79 -> ~134, cracks stay darker than slabs.
    a = np.power(a, 0.55)
    # Desaturate 55% toward luminance: warm brown stain -> pale grey.
    lum = (0.2126 * a[..., 0] + 0.7152 * a[..., 1]
           + 0.0722 * a[..., 2])[..., None]
    a = lum + (a - lum) * 0.45
    # Slight cool shift so it separates from the warm olive lawn at night.
    a *= np.array([0.97, 1.0, 1.05], dtype=np.float32)
    a = np.clip(a, 0.0, 1.0)
    out = Image.fromarray((a * 255).astype(np.uint8))
    dst = os.path.join(OUT, "concrete_pale_diff_1k.jpg")
    out.save(dst, "JPEG", quality=92)
    shutil.copy2(NSRC, os.path.join(OUT, "concrete_pale_nor_gl_1k.jpg"))
    px = np.asarray(out, dtype=np.float32).reshape(-1, 3)
    print("wrote", dst, out.size,
          "mean RGB", [round(float(px[:, i].mean())) for i in range(3)])


if __name__ == "__main__":
    main()
