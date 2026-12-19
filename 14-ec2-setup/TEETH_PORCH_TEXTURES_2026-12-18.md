# TEETH + PORCH TEXTURE FINISH — 2026-12-18 (LJ order 18:43 PST)
Monster House World (Highrise Studio / Unity 6000.0.67f1, EC2 box)
Added to the Dec 18 evening fix session (tree rebuild v2, eye glow, lawn V3).
Run as its own section AFTER eye-glow restore (mouth light) and BEFORE the
session's single private re-upload. No separate upload for this section.
Plain text, no secrets.

Companion docs: EYE_GLOW_DIAGNOSIS_2026-12-18.md (mouthteethlight recreate),
TEXTURE_S3_PORCH_SPEC.md, TEXTURE_COVERAGE_CHECK_2026-12-17.md,
15-texture-phase/TEXTURE_LIBRARY.md (READY_TO_DRAG pipeline).

=====================================================================
0. WHY THIS SECTION EXISTS (diagnosis)
=====================================================================
- Teeth: 16 pieces, flat untextured toothgrey #54646E. In LJ's shots they
  read as dark blocks, not splintered boards. Flat color + possibly missing
  mouthteethlight = no grain, no separation from black mouth.
- Porch: MH_PorchWood IS assigned (Dec 9-10) but at tiling (1,1) on pieces
  17-21 units long. One plank texture stretched over 21 units = planks
  ~2 units wide, grain smeared, reads as plain slab at spawn distance.
  Unity tiling is per-MATERIAL, so the fix is tiling-variant materials,
  one per piece-size class. No piece moves, no geometry changes.
- PorchPostSet is ONE thin box 0.18 x 3.7 x 0.18 at (20, 2.45, 24.95)
  (cum6 placements) — the huge cylinders in LJ's Dec 18 screenshot are the
  TREES, not porch posts. Post fix is grain direction/tiling only.

=====================================================================
1. PIECE INVENTORY (cum6 placements + Dec 9-17 records)
=====================================================================
TEETH (16) — current: toothgrey flat #54646E, GUID 5c92de69...e78
  UpperTooth_1..9  z24.72, widths 0.55-0.8, heights 0.5-1.4, thin 0.14
  LowerTooth_1..7  z24.45, widths 0.6, heights 0.6-1.05, thin 0.14
  Sizes already jagged/uneven in geometry — keep. NEVER white/even.

PORCH (5) — current: MH_PorchWood (Planks039 CC0), tiling (1,1)
  PorchFloor          21 x 0.5 x 2.1   (20, 0.35, 25.95)
  PorchFloor_LowerJaw 17 x 0.32 x 0.9  (20, 0.22, 24.45)  <- mouth lower lip
  PorchSteps          3.2 x 0.36 x 0.65 (20, 0.18, 23.65)
  PorchPostSet        0.18 x 3.7 x 0.18 (20, 2.45, 24.95)
  PorchRail_Low       20 x 0.45 x 0.12  (20, 1.05, 24.95)

PORCH ROOF / MOUTH UPPER LIP — current: MH_Shingles (Dec 17 gap pass)
  PorchRoof_WestHalf 10.4 x 0.28 x 2.5, PorchRoof_EastHalf same,
  PorchRoofPeak 0.45 x 0.22 x 2.5. VERIFY ONLY, do not reassign.

TRIM AROUND MOUTH/PORCH — current: MH_TrimWood (rough_wood CC0)
  EaveBeam_West/CentreDip/East, RearEaveBeam, CornerBoard_West/East,
  CeilingBeam_1..3. VERIFY ONLY.

DOOR — FrontDoor_Open: MH_DoorWood (Dec 17), verify only.
  NO separate door-frame piece exists in cum6 — nothing to assign.
  DoorGlow_Plane / DoorLightSpill / DoorLight_Pool: LEAVE (glow/light).

LEAVE UNTOUCHED:
  MouthInterior_Black (17 x 3.5 x 0.35) — flat black void, never texture.
  PorchInteriorShadow — shadow slab, leave.
  HousePorch, DoorMouth — inactive templates, do not assign.
  PorchLantern_L/R — VERIFY Element 0 not None/pink/flat-Lit; only if
    flat Lit, assign MH_TrimWood. If template material present, leave.

LIPS: no separate lip pieces exist. Mouth rim = PorchRoof halves (upper,
shingles) + PorchFloor_LowerJaw (lower, porch planks). Covered above.

=====================================================================
2. NEW MATERIALS (create in batchmode editor script, AssetDatabase)
=====================================================================
Proven route: Dec 18 batchmode created MH_LawnGrassV2 / MH_MoonDisc_v2
as Administrator. Same method. Textures already on box from READY_TO_DRAG
pull (git pull first — walkway V2 commit + this doc):
  Assets/Textures/MH_TrimWood_Diff_1K.jpg + MH_TrimWood_NormalGL_1K.jpg
  Assets/Textures/MH_PorchWood_Diff_1K.jpg + MH_PorchWood_NormalGL_1K.jpg
