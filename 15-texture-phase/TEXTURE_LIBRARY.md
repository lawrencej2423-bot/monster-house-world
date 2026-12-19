# Monster House — Texture Library (Texture Manager)

Standing pipeline per LJ's order 2026-12-17: *"somebody manages grabbing
the fucking textures, so that it's ready to just drag and drop."* The
Texture Manager crew grabs/preps every set **ahead** of the desktop
session; the desktop crew never hunts or decides mid-session.

## How the desktop crew uses this (zero hunting)

1. On the box: `git pull` in `C:\MonsterHouse\repo\monster-house-world`.
2. Copy **every .jpg in `15-texture-phase/READY_TO_DRAG/`** into the Unity
   project `Assets\Textures\` (Run Command copy; RDP typing is unreliable).
   These are pre-resized to ≤1024px (Project Validator limit) and named by
   material, so Object Picker search finds them instantly.
3. Unity: Assets → Refresh. Set import settings per file type below.
4. Create/assign materials **GUI / Object Picker only** (hand-written
   `.mat` files are a proven failure; drag-drop over RDP is unreliable).
   Read back Element 0 in the Inspector on every assigned piece.
5. Work the **Drag-and-drop order** at the bottom. Skip + log any piece
   not found by exact name; never guess-assign.
6. New texture needed later? Texture Manager downloads CC0 1K
   diffuse+NormalGL into `textures/<set>/`, adds it to `stage_textures.py`,
   re-runs it, commits. Desktop crew just pulls again.

Refresh staging anytime: `python3 stage_textures.py` (regenerates
`READY_TO_DRAG/` + `MANIFEST.txt` from `textures/`).

## Universal settings

- **Diffuse import:** Texture Type **Default**, sRGB **on**, Wrap Mode **Repeat**.
- **Normal import:** Texture Type **Normal map**, sRGB **off**, Wrap Mode **Repeat**. Apply.
- **Material:** URP **Lit**, Base Map = diffuse, Normal Map = NormalGL,
  Base Color per material below, **Metallic 0, Smoothness 0.5, Tiling (1,1)**.
- Editor rendering proves nothing (box has no GPU) — verdicts come from
  in-app screenshots only. No viewed picture = UNVERIFIED.

## Materials

### MH_Siding — DONE S1, gaps listed below
- Source: ambientCG **WoodSiding001** (dark weathered horizontal siding),
  https://ambientcg.com/a/WoodSiding001 — **CC0 1.0, no attribution owed**.
- Files: `textures/siding/WoodSiding001_2K-JPG_Color.jpg` (2048², 2,963,640 B),
  `..._NormalGL.jpg` (8,277,534 B). Staged 1K: `READY_TO_DRAG/MH_Siding_Diff_1K.jpg`,
  `MH_Siding_NormalGL_1K.jpg`. Extra maps in folder (AO/roughness/etc.) unused.
- Base Color: **white (1,1,1,1)**. GUID on box: `dd1146c50345428bb0b3392c326c61e9`.
- Done: MonsterHouse_Facade ×2 (verify live instances), SidingWrinkle_Centre/L2/R2.
- **Assign next (12):** LowerWall, UpperWall, SideWall_West_Lower,
  SideWall_West_Upper, SideWall_East_Lower, SideWall_East_Upper,
  SideSidingWrinkle_W2, SideSidingWrinkle_E2, BackSidingWrinkle_L,
  EyeDormerBox_Right, GableEnd_West, GableEnd_East.

### MH_SidingDark — DONE S1, gaps below
- Same WoodSiding001 maps as MH_Siding. Base Color **0.7× grey**
  (`B3B3B3`). GUID: `9db93b1df98f41b9a4c9097c3cf91483`. No separate files.
- Done: SidingWrinkle_L1/R1, NosePoint_Hub.
- **Assign next (8):** HouseFoundation, FoundationReturn_West,
  FoundationReturn_East, BackWall_Lower, BackWall_Upper,
  SideSidingWrinkle_W1, SideSidingWrinkle_E1, BackSidingWrinkle_R.

### MH_Shingles — DONE S2, gaps below
- Source: Poly Haven **roof_slates_02** (dark slate tiles),
  https://polyhaven.com/a/roof_slates_02 — **CC0 1.0, no attribution owed**.
- Files: `textures/roof-shingles/roof_slates_02_diff_2k.jpg` (2048², 1,838,933 B),
  `roof_slates_02_nor_gl_2k.jpg` (2,919,261 B). Staged 1K:
  `MH_Shingles_Diff_1K.jpg`, `MH_Shingles_NormalGL_1K.jpg`.
- Base Color: white. Done: RoofFrontSlab, RoofRearSlab, MonsterHouse_Roof
  (BuiltWorld instance — verify), SkirtShard_4.
- **Assign next (15):** PorchRoof_WestHalf, PorchRoof_EastHalf,
  PorchRoofPeak, DormerRoof_Right, ShingleSkirtBand, SkirtShard_1/2/3/5/6,
  RidgeCap, ShingleScatter_1/2/3/4.
- RoofHole_1/2: ambiguous — dark void, use a near-black tint duplicate
  (MH_ShinglesDark) or leave; do not put bright shingles on a hole.

### MH_PorchWood — DONE S3, gaps below
- Source: ambientCG **Planks039** (old rough planks),
  https://ambientcg.com/a/Planks039 — **CC0 1.0, no attribution owed**.
- Files: `textures/porch-planks/Planks039_2K-JPG_Color.jpg` (2048×1024,
  2,742,383 B), `..._NormalGL.jpg` (2,522,771 B). Staged:
  `MH_PorchWood_Diff_1K.jpg` (1024×512), `MH_PorchWood_NormalGL_1K.jpg`.
- Base Color: white. GUID: `a690faa42d3a1cb4da4266d8e1c78eb5`
  (material lives at `Assets\Textures\MH_PorchWood.mat` on box).
- Done: PorchFloor, PorchFloor_LowerJaw, PorchSteps, PorchPostSet, PorchRail_Low.
- **Assign next (8):** HouseFloor_Main, SecondStoreySlab, Fence_South_W,
  Fence_South_E, Fence_West, Fence_East, Fence_North_W, Fence_North_E.

### MH_TrimWood — DONE S4, gaps below
- Source: Poly Haven **rough_wood** (plain weathered wood),
  https://polyhaven.com/a/rough_wood — **CC0 1.0, no attribution owed**.
- Files: `textures/trim-wood/rough_wood_diff_2k.jpg` (2048², 2,223,327 B),
  `rough_wood_nor_gl_2k.jpg` (2,520,021 B). Staged 1K:
  `MH_TrimWood_Diff_1K.jpg`, `MH_TrimWood_NormalGL_1K.jpg`.
- Base Color: white. GUID: `07d6567c791926b43a2ef0428e2a7534`.
- Done: EaveBeam_West/CentreDip/East, RearEaveBeam, CornerBoard_West/East.
- **Assign next (3):** CeilingBeam_1/2/3.

### MH_BrickChimney — NEW, files ready, material to create
- Source: ambientCG **Bricks073C** (dark grey brick), downloaded
  2026-12-17, https://ambientcg.com/a/Bricks073C — **CC0 1.0, no
  attribution owed**. Download: `Bricks073C_1K-JPG.zip`.
- Files: `textures/chimney-brick/Bricks073C_1K-JPG_Color.jpg` (1024²,
  1,547,414 B), `Bricks073C_1K-JPG_NormalGL.jpg` (2,254,749 B),
  preview `Bricks073C.png`. Staged 1K: `MH_BrickChimney_Diff_1K.jpg`,
  `MH_BrickChimney_NormalGL_1K.jpg`.
- Base Color: white (set is already dark; tint down only if in-app shot
  reads too bright).
- **Assign (5):** ChimneyCrook_Base, ChimneyCrook_Band, ChimneyCrook_Elbow,
  ChimneyCrook_Top, ChimneyCrook_Cap. (Chimney_Small is inactive — assign
  only if ever activated.)

### MH_Bark — NEW, files ready, material to create
- Source: Poly Haven **tree_bark_03** (fissured bark), downloaded
  2026-12-17, https://polyhaven.com/a/tree_bark_03 — **CC0 1.0, no
  attribution owed**.
- Files: `textures/tree-bark/tree_bark_03_diff_1k.jpg` (1024², 1,046,404 B),
  `tree_bark_03_nor_gl_1k.jpg` (1,255,491 B). Staged 1K:
  `MH_Bark_Diff_1K.jpg`, `MH_Bark_NormalGL_1K.jpg`.
- Base Color: **dark tint ~0.5× grey** — near-black silhouettes, no green.
- **Assign (11):** GnarledTree_Left_Trunk, GnarledBranch_L1/L2,
  GnarledTree_Right_Trunk, GnarledBranch_R1/R2, GroveSilhouette_West/East,
  TwistedTree, GnarledTree_West, GnarledTree_East.

### MH_LawnGrass — NEW 2026-12-17, files ready, material to create
- LJ order 2026-12-17: lawn first, door/teleport deferred until the lawn
  and walkway look regular.
- Source: Poly Haven **withered_grass** by Charlotte Baglioni (dead/dry
  grass, brittle tan blades), https://polyhaven.com/a/withered_grass —
  **CC0 1.0, no attribution owed**. Downloaded 2026-12-17, 1K JPG.
- Files: `textures/lawn-grass/withered_grass_diff_1k.jpg` (1024²,
  1,138,384 B), `withered_grass_nor_gl_1k.jpg` (1024², 1,472,149 B).
  Staged 1K: `MH_LawnGrass_Diff_1K.jpg`, `MH_LawnGrass_NormalGL_1K.jpg`.
- Base Color: **dark tint ~0.4× grey (`666666`)** — the raw diffuse is
  pale sun-bleached tan; the tint + cold moonlight makes it a dark dead
  night lawn. Judge tint from the in-app shot, adjust 0.35–0.5×.
- Tiling: start **(8,8)** if assigned to a large ground plane (universal
  (1,1) would stretch one tile across the whole lawn); (1,1) only if the
  piece is small. Record final tiling in the session report.
- **Assign:** the yard ground/lawn piece(s) — verify the exact ground
  object name in-scene first (earlier note: no yard-ground piece in the
  build file, ground may be template terrain outside BuiltWorld). If the
  ground is not assignable, report that instead of inventing a piece.

### MH_LawnGrassV2 — FIX 2026-12-18, supersedes MH_LawnGrass in-scene
- LJ in-app verdict 2026-12-18: grass "weird" — flat near-black slab,
  vertical streaking, no patchy dead-lawn read. Diagnosis: (1) diffuse
  mean RGB (172,147,121) × 0.4 tint = ~(69,59,48) before lighting, and
  the yard's top face gets only backlit moonlight + very low ambient —
  crushed to black; (2) withered_grass blades are strongly directional,
  and tiling (8,8) on the 40×30 cube makes anisotropic 5×3.75-unit
  tiles, so blades comb into streaks at grazing angles; (3) the cube's
  side faces squash the full texture into 0.04 height — pure streaks.
- Fix set: `textures/lawn-grass-v2/lawn_dead_patchy_diff_1k.jpg` +
  `lawn_dead_patchy_nor_gl_1k.jpg` (both 1024², validator-safe), derived
  from the same CC0 withered_grass by `make_lawn_v2.py` (rotation-blend
  kills directionality, brown↔olive patch variation, shadow lift; mean
  RGB (180,158,104)). Staged: `MH_LawnGrassV2_Diff_1K.jpg`,
  `MH_LawnGrassV2_NormalGL_1K.jpg`. Old set kept for rollback.
- **Exact desktop settings:** URP Lit, Base Map V2 Diff, Normal Map V2
  NormalGL (import: Normal map type, Wrap Repeat), **Base Color WHITE
  `FFFFFF`** (brightness is baked in — do NOT re-apply the 666666 tint;
  only if the in-app shot reads too bright, drop to `D9D9D9`), Metallic
  0, **Smoothness 0.15** (0.5 gave specular streak sheen), Normal Scale
  **0.35**, Tiling **(12,9)** — square 3.33-unit tiles on 40×30.
- **Geometry (required, not optional):** replace the Lawn_Ground cube
  (40×0.04×30) with a Unity **Plane** at the same centre (20,0.02,15),
  scale **(4,1,3)** = 40×30, no rotation — a plane has no side faces to
  streak. Keep/verify a collider so the avatar walks on it (Plane ships
  with MeshCollider). If replacing is risky in-session, fallback: sink
  the cube so only the top face shows (top at y=0.02, sides buried) —
  but plane is preferred. Assign V2 material Element 0, read back.
- Judge from LJ's next in-app shot; facade gate still UNVERIFIED.

### MH_Walkway — NEW 2026-12-17, files ready, material to create
- Source: Poly Haven **concrete_floor_damaged_01** by Rob Tuytel
  (cracked/chipped/stained dark concrete),
  https://polyhaven.com/a/concrete_floor_damaged_01 — **CC0 1.0, no
  attribution owed**. Downloaded 2026-12-17, 1K JPG. (Checked
  concrete_pavement_02 first — too clean/checkered for Monster House.)
- Files: `textures/walkway/concrete_floor_damaged_01_diff_1k.jpg`
  (1024², 596,910 B), `concrete_floor_damaged_01_nor_gl_1k.jpg`
  (1024², 665,253 B). Staged 1K: `MH_Walkway_Diff_1K.jpg`,
  `MH_Walkway_NormalGL_1K.jpg`.
- Base Color: white (diffuse already dark/stained). Tiling: **(2,6)**
  along a long path piece, (1,1) for slab-sized pieces; record final.
- **Assign:** walkway/path/sidewalk pieces from spawn to porch — verify
  exact names in-scene; do not confuse with the yard placeholder
  duplicates slated for deactivation (white-pillars list).

### MH_WalkwayV2 — FIX 2026-12-18, supersedes MH_Walkway in-scene
- LJ yard shot 2026-12-18: lawn still dark green-black, walkway value
  separation failing. Diagnosis in `LAWN_V3_2026-12-18.md` (ec2-setup):
  the yard sits in the house's moon shadow with near-zero ambient, so
  diffuse brightness alone cannot lift anything there — emission lift
  on the material is the fix. V1 walkway diffuse mean RGB (79,67,53)
  is too dark/warm to separate even with emission (would need HDR
  emission >1.0, glow risk), so V2 is a brighter bake.
- Fix set: `textures/walkway-v2/concrete_pale_diff_1k.jpg` (1024²,
  mean RGB (124,123,122) pale neutral grey, cracks/stains kept) +
  `concrete_pale_nor_gl_1k.jpg` (V1 normal, unchanged), derived from
  the same CC0 concrete_floor_damaged_01 by `make_walkway_v2.py`
  (gamma lift + desaturate + slight cool shift). Staged:
  `MH_WalkwayV2_Diff_1K.jpg`, `MH_WalkwayV2_NormalGL_1K.jpg`.
  Old set kept for rollback.
- **Exact desktop settings:** URP Lit, Base Map V2 Diff, Normal Map V2
  NormalGL (import: Normal map type, Wrap Repeat), Base Color WHITE
  `FFFFFF`, Metallic 0, Smoothness **0.2**, Normal Scale **0.5**,
  Tiling **(2,6)** on AisleWalkway / (1,1) slabs (unchanged from V1).
  **Emission ON: Emission Map = MH_WalkwayV2_Diff, Emission Color
  (0.34, 0.35, 0.37)** — pale concrete reads above the lawn in shadow
  without glowing. Assign Element 0 to StreetSidewalk, AisleWalkway,
  FrontWalkway_NorthLink, read back.
- **Lawn V3 is a material-only change, no new files:** on the existing
  MH_LawnGrassV2 material set **Emission ON, Emission Map =
  MH_LawnGrassV2_Diff (already in Assets/Textures), Emission Color
  (0.115, 0.11, 0.085)**; everything else unchanged (white tint,
  tiling (12,9), smoothness 0.15, normal scale 0.35). Full diagnosis
  and ranked alternatives: `LAWN_V3_2026-12-18.md`.

### MH_DoorWood — NEW duplicate, no new files
- Duplicate MH_TrimWood in the editor, Base Color **dark red-brown tint**.
- **Assign (1):** FrontDoor_Open. (Decision default from S5 run sheet;
  LJ said texture everything 2026-12-17.)

### MH_SignWood — NEW duplicate, no new files
- Duplicate MH_PorchWood (Planks039), Base Color **lighter tint** so the
  boards read at distance. Do NOT enlarge sign text without LJ's say-so.
- **Assign (2):** LawnSign_KeepAway, LawnSign_Beware.

### eyeorange — DONE, DO NOT TOUCH
- Flat emissive, no texture files. Base + emission **#FFA63D**, URP Lit.
- Pieces: EyeWindow_Left_Flat, EyeWindow_Right_4Pane (Element 0).
  EyeHalo_Left/Right are point lights, no material.

### toothgrey — DONE, DO NOT TOUCH
- Flat color, no texture files. **#54646E**, URP Lit,
  GUID `5c92de6938d25fb44886090aeaec8e78`.
- Pieces: UpperTooth_1–9, LowerTooth_1–7 (16). Never white/even.

## Drag-and-drop order (desktop session)

1. **Reuse-material gaps first (zero downloads, materials already on box):**
   MH_Siding 12 → MH_SidingDark 8 → MH_Shingles 15 → MH_PorchWood 8 →
   MH_TrimWood 3. (46 pieces)
2. **New materials from READY_TO_DRAG:** create MH_BrickChimney (5 pieces),
   MH_Bark (11), then duplicates MH_DoorWood (1), MH_SignWood (2). (19 pieces)
3. **Verify-only sweep:** PorchLantern_L/R, SmokeWisp, MistBand_Base
   (never opaque-texture smoke/mist), interior/entry/game template pieces
   spot-check Element 0 not None/pink (signs/screens keep UI materials),
   anchors invisible (SpawnPoint, BotStation_*, HostSpot, etc.).
4. Save, GUID-count diff vs scene backup, private re-upload to existing
   Monster House world `6b1a1dc49e1d7fd48f621a9d` (green "Upload World to
   Highrise" button → "Not Now"; no Release/Publish), in-app screenshots.
5. Full session detail: `TEXTURE_S5_GAPS_RUNSHEET.md`; every-piece table:
   `TEXTURE_COVERAGE_CHECK_2026-12-17.md` (231 cum6 entries: 38 done,
   67 gap pieces above, 113 verify-in-scene, 8 leave, 5 inactive).

## Gaps / honest status (2026-12-17)

- **All 8 texture sets are downloaded and staged at 1K** (16 files in
  READY_TO_DRAG; lawn grass + walkway added 2026-12-17 per LJ's
  lawn-first order). Nothing left to grab for the current piece list.
- **Not yet done in Unity:** MH_BrickChimney, MH_Bark, MH_DoorWood,
  MH_SignWood materials don't exist on the box yet; 67 gap pieces above
  are unassigned until the desktop session runs. This doc is prep, not proof.
- **Yard ground:** no yard-ground piece in the build file — ground may be
  template terrain outside BuiltWorld. MH_LawnGrass/MH_Walkway sets are
  staged ready (2026-12-17); desktop crew must verify the exact
  ground/walkway object names in-scene before assigning, and report if
  the ground is not assignable rather than inventing a piece.
- **Licenses:** every set here is CC0 — **no attribution owed** for any
  texture in this library. (CC-BY OpenGameArt models elsewhere in the
  project — Louis Brady, p0ss, cemkalyoncu — are dressing, not textures,
  and still owe credit if ever used.)
- **Sketchfab: 0/47 downloaded**, needs LJ's own sign-in, 3 must-have
  licenses unverified. Not needed for textures; dressing only.
- Facade gate remains UNVERIFIED pending LJ's head-on in-app screenshot.
  Sign text readability from spawn still unverified.
