# Texture Phase — Application Run Sheet
## Monster House World (Highrise Studio / Unity 6000.0.67f1, EC2 box)

**Purpose:** Take the built shell — 230 primitive pieces, currently flat colors / grey-box — and make it read as the 2006 *Monster House* film house: weathered wood siding wrinkling toward a nose point, furrowed brow roofline, steep shingled roof, splintered grey-blue teeth in a black mouth porch, crooked smoking chimney, two glowing orange eye windows, gnarled bare trees, KEEP AWAY / BEWARE lawn signs, dead autumn yard.

**Design source:** `../DESIGN.md` §2 (Monster House direction supersedes the casino-lounge skin) + the shell-build record. This sheet covers TEXTURES/MATERIALS ONLY. No placements move. No door, teleport, games wiring, upload, or publish in this phase.

**Working order rule (LJ's sectional rule):** one section at a time, in the order below. Each section gets its own screenshot check BEFORE the next section starts. Do not batch-apply everything and check at the end — mistakes compound.

---

## 0. Global rules — read before touching anything

### 0.1 Texture sources (free only — LJ's standing rule)
- Textures live in this folder tree (already created, filled by the texture-download task):
  - `textures/siding/` — weathered horizontal wood siding (albedo + normal if available)
  - `textures/roof-shingles/` — dark asphalt/wood shingles
  - `textures/porch-planks/` — worn vertical/horizontal porch planks
  - `textures/trim-wood/` — darker stained trim wood
- Sources: free/CC0 textures only (e.g. ambientCG, Poly Haven, OpenGameArt). Record the license + source URL for every texture in `textures/SOURCES.md` as it lands. CC-BY textures need their attribution line copied into that file at download time.
- Import each texture into the Unity project under `Assets/Textures/` in matching subfolders. Set import type **Default** for albedo, **Normal Map** for normals. Max size 1024 is plenty at Highrise viewing distances — 2048 only for the siding hero texture if it looks soft up close.

### 0.2 Material rules
- All materials are **URP Lit** (the project's render pipeline), one shared material per surface type — never per-piece materials. Target material list (create once, reuse everywhere):
  | Material | Used on | Base |
  |---|---|---|
  | `MH_Siding` | all wall/siding pieces | siding texture, weathered grey-brown |
  | `MH_SidingDark` | shadow-side / lower courses, wrinkle valleys | siding texture, darker tint (~0.7×) |
  | `MH_Shingles` | all roof slopes | shingle texture, near-black brown/grey |
  | `MH_TrimWood` | brow beams, porch frame, window frames, door frame | trim-wood texture, dark stain |
  | `MH_PorchPlanks` | porch floor, mouth floor/jaw boards | porch-plank texture |
  | `MH_MouthBlack` | mouth interior (existing) | flat near-black, roughness 1 — DO NOT texture; it must stay a void |
  | `toothgrey` | 16 teeth (EXISTS — do not recreate) | flat `#54646E` grey-blue, splintered look comes from piece shapes, not texture |
  | `eyeorange` | eye window panes (EXISTS — do not recreate) | emissive `#FFA63D` |
  | `MH_BrickChimney` | chimney pieces | brick texture if downloaded, else trim-wood dark tint — see §5 |
  | `MH_Bark` | trees | bark texture if available, else very dark rough brown flat |
  | `MH_SignWood` | lawn signs | porch-plank texture, lighter/weathered tint |
  | `MH_DeadGrass` | yard ground | dead grass / dirt texture, autumn brown-grey |
- **Never** assign a texture to `toothgrey` or `eyeorange` pieces — those two are already correct and verified (eyes read orange in Play; teeth read grey-blue in close crop). This phase must not regress them.
- Keep every material's **Tiling/Offset on the material at (1,1)**; do all tiling per-mesh via the guidance in each section (primitive UVs are 0–1 per face, so scale differences between pieces are handled by accepting slight variation — the house is warped on purpose; perfect uniformity would look wrong).

### 0.3 Tiling guidance for primitives (applies to every section)
- Unity box/cylinder primitives map the texture 0–1 across each face. A big wall piece and a small wrinkle piece with the same material will show the texture at different scales. That is acceptable **within a section** if the scale difference is under ~2×. Where a single large piece would stretch the texture visibly (side walls, back wall, roof slopes), split the difference: create a `*_Tiled2` variant material with tiling (2,2) — or (2,1) for wide walls — used ONLY on the oversized pieces named in each section.
- Siding boards must run **horizontal** on every wall piece. If a piece's rotation makes the boards run vertical or diagonal, rotate the texture (material variant with rotation) or swap that piece to `MH_SidingDark` flat tint — do not leave vertical siding; it reads wrong instantly.
- Shingle rows must run **horizontal, courses stepping down-slope**. Same rule: no diagonal shingle pieces.
- Weathering direction: darker/grimier toward the bottom of walls, cleaner (relatively) at the top. Achieve with `MH_SidingDark` on the lowest course pieces rather than gradient textures.

### 0.4 Screenshot verification — general method (every section)
- Method: Unity **Play mode, Game view maximized**. Camera framing by short Game-view drags/scrolls only (long leftward drags have killed the remote session before — keep drags under ~100px with pauses).
- The RtsCamera is script-controlled in Play; Inspector position/rotation edits revert. Frame by dragging, capture, and **do not save the scene from a state where camera defaults were touched** — scene-file camera defaults are already restored (Pitch 38.675, Yaw 45.034, Zoom 15, Fov 30) and must stay that way. If Unity shows an externally-modified-scene dialog at any point, click **RELOAD**.
- Per-section shots are **close/medium shots of that section** (the facade-wide yard shot only works once everything is textured — see §7).
- Save each section shot on the box as `C:\monster-house\walk\Texture_S<n>_<SectionName>.PNG` and note the filename in §8 as you go.
- A section PASSES only when the shot shows the texture reading correctly per that section's checklist. Wrong-direction boards/shingles, visible stretching (>~2× vs. neighbours), or a piece left on flat grey = FAIL, fix that piece before moving on.

---

## 1. Section 1 — Foundation & walls (side walls, back wall, floor, second-storey ceiling)

**Pieces:** house floor slab, side walls (incl. gable triangles), back wall, second-storey ceiling, foundation course.

| Pieces | Material | Notes |
|---|---|---|
| Side walls, back wall | `MH_Siding` | These are the biggest pieces — use the `MH_Siding_Tiled2` variant (tiling 2,1) so board scale matches the front facade pieces. Boards horizontal. |
| Gable triangles | `MH_Siding` | Watch texture direction on the slanted edge — boards must stay horizontal, not follow the slope. |
| Lowest wall course / foundation | `MH_SidingDark` or trim-wood dark tint | Reads as the grimy base. If a separate concrete/stone texture was downloaded, foundation gets it instead — stone base under wood siding is film-accurate. |
| House floor, second-storey ceiling | `MH_PorchPlanks` (interior faces) | Barely visible in v1 (interior comes later); planks are enough. Do not spend time here beyond a single assignment pass. |

**Verify:** medium shot of one side wall + back corner from the yard edge. Boards horizontal everywhere, board scale on side walls matches facade scale (no giant stretched planks), foundation reads darker than the walls above it.

---

## 2. Section 2 — Siding (facade siding field + wrinkle pieces + nose point)

**Pieces:** the facade siding field pieces, the thin wrinkle boxes converging toward the nose point, nose-point pieces. This is the house's "skin" — the section that sells the whole build.

| Pieces | Material | Notes |
|---|---|---|
| Main facade siding field | `MH_Siding` | Reference scale for the whole house — set this first, then match §1's walls to it. Boards horizontal. |
| Wrinkle pieces (thin boxes angling toward nose) | Alternate `MH_Siding` / `MH_SidingDark` | The wrinkle shading IS the scowl. Darker material in the wrinkle valleys, standard on the ridges, so the folds read even in flat light. Keep each wrinkle piece's boards aligned with the field behind it as closely as primitive UVs allow. |
| Nose-point pieces | `MH_SidingDark` | The convergence point is the deepest fold — darkest siding on the house. |

**Verify:** medium shot of the facade center from mid-yard. The wrinkle pattern must visibly pull toward the nose point; alternating light/dark must read as folds, not stripes or a checkerboard. If it reads as stripes, reduce contrast (move `MH_SidingDark` tint from 0.7× toward 0.85×) and re-shoot.

---

## 3. Section 3 — Porch & mouth (porch frame, columns, lips, jaw, 16 teeth)

**Pieces:** porch columns, porch roof/floor, mouth lips (upper/lower frame), jaw boards, mouth interior, 9 upper + 7 lower teeth.

| Pieces | Material | Notes |
|---|---|---|
| Porch columns, porch frame | `MH_TrimWood` | Dark stained wood — the porch is the face's frame, it should sit darker than the siding. |
| Porch floor / jaw boards | `MH_PorchPlanks` | Plank direction: running front-to-back (toward the door) on the floor. |
| Lips (mouth frame pieces) | `MH_TrimWood`, darkest tint variant if needed | The mouth outline must read as a dark opening frame against the siding. |
| Mouth interior | `MH_MouthBlack` (EXISTING flat black) | **Do not texture.** Any texture here kills the void effect the mouth light plays against. |
| 16 teeth (UpperTooth_1..9, LowerTooth_1..7) | `toothgrey` (EXISTING flat `#54646E`) | **Do not touch.** Already assigned and verified (16/16 references in scene file). The splintered look is in the uneven piece shapes. If any tooth shows "None (Material)" or renders pink, stop and fix the material assignment back to `toothgrey` (GUID `5c92de6938d25fb44886090aeaec8e78`) before continuing. |
| Mouth light | (existing `mouthteethlight`, parented inside mouth interior, `#FFA63D`, Intensity 8, Range 9) | Not a material task — just confirm it's still parented and on during this section's Play check. |

**Verify:** close shot of the mouth from just in front of the porch. Teeth read grey-blue and jagged against the black interior, warm mouth-light glow visible on them, porch wood visibly textured (not flat), mouth frame reads as an opening — not a dark rectangle pasted on the wall.

---

## 4. Section 4 — Eyes & brow (eye windows, dormer, brow beams)

**Pieces:** `EyeWindow_Left_Flat`, `EyeWindow_Right_4Pane` (in its dormer box), dormer walls/roof, brow beam pieces above the eyes.

| Pieces | Material | Notes |
|---|---|---|
| Eye panes | `eyeorange` (EXISTING emissive `#FFA63D`) | **Do not touch the panes.** Both eyes already read as glowing orange slits in Play. |
| Eye window frames | `MH_TrimWood` | Dark frames make the orange panes pop — frame every pane edge. |
| Dormer box (right eye) walls | `MH_Siding` | Must match facade siding scale/direction — the dormer pokes out of the roof, it is not a separate building. |
| Dormer mini-roof | `MH_Shingles` | Match §5 roof tiling scale. |
| Brow beams (furrowed brow roofline pieces) | `MH_TrimWood` for the beam faces; `MH_Shingles` variant if a brow piece is a roof-slope piece | The brow is the angriest line on the house: brow pieces slope down toward the nose. Keep their lower edges shadowed — `MH_SidingDark` on the underside pieces if they read flat. |

**Verify:** medium shot of the upper facade. Two NON-twin eyes (left flat in wall, right in dormer — the asymmetry must be obvious), both glowing orange, brow line visibly furrowed (angled down toward center), dormer siding/shingles matching the house. If the eyes read as twins, the dormer texturing is wrong — fix before moving on.

---

## 5. Section 5 — Roof & chimney (roof slopes, ridge, crooked chimney, smoke)

**Pieces:** front/rear roof slopes, ridge pieces, gable ends (done in §1 if sided — check), 5-piece crooked chimney, smoke wisps.

| Pieces | Material | Notes |
|---|---|---|
| Front roof slope, rear roof slope (steeper) | `MH_Shingles` | Largest roof pieces get the `MH_Shingles_Tiled2` variant (2,2). Courses horizontal, stepping down-slope. The rear slope is steeper — same material, do not stretch it to "match"; shingle scale stays constant, course count changes. |
| Ridge pieces | `MH_Shingles` dark tint variant | Ridge reads as a worn cap line. |
| Crooked chimney (5 stacked, offset/tilted pieces) | `MH_BrickChimney` | Brick texture if one was downloaded; otherwise trim-wood texture with a dark red-brown tint is the fallback — a flat grey chimney is a FAIL. Each segment keeps the same material; the crookedness is in the tilts (already built — do not straighten). |
| Smoke wisps | Leave as-is | No texture task; smoke is an effect piece, not a surface. |

**Verify:** three-quarter shot from the yard corner showing front slope + chimney. Shingle courses read as rows (not noise, not stretched diamonds), chimney visibly crooked with a masonry/wood texture, roof reads dark and heavy over the brow. Check the rear slope in a second shot from behind only if the first shot leaves its tiling in doubt.

---

## 6. Section 6 — Yard framing (trees, signs, ground, fence line)

**Pieces:** gnarled bare trees, KEEP AWAY sign, BEWARE sign, yard ground, any fence pieces.

| Pieces | Material | Notes |
|---|---|---|
| Trees (trunk/branch cylinders) | `MH_Bark` | Bark texture if downloaded; fallback is a very dark, roughness-1 brown — trees are silhouettes against the sky, so near-black is film-right. No leaves, no green, anywhere. |
| Sign boards | `MH_SignWood` | Weathered light-grey wood so the boards catch their sign lights. |
| Sign posts | `MH_TrimWood` | Match porch wood. |
| Sign TEXT (KEEP AWAY / BEWARE) | — | Texture phase does NOT solve sign text readability (known open item: text doesn't read from spawn; LJ has not yet chosen close-up vs. bigger/brighter text). Keep the existing cold sign lights (`#BFD9FF`, Intensity 2, Range 3, parented to the signs) working; do not enlarge or re-letter signs in this phase. |
| Yard ground | `MH_DeadGrass` | Dead grass/dirt, autumn brown-grey. Tiling (4,4) or more — the yard is a big flat piece and will show stretching/repetition first. If repetition is obvious, go (6,6) with a darker tint rather than hunting for a bigger texture. |
| Fence pieces (if present) | `MH_PorchPlanks` weathered tint | Broken/leaning is in the pieces already; texture just needs to not look new. |

**Verify:** wide shot from spawn `(20, 0, 3)` facing the house. Trees read as bare dark silhouettes, ground reads dead/autumn (not green, not grey concrete), signs read as lit wooden boards in the yard. This shot is also the rehearsal for §7 — same framing.

---

## 7. Final verification — the yard-level front shot (photo gate)

Only after sections 1–6 each pass:

1. Play mode, Game view maximized. Stand at/near spawn `(20, 0, 3)`, facing the house **head-on at yard level**. Frame by short drags/scrolls; the camera pitch fights to stay high (script-controlled) — take the best head-on framing achievable and capture with Snipping Tool.
2. Save as `C:\monster-house\walk\MonsterHouse_Facade_Textured.PNG`.
3. Get the file to Jett for his own viewing (SSM base64 slice route is the proven path — GitHub push from the box is blocked on sign-in). **The phase is not done until Jett has viewed the actual PNG** (screenshot checker rule: no viewed picture = UNVERIFIED).
4. Judge against the photo-gate checklist (`../ec2-setup/PHOTO_GATE_VERDICT_2026-12-06.md` criteria):
   - Two non-twin glowing orange eyes (left flat, right dormer) ✔/✘
   - Furrowed brow, siding wrinkling to the nose point — now TEXTURED, reads as weathered wood ✔/✘
   - Mouth porch: jagged grey-blue teeth in a black mouth, warm glow ✔/✘
   - Shingled roof (visible courses), crooked chimney ✔/✘
   - Textured porch wood, dark trim ✔/✘
   - Bare gnarled trees, dead yard, lit sign boards ✔/✘ (sign TEXT readability remains its own open item — not judged here unless LJ rules otherwise)
   - No flat grey-box surfaces left anywhere on the facade ✔/✘
   - Cold moonlight on the yard, warm light only from the house ✔/✘
5. Any ✘ = fix that section's pieces and re-shoot. Do not proceed to door/teleport work on a failed gate.

---

## 8. Run log (fill in as you go)

| Section | Materials applied | Shot file | Pass/Fail | Notes |
|---|---|---|---|---|
| 1 Foundation & walls | | | | |
| 2 Siding & wrinkles | | | | |
| 3 Porch & mouth | | | | |
| 4 Eyes & brow | | | | |
| 5 Roof & chimney | | | | |
| 6 Yard framing | | | | |
| 7 Final yard-level front shot | — | | | |

## 9. Hard limits for this phase
- No placement moves, no new pieces, no deletes. Materials and material assignments only (plus texture imports).
- Do not touch `toothgrey`, `eyeorange`, or `MH_MouthBlack` assignments.
- Do not save the scene with altered RtsCamera defaults; RELOAD on any externally-modified dialog.
- Back up `Room.unity` before the first material pass (`Room.unity.pre-texture.bak`) — material assignments live in the scene file.
- No door/teleport, games wiring, upload, or publish. Photo gate first, everything else after.
