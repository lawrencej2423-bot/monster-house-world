# Shell Extension — placements for the missing house shell

Designed 2026-12-06 (Shell Build Crew 1) from `SHELL_AUDIT_LIVE.md`. **29 entries**
in `shell_extension_placements.json`, same entry schema as
`editor-build/placements.json` (`name, asset, x, y, z, ry, hasScale, sx, sy, sz,
active`), plus optional `rx` / `rz` fields on the tilted pieces. Only the 6 stock
primitive templates are used (UnityBox, UnityThinBox, UnityCone here).

## Reference frame (existing facade — do not re-derive)

- Front wall face plane **Z = 27.0**; `LowerWall`/`UpperWall` are solid blocks
  centred Z 28.4, X 10–30, tops at Y 5.0 / 9.5. Ridge `RidgeCap` at (20, 21.1, 28.6).
- The lot ends at the north fence, **Z ≈ 29.85** (world grid Z ≤ 30). There is no
  room to deepen the house northward, so this extension completes the shell
  *within* the existing depth: side returns run from the porch front (Z ≈ 24.9)
  back to Z ≈ 29.7, and the rear roof slope is steepened to fit (see below).

## What each group does

- **Side walls (4 + 2 + 4):** `SideWall_West/East_Lower/Upper` — full-height side
  faces at X ≈ 9.8 / 30.2, so the house reads from angled yard views, not just
  head-on. `FoundationReturn_West/East` under them; `SideSidingWrinkle_*` thin
  overlays on the outer faces, mirroring the front wrinkle-to-nose pieces.
- **Corner boards (2):** `CornerBoard_West/East` close the front corners.
- **Back wall (4):** `BackWall_Lower/Upper` flush panels at Z 29.68 on the back
  face of the wall block + 2 back siding wrinkles. Finished north face for
  top/angled views; stays inside the north fence.
- **Rear roof slope (2):** `RoofRearSlab` mirrors `RoofFrontSlab` from the ridge
  (Y 21.1, Z 28.6) down to a rear eave at (Y ≈ 12.5, Z 29.72) — because the lot
  caps Z at ~29.85, the rear slope is steep (rx +82°) instead of the front's 73°.
  That is a lot limit, not a design preference; flagged honestly.
  `RearEaveBeam` caps the eave line.
- **House floor (1):** `HouseFloor_Main` slab at Y 0.1 inside the footprint.
- **Ceiling / second-storey (4):** `SecondStoreySlab` at Y 9.65 (top of
  UpperWall) spanning the side returns, with `CeilingBeam_1–3` ribs under it.
- **Crooked chimney (5 + 1 override):** replaces the single straight
  `Chimney_Small`. `ChimneyCrook_Base` sits exactly where `Chimney_Small` was
  (18.6, 20.3, 28.7, rz 3° — the lean the film reference and the manifest's
  original rotationDeg z=3 intended), then `ChimneyCrook_Band`,
  `ChimneyCrook_Elbow` (rz −14°, offset west), `ChimneyCrook_Top` (rz +5°),
  `ChimneyCrook_Cap`. The `SmokeWisp` entry **overrides** the existing
  SmokeWisp placement, moved above the crooked top (17.9, 25.6, 28.7).
  **When placing: deactivate/delete the old `Chimney_Small` and the old
  `SmokeWisp` position — do not leave both.**

## ⚠️ Builder note — tilts

`WorldBuilderEditor.cs` currently applies **yaw only**
(`Quaternion.Euler(0, entry.ry, 0)`); it ignores `rx`/`rz`. That is already true
of the existing build (`RoofFrontSlab` rx −73 and `Chimney_Small` rz 3 live in
Placements.lua / the facade manifest, not in placements.json). So for
`RoofRearSlab` (rx 82°) and the chimney crook segments (rz), either:
(a) extend the builder to apply full Euler from rx/ry/rz, or
(b) place them via the editor build, then set the X/Z rotation by hand in the
Inspector and read the values back before saving (the RDP "6 types 2" quirk —
verify every numeric entry). Do not report the crook or rear slope as built
until the tilt is verified in the scene file.

## Not covered here

- The 6 legacy whole-object Zone-H pieces (`MonsterHouse_Facade`,
  `MonsterHouse_Roof`, `HousePorch`, `EyeWindow_L/R`, `DoorMouth`) still overlap
  the replica — resolving/removing them is a scene check, separate from these
  placements (audit finding #2).
- Visual status remains **UNVERIFIED** until the yard-level facade photo gate
  passes with these pieces in. Door/teleport stays deferred per LJ's
  2026-12-06 shell-first order.
