# SHELL AUDIT — Monster House (live, 2026-12-06)

**Order in force (LJ, 2026-12-06):** house SHELL first, piece by piece. Door/teleport
work is DEFERRED until after the shell. This audit is data-only (placements.json,
Placements.lua, DESIGN.md, repo/02-house-facade/FACADE.md + facade_manifest.json).
No browser, no EC2. **Visual status: UNVERIFIED** — per the screenshot-checker rule,
no yard-level front capture of the facade has ever been taken and viewed, so nothing
below proves what the shell actually looks like in the scene.

## The count — the "77 facade pieces" claim checks out on paper

- `facade_manifest.json` (repo/02-house-facade) lists exactly **77 parts**.
- All **77 names are present** in `ec2-setup/editor-build/placements.json`
  (203 entries total) and in `ec2-setup/fix-deploy/Placements.lua` (203 entries).
  Zero facade names missing from either.
- Category breakdown of the 77: mouth 18 · roof 12 · brow 10 · porch 8 · trees 8 ·
  siding 6 · eye 4 · lighting 4 · structure 3 · door 3 · mood 1.
- Layers: 52 "both", 20 monster-only, **5 rest-layer (hidden by default)**.
- Build method in the data: the 77 are primitive templates, not a dropped-in model —
  UnityBox ×25, UnityThinBox ×37, UnityCylinder ×8, UnityPointLight ×4,
  UnityPrism ×2, UnityCone ×1. That matches LJ's piece-by-piece rule.

## What shell pieces exist (by group)

- **Foundation / walls:** `HouseFoundation` (21.5×0.5×3.2 plinth), `LowerWall`
  (20×5×2.8, front block), `UpperWall` (19.4×4.5×2.7, front block, rotZ −1° sag).
  That is the entire wall system — see Missing below.
- **Roof / brow roofline:** `RoofFrontSlab` (22×0.35×9.2, the one front slope),
  `RidgeCap`, `GableEnd_West`, `GableEnd_East`, `ShingleScatter_1–4`,
  `RoofHole_1–2`; brow = `EaveBeam_West / CentreDip / East` (centre dips 0.45),
  `ShingleSkirtBand` + `SkirtShard_1–6` (gap at centre X 18.6–21.4 by design).
- **Eye windows + dormer:** `EyeWindow_Left_Flat` (X 17, Y 7.6, flat, cross muntins
  + arch trim as subparts), `EyeWindow_Right_4Pane` (X 23, Y 7.6),
  `EyeDormerBox_Right` (projects forward, front face Z 25.3), `DormerRoof_Right`,
  `EyeHalo_Left / Right` (orange point lights).
- **Mouth porch:** `PorchFloor`, `PorchSteps`, `PorchPostSet`, `PorchRail_Low`
  (rest layer), `PorchInteriorShadow`, `PorchRoof_WestHalf / EastHalf`,
  `PorchRoofPeak`; mouth = `MouthInterior_Black` (17 wide = 0.85 W),
  `UpperTooth_1–9` (uneven, max 40% of mouth height), `LowerTooth_1–7`
  (max 30%), `PorchFloor_LowerJaw`.
- **Chimney:** `Chimney_Small` (0.9×2.6×0.9 at X 18.6, left of ridge) + `SmokeWisp`.
  One piece only; in placements its rotation is 0 — **no crook/lean in the data**,
  despite the "crooked smoking chimney" in the design description.
- **Siding:** the plank siding is a *material spec on the two wall slabs only*
  (blue-grey #54646E, warped/gaps). The wrinkle-to-nose read comes from 6 thin
  overlay pieces (0.08 thick): `SidingWrinkle_L1/L2/R1/R2/Centre` + `NosePoint_Hub`.
  No individual plank pieces exist.
- **Door (shell piece, not teleport):** `FrontDoor_Open`, `DoorGlow_Plane`,
  `DoorLightSpill` — all **rest layer, hidden by default** in monster mode.
- **Framing (not shell, counted in the 77):** 8 tree pieces
  (`GnarledTree_Left/Right_Trunk`, branches ×4, `GroveSilhouette_West/East`)
  + `MistBand_Base`.

## MISSING or only partial — what a real house shell needs

1. **It is a facade, not a 3D shell.** The whole house is ~3 units deep
   (Z ≈ 25–30). There are **no east/west side walls** for the house body
   (only the two thin gable-end triangles up in the roof), **no back (north)
   wall, no rear roof slope, no house floor slab, no ceiling / second-storey
   structure**. FACADE.md itself flags this: "the roof is built as a steep
   front-facing slab (backdrop style) rather than a full 3D hipped roof with a
   back slope." From any angle except head-on from the yard, there is no house.
2. **Legacy whole-object pieces overlap the replica.** Placements also contain
   6 extra Zone-H pieces that are NOT in the 77: `MonsterHouse_Facade`
   (24×5 whole body), `MonsterHouse_Roof` (25×5.5 whole roof), `HousePorch`,
   `EyeWindow_L`, `EyeWindow_R`, `DoorMouth`. They sit on the same footprint
   and their eye positions (X 14 / 27, Y 5.5) **do not match** the replica eyes
   (X 17 / 23, Y 7.6). If those templates render as whole-house objects, the
   shell is double-built and violates the piece-by-piece rule; if they are
   empty/backdrop placeholders, they are dead weight. **Needs a scene check
   before any shell work is called done.**
3. **Subparts are not separate placements.** 15 manifest subparts — left-eye
   muntins ×2 + arch trim, right-eye muntins ×2, and the 10 porch posts inside
   `PorchPostSet` — exist only as sub-entries of their parent parts. Whether
   that detail geometry is actually in the scene is unverified.
4. **Siding is partial.** Plank siding exists only as material on the two front
   slabs. Gable ends and dormer box are plain boxes with no siding pieces;
   there is no siding on any side face (there are no side faces — see #1).
5. **Chimney is a single straight box** — no crook, no brick banding/cap piece.
   Partial against the film reference's crooked chimney.
6. **No corner boards / trim, no window frames beyond the eye subparts, no
   eaves fascia beyond the brow beams** — the shell's edge detail is the brow
   skirt and shards only.
7. **The interior is not part of this shell.** The interior box
   (`InteriorWall_North/South/East/West`, `InteriorFloor_Main`,
   `InteriorCeiling_Main`) sits disconnected at X 200–240, reachable only by
   the (now deferred) teleport. The house at the yard has no inside.
8. **Yard shell-adjacent pieces live elsewhere:** the front walkway and the
   KEEP AWAY / BEWARE signs are layout-section pieces (`LawnSign_KeepAway`,
   `LawnSign_Beware` are in placements), not facade pieces — fine, but they
   are not part of the 77.

## Bottom line

- **In the data:** a complete 77-piece *front facade* — walls (front only),
  one-slope roof + brow, two non-twin eyes + dormer, mouth porch with teeth,
  small chimney + smoke, siding slabs + wrinkle overlays. All names placed.
- **Not in the data:** a full house shell — sides, back, rear roof, floor,
  ceiling are absent by design (backdrop build), plus 6 legacy whole-object
  Zone-H pieces overlap the replica and need resolving.
- **Not verified at all:** how any of it looks from the yard. Next shell step
  is the yard-level front capture (facade photo gate), then fix pieces —
  door/teleport stays deferred per LJ's 2026-12-06 order.
