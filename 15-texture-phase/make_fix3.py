#!/usr/bin/env python3
"""Iteration3 textures: CC0-derivative enhancements of READY_TO_DRAG sources.
Goal from LJ screenshots: facade/yard too dark. Lift value + contrast so
materials read at night zoomed in/out, keep cold palette. 1024x1024 JPG."""
from PIL import Image, ImageEnhance, ImageOps
import os
D = os.path.join(os.path.dirname(__file__), "READY_TO_DRAG")
def make(src, dst, bright, contrast, color, tint=None, tint_amt=0.0):
    im = Image.open(os.path.join(D, src)).convert("RGB").resize((1024,1024), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=1)
    im = ImageEnhance.Brightness(im).enhance(bright)
    im = ImageEnhance.Contrast(im).enhance(contrast)
    im = ImageEnhance.Color(im).enhance(color)
    if tint: im = Image.blend(im, Image.new("RGB",(1024,1024),tint), tint_amt)
    im.save(os.path.join(D,dst), quality=92)
    print(dst, im.size)
# siding weathered blue-grey, readable in dark
make("MH_SidingHiCon_Diff_1K.jpg","MH_SidingV3_Diff_1K.jpg",1.45,1.25,0.75,(140,160,180),0.18)
# bark gnarled: deeper contrast, cold rim lift
make("MH_Bark_Diff_1K.jpg","MH_BarkV3_Diff_1K.jpg",1.35,1.45,0.8,(110,125,145),0.12)
# shingles blue-grey slate lift
make("MH_Shingles_Diff_1K.jpg","MH_ShinglesV3_Diff_1K.jpg",1.4,1.3,0.85,(120,140,165),0.15)
# lawn dead patchy brown-olive, no black crush
make("MH_LawnGrassV2_Diff_1K.jpg","MH_LawnV3_Diff_1K.jpg",1.3,1.15,1.05,(150,135,90),0.12)
# sign wood pale weathered backing (text faces already exist)
make("MH_TrimWood_Diff_1K.jpg","MH_SignWoodV3_Diff_1K.jpg",1.5,1.2,0.7,(175,165,140),0.2)
# teeth grey-blue splinter lift
make("MH_ToothWoodHi_Diff_1K.jpg","MH_ToothV3_Diff_1K.jpg",1.45,1.3,0.9,(150,175,195),0.22)