(copy from repo 15-texture-phase/READY_TO_DRAG/ if absent; NormalGL import
type = Normal map, Wrap = Repeat, both maps.)

--- TEETH: 3 variants so teeth don't repeat identically ---
MH_ToothWood_A / _B / _C — URP Lit
  Base Map    MH_TrimWood_Diff_1K.jpg (Poly Haven rough_wood, CC0)
  Normal Map  MH_TrimWood_NormalGL_1K.jpg, Normal Scale 0.7
  Base Color  #7E97A8 (cool grey-blue multiplier over brown-grey wood;
              lands near toothgrey #54646E family but with grain —
              splintered grey-blue boards, never white)
  Metallic 0, Smoothness 0.25, Emission OFF (none)
  Tiling (1,1) — tooth face ~0.6 x 1.0, one texture span = full grain
  Offset: A (0, 0) / B (0.37, 0.21) / C (0.71, 0.53)
Assign round-robin A,B,C,A,B,C... across UpperTooth_1..9 then
LowerTooth_1..7 (offset the lower row by one so upper/lower don't match:
start LowerTooth_1 on B).
ROLLBACK: toothgrey material untouched; reassign = instant revert.

--- PORCH TILING VARIANTS (all URP Lit, white base, Metallic 0,
    Smoothness 0.35 — down from 0.5, kills streak sheen at grazing) ---
MH_PorchWood_Floor  maps MH_PorchWood_*, tiling (10, 1), normal scale 0.6
  -> PorchFloor (21 long: ~2.1 units per texture span, planks read)
MH_PorchWood_Jaw    maps MH_PorchWood_*, tiling (8, 1), normal scale 0.6
  -> PorchFloor_LowerJaw (17 long)
MH_PorchWood_Rail   maps MH_PorchWood_*, tiling (10, 1), normal scale 0.6
  -> PorchRail_Low (20 long)
MH_PorchWood_Steps  maps MH_PorchWood_*, tiling (2, 1), normal scale 0.6
  -> PorchSteps (3.2 long)
MH_TrimWood_Post    maps MH_TrimWood_*, tiling (1, 2), normal scale 0.5,
  Base Color #D8D2C8 (slight weathered grey, posts read against mouth)
  -> PorchPostSet (3.7 tall: vertical grain, 2 spans up the post)
Original MH_PorchWood / MH_TrimWood untouched (fences, floor slabs,
eave beams keep them; rollback = reassign originals).

Plank direction note: primitive box UVs are 0-1 per face. If LJ's verdict
shot shows floor planks running side-to-side instead of front-to-back,
swap Floor tiling to (1, 10) next session — do not rotate the piece.

=====================================================================
3. EXECUTION (batchmode editor script as Administrator, section gates)
=====================================================================
GATE 0 — backup + readback inventory FIRST (no writes):
  1. git pull on box clone (gets this doc + READY_TO_DRAG current).
  2. Backup Room.unity -> Room.unity.pre-teethporch.bak
  3. Log Element 0 + active for: 16 teeth, 5 porch, 3 porch roof,
     FrontDoor_Open, PorchLantern_L/R, MouthInterior_Black.
     Expect: teeth=toothgrey (16 refs), porch=MH_PorchWood,
     roof=MH_Shingles, door=MH_DoorWood. STOP and report any None/pink
     or surprise material before writing (Dec 17 bleed precedent).
  4. Confirm mouthteethlight state from eye section (recreated
     #FFA63D int 8 range 9 at (20,2.35,24.05)) — teeth grain needs it.

SECTION T (teeth): create MH_ToothWood_A/B/C, assign 16 teeth per §2,
  save, read back: 16/16 Element 0 in {A,B,C}, counts A/B/C logged,
  toothgrey scene refs now 0 (material asset still exists = rollback).

SECTION P (porch): create 5 variants, assign 5 porch pieces per §2,
  lantern conditional per §1, save, read back 5/5 Element 0 exact.
  Verify-only pieces (roof/trim/door/mouth black) re-logged unchanged.

FINAL SWEEP: no None/pink in section pieces; BuiltWorld count logged
(not "fixed"); scene saved; hand back to session for the single private
re-upload to existing Monster House world. No Release/Publish.
EC2 stop + verify Stopped at session end (never idle).

=====================================================================
4. VERDICT (LJ in-app, screenshot checker rule)
=====================================================================
Head-on from spawn + one porch close-up. Pass = teeth read as individual
grey-blue splintered boards against black mouth (grain visible, uneven,
never white), porch floor/jaw/rail planks read as planks at spawn
distance, post grain vertical. No viewed picture = UNVERIFIED.
If teeth read too bright/warm: drop Base Color to #6E8598 (one value,
all 3 variants). If too dark: mouth light intensity is the lever, not
emission — teeth never emit.
