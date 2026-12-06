# Shell Assets — LIVE check, 2026-12-06

Shell Crew 3. Checked on disk only — no browser, no downloads.
LJ's order (2026-12-06): **shell first**; door/teleport and games after.

## Bottom line

**The house shell needs ZERO downloaded models.** Every shell piece is
built from stock templates already stocked in the Unity scene on the
EC2 box (132/132 templates stocked, verified 2026-11-23; 202 of 203
placements already placed in the saved scene). Downloads only add
*dressing* (better-looking trees, planks, signs) — the shell does not
wait on Sketchfab, and LJ's Sketchfab sign-in is NOT a shell blocker.

## 1. Shell from stock templates — already in the scene ✅

The 77 facade/shell placements are built from just **6 primitive
templates**, each cloned and scaled per placement:

| Primitive template | Uses | Shell pieces it builds |
|---|---|---|
| UnityThinBox | 37 | Siding wrinkles (L/R/centre), nose point, shingle skirt shards + scatter, roof holes, porch posts, door glow/light spill, **all 16 mouth teeth** (9 upper + 7 lower splintered boards) |
| UnityBox | 25 | Foundation, lower + upper walls, roof front slab, ridge cap, chimney, eave beams, eye windows (left flat, right dormer + 4-pane + dormer roof), porch floor/steps/roof/interior shadow, open front door, mouth interior black, lower jaw, mist band |
| UnityCylinder | 8 | Gnarled tree trunks + branches (L/R), grove silhouettes (W/E) |
| UnityPointLight | 4 | Eye halos L/R (orange glow), door light pool, moon rim light |
| UnityPrism | 2 | Gable ends W/E |
| UnityCone | 1 | Chimney smoke wisp |

Plus named Zone H templates, also stocked in the scene:
`MonsterHouse_Facade`, `MonsterHouse_Roof`, `HousePorch`, `DoorMouth`,
`EyeWindow_L`, `EyeWindow_R`, `PorchLantern_L`, `PorchLantern_R`.

Interior shell is likewise stock: `InteriorWall_North/South/East/West`,
`InteriorFloor_Main`, `InteriorCeiling_Main`, rib beams.

**Caveat (unchanged):** stocked + placed is verified by scene data
only. What the shell actually *looks like* from the yard is still
UNVERIFIED — that is what the facade photo gate is for, after the
shell build, per the screenshot checker rule.

## 2. Downloaded and shell-usable — OpenGameArt 6/6 ✅ (yard dressing only)

On disk in `assets-downloads/opengameart/` (~21 MB, 6/6 LICENSE.txt):

| Asset | License | Shell use |
|---|---|---|
| 3 dead trees — p0ss (`dead_trees.blend`) | CC-BY 3.0 | Yard trees — dressing upgrade over the cylinder-built gnarled trees |
| 3D Spooky Forest Set — recklessssss (`Witchs_Forest_Assets.blend`) | CC-BY 3.0 | Yard/forest dressing |
| Basic Wooden Fence — WeaponGuy (`picketfence_0.blend`, CC0) | CC0 | Yard fence dressing (perimeter fences already stocked as named templates) |
| Sign post — cemkalyoncu (`Sign_post.blend`) | CC-BY 3.0 | KEEP AWAY / BEWARE sign posts (sign templates already stocked) |

Not shell: Poker Pack (CC0, interior; the only OGA asset with a
Unity-ready OBJ+MTL route) and Professional Speaker (CC0, interior).

**Import caveat:** the 4 shell-usable OGA assets are `.blend`-only —
no FBX/OBJ on disk. They need a Blender→FBX/OBJ conversion or a
Blender-equipped import on the EC2 box before Unity can use them.
There is no Blender on this machine. This blocks only the dressing
upgrade, not the shell.

## 3. Sketchfab — 0/47 downloaded, needs LJ's own sign-in ⛔ (dressing only)

Manifest: `assets-downloads/SKETCHFAB_DOWNLOAD_MANIFEST.md`
(15 must-have + 32 nice-to-have; 0 model files on disk; only preview
JPGs). Shell-relevant must-haves:

| # | Model | Shell relevance |
|---|---|---|
| 1 | Monster House — Arsyuta777 (MUST-VERIFY license) | **Dressing/reference ONLY** — LJ's piece-by-piece rule (2026-12-05): never the house structure |
| 2 | Haunted Diorama — Arsyuta777 (MUST-VERIFY license) | Parts donor only (porch, chimney, fence, tree) |
| 3–4 | Dead Tree (MaX3Dd), Low Poly Dead Tree — CC BY | Yard tree dressing |
| 5–6 | Broken Planks (CC BY), CC0 Planks | Teeth/siding dressing — shell teeth already built from UnityThinBox |
| 7 | Wooden Sign — CC BY | Lawn sign dressing |

Must-haves #8–15 are all interior/game-floor — irrelevant to the shell.

## Verdict for the shell build

- **Build now, no waiting:** the entire shell — walls, roof, chimney,
  eye windows, mouth porch + teeth, door + glow, yard trees — from
  the 6 primitive + Zone H stock templates already in the scene.
- **Blocked on LJ's Sketchfab sign-in:** dressing upgrades only
  (nicer trees, planks, sign, parts donors). Download after the
  shell stands; verify licenses on-page for #1 and #2 first.
- **Blocked on a .blend conversion step (box-side):** the 4 OGA
  yard assets. Dressing only.
- **Nothing shell-critical is missing.**
