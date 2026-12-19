# Bug Department Audit — AFTER (Monster House vs film reference)
Date: 2026-12-19 13:46 PST screenshots (LJ in-app, viewed directly)
Auditor: Bug Department crew. Evidence = viewed pixels only. No readback,
count, material-ref, or crew-report credit anywhere below.

## Evidence
1. Tree close-up: `workspace/user/files/AF82B2C3-DF6C-40BE-93C4-98C7E19DA469-photo-E5CC19D5-7BBC-4AEE-9D16-DA8FF4E2DB3D.jpg`
2. Closer facade/walkway: `workspace/user/files/2D26CE0F-81E3-44AF-846F-9ADE1D49DAC7-photo-5DFE2811-E579-4D1B-9B4C-180DAEA06DA9.jpg`
3. Head-on-ish: `workspace/user/files/759A394A-CB6F-48B6-A614-9C1704938284-photo-0792E6A3-E6BE-4E9C-8172-EDEAC0C42C41.jpg`
4. Zoomed out: `workspace/user/files/06FC4B3C-6AEB-4901-A543-9DAA6619C90D-photo-A2BB1AEA-E465-4D08-AA26-11512104BBC7.jpg`
- BEFORE: `BUG_AUDIT_BEFORE_2026-12-19.md` (~42%, calibrated 42.2%).
- Target/weights: `BUG_70_TARGET_2026-12-19.md` (face 56, yard/frame 44).
- Framing note: all facade shots are steep top-down. That is the view
  scored. No true sign close-up was among the four; signs are judged
  from the wide shots, where their text must ultimately read anyway.
  Chimney and moon appear in NO shot, including zoomed-out.

## Scores — BEFORE -> AFTER -> target
| # | Line (weight) | BEFORE | AFTER | Target | Verdict | Evidence in shots |
|---|---------------|--------|-------|--------|---------|-------------------|
| 1 | Eyes (12) | 55 | **50** | 70 | PARTIAL | Both glow strongly and non-twin read improved (left 2-pane flat, right 4-pane dormer). But color is pale lemon-yellow, not orange; flat rectangles; black pupils read as cartoon dots, not angry eyes; no slant/scowl. Emission step did not restore orange in-app. |
| 2 | Brow / roofline (7) | 50 | **40** | 72 | FAIL | Shingles read in tree close-up only. In facade shots roof is dark slabs, brow band is a black strip, no scowl slope, ridge/chimney absent, branch sticks scratch across roofline. |
| 3 | Siding / wrinkles / nose (8) | 25 | **20** | 70 | FAIL | Front wall near-black in every shot. No plank grain, no wrinkle folds, no nose point identifiable. High-contrast siding does not photograph. |
| 4 | Mouth / porch / teeth (10) | 20 | **25** | 70 | FAIL | Slightly more hanging shapes than BEFORE, but teeth are dark navy/black rectangles under a porch slab. No grey-blue splinter read, mouth does not read open. |
| 5 | Door glow (5) | 10 | **5** | 70 | FAIL | No warm door glow visible anywhere. Centre doorway is a dark slit. Un-occlusion did not produce a visible glow from player angles. |
| 6 | Chimney / smoke (4) | UNVERIFIED | **UNVERIFIED** | 65 | UNVERIFIED | Not visible in any shot, including zoomed-out. Cannot score. |
| 7 | Signs (6) | 15 | **20** | 65 | FAIL | Boards are bigger, that much reads. But faces are dark green-black boards; KEEP AWAY / BEWARE text is completely unreadable. Baked pale sign faces do not photograph — orientation/material/emission must be diagnosed, not assumed. |
| 8 | Trees (9) | 55 | **45** | 70 | FAIL | Bare and framing both sides = correct basics. Close-up is damning: straight stick branches, horizontal stakes, flat-topped cylinder trunk, visible segment joints. Not gnarled, no claw silhouette. |
| 9 | Lawn (8) | 60 | **50** | 75 | PARTIAL | Olive dead-grass base reads. But patchiness photographs as black diamond holes and brown cylinders scattered on the lawn — clutter/placeholders, not dead variation. |
| 10 | Walkway (6) | 75 | **65** | 85 | PARTIAL | Pale path separation is the strongest yard read and narrowing helped. But sticks, stones and debris clutter across it; oval pad still odd; cracks/joints do not read as cracks. |
| 11 | Moon (3) | UNVERIFIED | **UNVERIFIED** | 65 | UNVERIFIED | No moon in any frame. Cannot score. |
| 12 | Sky / storm (4) | 45 | **30** | 68 | FAIL | Flat black sky in all shots. No storm banks, no moon, no lightning read. |
| 13 | Overall lighting (8) | 30 | **35** | 72 | FAIL | Yard, walkway and eyes separate; the entire facade — siding, brow, teeth, signs, door — is still crushed to black/blue-black. (+5 vs BEFORE only.) |
| 14 | Zoom-out roof clearance (4) | 50 | **35** | 60 | FAIL | Zoomed-out shot shows neither ridge peak nor chimney nor moon; house is squashed under huge black bands. Clearance unproven and framing worse. |
| 15 | Edge depth (6) | 55 | **50** | 75 | PARTIAL | Street, curb, fence and framing trees give foreground depth. Side edges still fall to void; black diamonds/cylinders read as placeholders. Neighbour silhouettes do not read. |

