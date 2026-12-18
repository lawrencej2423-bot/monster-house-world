#!/usr/bin/env python3
"""Derive MH_LawnGrassV2 from Poly Haven withered_grass (CC0).

Fixes the 2026-12-17 lawn read (LJ 2026-12-18: flat near-black, streaked):
- breaks the directional blade streaking by blending 0/90/180/270-degree
  rotations under a low-frequency patch mask (patchy, not combed);
- grades pale sun-bleached tan toward dead olive-brown and lifts shadows,
  so the material can run at WHITE tint under cold moonlight instead of
  the old 0.4x grey tint that crushed it to near-black;
- adds large-scale brown/green patch variation so the yard reads as a
  neglected dead lawn at distance, not a uniform slab.
Deterministic (fixed seed). Output: textures/lawn-grass-v2/.
"""
import os
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "textures", "lawn-grass", "withered_grass_diff_1k.jpg")
NSRC = os.path.join(HERE, "textures", "lawn-grass", "withered_grass_nor_gl_1k.jpg")
OUT = os.path.join(HERE, "textures", "lawn-grass-v2")


def patch_mask(size, cells, rng):
    small = rng.random((cells, cells)).astype(np.float32)
    small = np.block([[small, small[:, ::-1]], [small[::-1], small[::-1, ::-1]]])
    im = Image.fromarray((small * 255).astype(np.uint8)).resize(
        (size, size), Image.BICUBIC).filter(ImageFilter.GaussianBlur(size / cells / 2))
    a = np.asarray(im, dtype=np.float32) / 255.0
    return (a - a.min()) / max(a.max() - a.min(), 1e-6)


def main():
    rng = np.random.default_rng(20261218)
    base = Image.open(SRC).convert("RGB")
    size = base.size[0]
    rots = [np.asarray(base.rotate(a), dtype=np.float32) for a in (0, 90, 180, 270)]
    masks = [patch_mask(size, c, rng) for c in (5, 7, 6, 8)]
    w = np.stack(masks) ** 2
    w /= w.sum(axis=0, keepdims=True)
    img = sum(rots[i] * w[i][..., None] for i in range(4))
    # Large-scale dead-lawn patches: brown <-> olive-green.
    patch = patch_mask(size, 4, rng)[..., None]
    brown = np.array([1.06, 0.92, 0.68], dtype=np.float32)
    olive = np.array([0.82, 1.02, 0.62], dtype=np.float32)
    img *= brown * (1 - patch) + olive * patch
    # Lift shadows, soften contrast so moonlight doesn't crush it black.
    img = 255.0 * (img / 255.0) ** 0.82
    img = img * 0.92 + 14
    img = np.clip(img, 0, 255).astype(np.uint8)
    os.makedirs(OUT, exist_ok=True)
    Image.fromarray(img).save(os.path.join(OUT, "lawn_dead_patchy_diff_1k.jpg"),
                              "JPEG", quality=92)
    # Normal: reuse source, blurred slightly to cut blade-streak sparkle.
    Image.open(NSRC).convert("RGB").filter(ImageFilter.GaussianBlur(0.6)).save(
        os.path.join(OUT, "lawn_dead_patchy_nor_gl_1k.jpg"), "JPEG", quality=92)
    print("mean RGB", tuple(round(float(img[..., i].mean())) for i in range(3)))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
