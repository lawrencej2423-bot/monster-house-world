#!/usr/bin/env python3
"""70% likeness push textures (LJ order 2026-12-19) — Texture Manager.

All derivatives of CC0 library sources already in textures/ (ambientCG
WoodSiding001 / Planks039, Poly Haven rough_wood) or fully procedural
(door glow). CC0 1.0, no attribution owed. Outputs 1024px validator-safe
diffuse JPGs into textures/<set>/; stage_textures.py copies to READY_TO_DRAG.
"""
import math, os, random
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "textures")
random.seed(70)

def save(im, folder, name):
    d = os.path.join(TEX, folder); os.makedirs(d, exist_ok=True)
    p = os.path.join(d, name); im.convert("RGB").save(p, "JPEG", quality=92)
    print(p, im.size, os.path.getsize(p))

def load(rel, size=(1024, 1024)):
    return Image.open(os.path.join(TEX, rel)).convert("RGB").resize(size, Image.LANCZOS)

# 1) Hi-contrast siding: autocontrast + gamma lift + unsharp so plank
#    shadow lines and grain survive cold backlit facade lighting.
s = load("siding/WoodSiding001_2K-JPG_Color.jpg")
# luminance-only curve (per-channel autocontrast shifts hue purple - seen+rejected)
y, cb, cr = s.convert("YCbCr").split()
y = ImageOps.autocontrast(y, cutoff=1)
y = y.point(lambda v: int(255 * min(1.0, (v / 255) ** 0.78 * 1.12)))
s = Image.merge("YCbCr", (y, cb, cr)).convert("RGB")
s = ImageEnhance.Color(s).enhance(0.72)          # weathered grey-brown, less hue noise
s = ImageEnhance.Contrast(s).enhance(1.12)
s = s.filter(ImageFilter.UnsharpMask(radius=2, percent=130, threshold=2))
save(s, "siding-hicon", "siding_hicon_diff_1k.jpg")

# 2) Tooth wood: rough_wood rotated vertical grain, tinted lighter
#    grey-blue (#A8BECB family), dark splinter cracks. Never white.
t = load("trim-wood/rough_wood_diff_2k.jpg")  # source grain already vertical-ish
t = ImageOps.grayscale(t).convert("RGB")
t = ImageOps.colorize(ImageOps.grayscale(t), black=(38, 52, 62), white=(196, 214, 224),
                      mid=(122, 148, 164))
t = ImageEnhance.Contrast(t).enhance(1.25)
d = ImageDraw.Draw(t)
for _ in range(34):  # sparse soft splinter cracks (90 hard lines read as rain - rejected)
    x = random.randrange(1024); y = random.randrange(1024); ln = random.randrange(50, 260)
    d.line([(x, y), (x + random.randrange(-20, 21), y + ln)], fill=(52, 68, 78), width=1)
t = t.filter(ImageFilter.GaussianBlur(0.6))
save(t, "tooth-wood-hi", "tooth_wood_hi_diff_1k.jpg")

# 3) Sign faces: pale weathered plank board + baked near-black bold text
#    filling the face, distressed. Board geometry unchanged in-scene.
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def sign(lines, folder, name):
    bg = load("porch-planks/Planks039_2K-JPG_Color.jpg", (1024, 1024))
    bg = ImageOps.autocontrast(bg, cutoff=1)
    bg = ImageEnhance.Brightness(bg).enhance(1.55)
    bg = ImageEnhance.Color(bg).enhance(0.55)  # pale grey-tan board
    d = ImageDraw.Draw(bg)
    # dark painted border frame
    d.rectangle([18, 18, 1005, 1005], outline=(24, 20, 16), width=26)
    # fit each line to ~88% width
    y = 512 - (len(lines) * 300) // 2
    for line in lines:
        size = 400
        while size > 40:
            f = ImageFont.truetype(FONT, size)
            if d.textlength(line, font=f) <= 880:
                break
            size -= 10
        w = d.textlength(line, font=f)
        d.text(((1024 - w) / 2, y), line, font=f, fill=(18, 15, 12))
        y += 300
    # distress: knock out speckles back to board-ish tones
    px = bg.load()
    for _ in range(26000):
        x, yy = random.randrange(1024), random.randrange(1024)
        r, g, b = px[x, yy]
        if r < 70:  # only eat into paint
            v = random.randrange(120, 190)
            px[x, yy] = (v, v - 8, v - 26)
    save(bg, folder, name)

sign(["KEEP", "AWAY"], "sign-keepaway", "sign_keepaway_diff_1k.jpg")
sign(["BEWARE"], "sign-beware", "sign_beware_diff_1k.jpg")

# 4) Door glow: warm radial gradient, bright core -> dark amber edge.
g = Image.new("RGB", (1024, 1024))
px = g.load()
core, mid, edge = (255, 214, 120), (255, 160, 60), (96, 44, 14)
for yy in range(1024):
    for x in range(1024):
        r = min(1.0, math.hypot(x - 512, yy - 460) / 640)
        if r < 0.45:
            k = r / 0.45; c = tuple(int(core[i] + (mid[i] - core[i]) * k) for i in range(3))
        else:
            k = (r - 0.45) / 0.55; c = tuple(int(mid[i] + (edge[i] - mid[i]) * k) for i in range(3))
        px[x, yy] = c
save(g.filter(ImageFilter.GaussianBlur(6)), "door-glow", "door_glow_diff_1k.jpg")
print("done")