## Weighted math (checked)
AFTER numerator over 13 scored lines:
600+280+160+250+25+120+405+400+390+120+280+140+300 = **3,470**.
Scored weight = 100 − 4 (chimney) − 3 (moon) = **93**.
**3,470 / 93 = 37.3%.**

BEFORE was 3,925 / 93 = 42.2%. **AFTER scores BELOW BEFORE.**
Honest caveats, neither rescues the result: (a) BEFORE was a closer
three-quarter shot, AFTER shots are steeper/wider, which punishes
vertical facade surfaces; (b) two lines remain UNVERIFIED. But the
deciding facts are angle-independent: eyes are yellow not orange,
sign text is absent, door glow is absent, siding/teeth are black.
The 70% push's readbacks landed; its look did not. This is the
Dec 18 lesson again at larger scale: verified counts ≠ appearance.

## Verdict vs 70% rule
**NOT REACHED — fails all three conditions.**
1. Weighted 37.3% < 70.0%. ✗
2. Chimney + moon UNVERIFIED (13/15 scored). ✗
3. Face floor: eyes 50 only; siding 20, mouth 25, door 5, signs 20,
   lighting 35 — five face lines below 50. ✗

## Ranked iteration fixes (weighted gap to target)
Gap = (target − AFTER) × weight. Total gap on scored lines: 3,040 pts.
1. **Mouth/teeth — 450 pts.** Teeth must photograph grey-blue. Lights
   are not landing on vertical facade surfaces; use material value /
   slight emission lift on teeth + near-black mouth void, verify from
   a player-angle screenshot after ONE section before stacking more.
2. **Siding/wrinkles/nose — 400 pts.** Same root cause. Siding needs
   in-app-visible value (emissive-tinted material or proven frontal
   fill), folds/nose must silhouette. Diagnose why FacadeFill/ambient
   lifts do not photograph before adding more light intensity.
3. **Door glow — 325 pts.** Glow plane still invisible from yard.
   Check plane orientation/facing, size, and porch-roof occlusion from
   top-down player camera; make it unmissable warm, then tone down.
4. **Overall lighting — 296 pts.** Facade-vs-yard exposure split is
   the systemic defect behind lines 2,3,4,5,7. One reversible change,
   screenshot, judge — do not batch blind.
5. **Signs — 270 pts.** Bigger boards worked; faces photograph dark.
   Diagnose front-plane facing/UV/material first (pale baked face
   should be the brightest yard object; it is near-black), then
   emission-lift text face.
6. **Eyes — 240 pts.** Deepen emission color toward orange and lower
   intensity further (pale yellow at current values); pupils smaller/
   less cartoon, angry slant from brow geometry that actually reads.
7. **Trees — 225 pts.** Close-up failure: taper/kink trunks, remove
   horizontal stake branches, fewer thicker forked limbs. More twigs
   made it worse, not better.
8. **Brow/roofline — 224 pts.** Brow must silhouette against siding;
   depends on siding value fix (#2) plus brow shadow geometry.
9. **Lawn — 200 pts.** Remove/rework black diamond patches and brown
   cylinders; patchiness must be value variation in the grass, not
   objects on it.
10. **Sky/storm — 152 pts.** Storm banks/moon must enter the frame and
    read; check placement vs actual camera frustum at zoom-out.
11. **Edge depth — 150 pts.** Neighbours must read or go; placeholder
    clutter removal helps lines 9/10/15 together.
12. **Walkway — 120 pts.** Clear debris off the path; keep separation.
13. **Zoom clearance — 100 pts.** Needs a shot proving ridge/chimney;
    camera pitch is an LJ decision, UI ceiling is real.
Unverified: chimney (target 65), moon (target 65) — get them in
frame before claiming anything about either.

## Method note for next iteration
Do not repeat the batch-everything-then-upload pattern. The facade
lighting/material response in-app is the unknown: change ONE face
section, private-upload, LJ screenshot from spawn angle, judge, then
proceed. Every section above is reversible; rollback values are in
the push sheets.
