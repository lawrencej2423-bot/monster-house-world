#!/usr/bin/env python3
"""Texture Manager staging script — Monster House.

Copies the exact diffuse + NormalGL files the desktop session needs into
15-texture-phase/READY_TO_DRAG/ as ONE flat folder, resized to max 1024px
(Highrise Project Validator limit), named by material so Object Picker
search finds them instantly. Zero hunting, zero deciding on the box:

    git pull
    python stage_textures.py        # refresh READY_TO_DRAG (optional;
                                    # staged 1K files are committed)
    copy READY_TO_DRAG\\*.jpg  ->  Unity project Assets\\Textures\\
    Unity: Assets -> Refresh, set import settings per TEXTURE_LIBRARY.md,
    create/assign materials via GUI / Object Picker only.

Run from anywhere; paths resolve relative to this file. Requires Pillow
for resizing; without it, originals are copied unchanged and flagged.
Free CC0 sources only — see TEXTURE_LIBRARY.md for source/license per set.
"""
import glob
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "textures")
OUT = os.path.join(HERE, "READY_TO_DRAG")
MAX_DIM = 1024

# material -> (diffuse source, normal source); paths relative to textures/
# Glob patterns allowed for sets a parallel crew may stage later.
SETS = {
    "MH_Siding": (
        "siding/WoodSiding001_2K-JPG_Color.jpg",
        "siding/WoodSiding001_2K-JPG_NormalGL.jpg",
    ),
    "MH_Shingles": (
        "roof-shingles/roof_slates_02_diff_2k.jpg",
        "roof-shingles/roof_slates_02_nor_gl_2k.jpg",
    ),
    "MH_PorchWood": (
        "porch-planks/Planks039_2K-JPG_Color.jpg",
        "porch-planks/Planks039_2K-JPG_NormalGL.jpg",
    ),
    "MH_TrimWood": (
        "trim-wood/rough_wood_diff_2k.jpg",
        "trim-wood/rough_wood_nor_gl_2k.jpg",
    ),
    # Not downloaded yet as of 2026-12-17 — staged automatically once the
    # files land in these folders (ambientCG Bricks073C / Poly Haven
    # tree_bark_03, CC0, 1K diffuse + NormalGL).
    "MH_BrickChimney": (
        "chimney-brick/*[Cc]olor*.jpg",
        "chimney-brick/*[Nn]ormalGL*.jpg",
    ),
    "MH_Bark": (
        "tree-bark/*diff*.jpg",
        "tree-bark/*nor_gl*.jpg",
    ),
    # Lawn-first order 2026-12-17 (Poly Haven CC0, 1K diffuse + NormalGL).
    "MH_LawnGrass": (
        "lawn-grass/withered_grass_diff_1k.jpg",
        "lawn-grass/withered_grass_nor_gl_1k.jpg",
    ),
    # V2 2026-12-18: patchy dead-lawn derivative (make_lawn_v2.py) —
    # replaces MH_LawnGrass in-scene; old set kept for rollback.
    "MH_LawnGrassV2": (
        "lawn-grass-v2/lawn_dead_patchy_diff_1k.jpg",
        "lawn-grass-v2/lawn_dead_patchy_nor_gl_1k.jpg",
    ),
    "MH_Walkway": (
        "walkway/concrete_floor_damaged_01_diff_1k.jpg",
        "walkway/concrete_floor_damaged_01_nor_gl_1k.jpg",
    ),
    # V2 2026-12-18: pale-concrete derivative (make_walkway_v2.py) —
    # value separation from lawn in house shadow; old set kept.
    "MH_WalkwayV2": (
        "walkway-v2/concrete_pale_diff_1k.jpg",
        "walkway-v2/concrete_pale_nor_gl_1k.jpg",
    ),
    # 70% likeness push 2026-12-19 (make_70_push.py): diffuse-only sets,
    # normals REUSED from library (MH_Siding/MH_TrimWood/MH_PorchWood).
    "MH_SidingHiCon": ("siding-hicon/siding_hicon_diff_1k.jpg", None),
    "MH_ToothWoodHi": ("tooth-wood-hi/tooth_wood_hi_diff_1k.jpg", None),
    "MH_SignKeepAway": ("sign-keepaway/sign_keepaway_diff_1k.jpg", None),
    "MH_SignBeware": ("sign-beware/sign_beware_diff_1k.jpg", None),
    "MH_DoorGlowTex": ("door-glow/door_glow_diff_1k.jpg", None),
}
# Fallback globs if primary pattern misses (diffuse/normal naming varies).
FALLBACKS = {
    "MH_BrickChimney": ("chimney-brick/*diff*.jpg", "chimney-brick/*nor*.jpg"),
    "MH_Bark": ("tree-bark/*[Cc]olor*.jpg", "tree-bark/*[Nn]ormal*.jpg"),
}


def resolve(pattern):
    path = os.path.join(TEX, pattern)
    if any(c in pattern for c in "*?["):
        hits = sorted(glob.glob(path))
        return hits[0] if hits else None
    return path if os.path.isfile(path) else None


def stage(src, dst):
    """Resize to <=MAX_DIM if Pillow exists; else copy. Returns note."""
    try:
        from PIL import Image
    except ImportError:
        shutil.copy2(src, dst)
        return "copied UNRESIZED (no Pillow) — validator Fix button will shrink"
    with Image.open(src) as im:
        orig = im.size
        im = im.convert("RGB")
        if max(im.size) > MAX_DIM:
            im.thumbnail((MAX_DIM, MAX_DIM), Image.LANCZOS)
        im.save(dst, "JPEG", quality=90)
        return f"{orig[0]}x{orig[1]} -> {im.size[0]}x{im.size[1]}"


def main():
    os.makedirs(OUT, exist_ok=True)
    lines, missing = [], []
    for material, (diff_pat, norm_pat) in SETS.items():
        for kind, pat in (("Diff", diff_pat), ("NormalGL", norm_pat)):
            if pat is None:
                continue  # diffuse-only set; normal reused from library
            src = resolve(pat)
            if src is None and material in FALLBACKS:
                src = resolve(FALLBACKS[material][0 if kind == "Diff" else 1])
            dst_name = f"{material}_{kind}_1K.jpg"
            if src is None:
                missing.append(f"{material} {kind}: no file matching textures/{pat}")
                lines.append(f"MISSING  {dst_name}  (expected textures/{pat})")
                continue
            note = stage(src, os.path.join(OUT, dst_name))
            rel = os.path.relpath(src, HERE)
            lines.append(f"READY    {dst_name}  <- {rel}  [{note}]")
    manifest = os.path.join(OUT, "MANIFEST.txt")
    with open(manifest, "w", encoding="utf-8") as fh:
        fh.write("Monster House READY_TO_DRAG manifest\n")
        fh.write("Copy every .jpg here into Unity Assets/Textures/, then follow\n")
        fh.write("TEXTURE_LIBRARY.md (import settings + drag-and-drop order).\n\n")
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    if missing:
        print("\nMissing sets (download CC0 1K diffuse+NormalGL into the "
              "folder named above, re-run this script):")
        for m in missing:
            print(" -", m)
    print(f"\nManifest: {manifest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
