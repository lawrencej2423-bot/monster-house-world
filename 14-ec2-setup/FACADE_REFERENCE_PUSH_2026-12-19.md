# FACADE REFERENCE PUSH — 2026-12-19 (tonight, after Lighting +35%)
Monster House World (Highrise Studio / Unity 6000.0.67f1, EC2 i-05a00e41468f1f56b)
LJ order 2026-12-19 ~00:55 PST: spend the night making the world as close to
the reference picture as possible; Bug Department audits give before/after.
Plain text, no secrets.

SEQUENCE: Lighting +35% session runs FIRST (LIGHTING_35_2026-12-19.md,
with LJ's correction: world lighting only — eye emission and EyeHalos
UNCHANGED; that correction supersedes the eye lines in the lighting sheet).
This sheet executes AFTER it, section by section, one section per desktop
session block, save + readback per section, ONE private re-upload at the end
of each session (autologon fallback route, UPLOAD_FALLBACK_2026-12-18.md),
cleanup verified, EC2 stopped + verified Stopped. Never Release/Publish.
Visual success is UNVERIFIED until LJ's next in-app screenshot is viewed.

BEFORE STATE (LJ screenshot 2026-12-19 00:50 PST, viewed): eyes glowing
pale yellow-white, lawn olive reads, walkway pale reads, tree branches
visible, facade near-black below the brow, siding grain invisible, wrinkles
read as 4 flat horizontal stripes, teeth dark blocks in a black mouth,
porch reads as one flat slab, chimney not visible in frame, signs two small
dark squares on the lawn (text unreadable), door glow not visible.
Reference target: weathered plank siding with readable grain, wrinkles
folding to a nose-point scowl, non-twin orange eyes (left flat, right
dormer), grey-blue splintered teeth against black mouth, porch with depth,
crooked smoking chimney, readable KEEP AWAY / BEWARE signs, yellow door
glow, cold moonlight, zero warm light outdoors except eyes + door.

GLOBAL RULES
- Batchmode editor script as Administrator via scheduled task (proven).
  GUI Unity only for the autologon upload step.
- Backup Room.unity before EACH section: Room.unity.pre-facade-<section>.bak
- Gate 0 readback inventory before any write in a section; STOP and report
  on None/pink/surprise material (Dec 17 multi-select bleed precedent).
  Assign by exact BuiltWorld instance path, never by name search alone
  (duplicate template names exist). One piece at a time, no multi-select.
- Eyes: DO NOT touch eyeorange emission, EyeHalo_Left/Right, or pane
  materials (LJ: eyes unchanged). Section 8 is verify/frame only.
- No geometry moves except where a section explicitly says so. No door/
  teleport, no games wiring, SpawnPoint (20,0,3) and camera Zoom Max 90 /
  FOV 38 readback-only, unchanged.
- Rollback for every material change = reassign the untouched original
  material (variants are NEW materials; originals are never edited in
  place except where stated, and those edits list exact rollback values).

=====================================================================
SECTION 1 — SIDING GRAIN READABILITY
=====================================================================
Diagnosis: MH_Siding (WoodSiding001 CC0) at tiling (1,1) on walls
~17-21 units wide = one texture span per wall, planks ~2+ units tall,
grain smeared; Smoothness 0.5 adds sheen that flattens at grazing angle.
Fix = tiled variant + lower smoothness + stronger normal. No tint change
(white base stays; the +35% lighting does the lifting).

Create MH_Siding_Tiled2 (URP Lit, duplicate of MH_Siding maps):
  Base Map / Normal Map  same WoodSiding001 diffuse + NormalGL as MH_Siding
                         (read MH_Siding's map GUIDs at Gate 0, reuse them)
  Base Color FFFFFF, Metallic 0, Smoothness 0.3, Normal Scale 1.2
  Tiling (2, 2)  -> plank height halves, grain density doubles
Assign Element 0, one at a time, read back each:
  LowerWall, UpperWall, GableEnd_West, GableEnd_East, EyeDormerBox_Right
  (5 pieces; these are the facade-facing big walls)
Also edit MH_Siding itself: Smoothness 0.5 -> 0.3, Normal Scale -> 1.2
  (side walls SideWall_West/East_Lower/Upper keep MH_Siding tiling (1,1);
  rollback Smoothness 0.5, Normal Scale = Gate 0 value).
READBACK: 5/5 Element 0 = MH_Siding_Tiled2; MH_Siding smoothness 0.3,
normal 1.2; MH_Siding_Tiled2 tiling (2,2); eyeorange refs still 2.
ROLLBACK: reassign MH_Siding to the 5 pieces; restore MH_Siding values.

=====================================================================
SECTION 2 — BROW / WRINKLES-TO-NOSE EMPHASIS
=====================================================================
Diagnosis: wrinkles read as flat stripes because light/dark contrast is
only 1.0 vs 0.7 and every wrinkle shares identical tiling/offset.
Fix = deepen the dark, break the repeat with offsets. No geometry change.

Edit MH_SidingDark: Base Color tint 0.7x -> 0.55x (approx #8C8C8C if the
  current tint is #B3B3B3; read exact current at Gate 0, multiply RGB by
  0.55/0.70 = 0.786, log both). Smoothness 0.3, Normal Scale 1.2.
  Rollback: Gate 0 tint, Smoothness 0.5, Gate 0 normal scale.
Create MH_Siding_WrinkleA / MH_Siding_WrinkleB (MH_Siding maps, white,
  Smoothness 0.3, Normal Scale 1.2, tiling (2,1),
  offsets A (0,0) / B (0.5,0.25)) and MH_SidingDark_Wrinkle
  (MH_SidingDark maps + new 0.55x tint, tiling (2,1), offset (0.25,0.5)).
Assign (front wrinkles only; side/back wrinkles keep current materials):
  SidingWrinkle_Centre -> MH_SidingDark_Wrinkle   (centre fold darkest)
  NosePoint_Hub        -> MH_SidingDark_Wrinkle   (nose point darkest)
  SidingWrinkle_L1     -> MH_SidingDark_Wrinkle
  SidingWrinkle_R1     -> MH_SidingDark_Wrinkle
  SidingWrinkle_L2     -> MH_Siding_WrinkleA
  SidingWrinkle_R2     -> MH_Siding_WrinkleB
READBACK: 6/6 assignments; MH_SidingDark tint logged; foundation pieces
  (HouseFoundation, FoundationReturn_West/East on MH_SidingDark) noted —
  they deepen too, intended (lowest course reads as shadow line).
ROLLBACK: reassign originals (Centre/L2/R2 = MH_Siding, L1/R1/Nose =
  MH_SidingDark), restore MH_SidingDark tint.
LJ DECISION (flagged, not executed): physically deepening/tilting wrinkle
  geometry for a stronger scowl. Material contrast first; geometry only
  if LJ's next screenshot still reads flat and he approves.

=====================================================================
SECTION 3 — TEETH READ (contrast vs mouth black)
=====================================================================
State: 16 teeth on MH_ToothWood_A/B/C (Base #7E97A8, Smoothness 0.25,
Normal 0.7, Emission OFF), mouthteethlight 10.8 after +35%.
Diagnosis: teeth still dark blocks — tint too deep for a backlit facade.
Fix = lift tooth tint one step, keep grey-blue, never white, no emission.

Edit MH_ToothWood_A/B/C: Base Color #7E97A8 -> #93AEC0 (all three,
  offsets unchanged). Smoothness 0.25, Normal Scale 0.7 unchanged.
  Rollback #7E97A8.
Verify MouthInterior_Black: Element 0 is flat black material, active,
  no emission (the void must stay black for teeth to separate).
Verify mouthteethlight: (20,2.35,24.05), #FFA63D, intensity 10.8,
  range 9, enabled. Do not raise further this session.
READBACK: 3 materials tint #93AEC0; teeth refs A6/B5/C5 unchanged;
  MouthInterior_Black black/active; mouth light values logged.
LJ DECISION (flagged): any tooth emission. Default NO — emission teeth
  read as glowing, reference teeth are lit boards. Only if LJ asks.

=====================================================================
SECTION 4 — PORCH DEPTH
=====================================================================
State: porch 5/5 tiling variants (Floor/Jaw/Rail/Steps/Post), porch roof
MH_Shingles, trim MH_TrimWood. Diagnosis: porch reads as one slab —
floor, jaw, rail all same value; no shadow separation under the roof.
Fix = value separation between porch layers. No geometry change.

Create variants (porch maps, Smoothness 0.35, Normal Scale 0.6):
  MH_PorchWood_FloorDark  tiling (10,1), Base Color #B8B2A8 (floor darker)
    -> PorchFloor
  MH_PorchWood_JawLight   tiling (8,1),  Base Color #FFFFFF (jaw/lip
    lightest — it is the mouth's lower lip, catches sign/mouth light)
    -> PorchFloor_LowerJaw
  PorchRail_Low, PorchSteps, PorchPostSet: keep current variants.
Verify PorchInteriorShadow active + dark material (shadow slab under
  porch roof); verify PorchRoof_WestHalf/EastHalf/Peak = MH_Shingles;
  verify PorchLantern_L/R Element 0 not None/pink/flat-Lit (if flat Lit,
  assign MH_TrimWood; if template material, leave — Dec 18 rule).
READBACK: PorchFloor/Jaw new materials, rail/steps/post unchanged,
  roof 3/3 MH_Shingles, lanterns logged, shadow slab active.
ROLLBACK: reassign MH_PorchWood_Floor / MH_PorchWood_Jaw.

=====================================================================
SECTION 5 — CHIMNEY CROOKED + SMOKE VISIBILITY
=====================================================================
State: 5-piece crooked chimney (ChimneyCrook_Base/Band/Elbow/Top + one),
MH_BrickChimney (Bricks073C CC0, white base, Smoothness 0.5, tiling 1,1);
Chimney_Small inactive template — leave inactive. SmokeWisp pieces exist.
Diagnosis: chimney invisible in LJ's frame (dark brick, small, high);
smoke not reading against storm sky.
Fix = brick value lift + smoke material lift. No geometry/tilt change.

Edit MH_BrickChimney: Smoothness 0.5 -> 0.3, Normal Scale -> 1.2,
  tiling (1,1) -> (2,2) (brick courses halve, read at distance).
  Base Color stays white. Rollback 0.5 / Gate 0 normal / (1,1).
Gate 0 inventory: log every ChimneyCrook_* piece (expect 5 active),
  Element 0 each = MH_BrickChimney; log every SmokeWisp* piece: name,
  active, position, scale, Element 0 material + its emission.
Smoke fix (apply to the wisps' existing material ONLY if it is dedicated
  to smoke; if shared, create MH_SmokeWisp_v2 duplicate and assign):
  Base Color #9FB4C8 (pale blue-grey), Emission ON #5A6E82 x 0.35,
  Smoothness 0. Rollback: Gate 0 values / reassign original.
  If any SmokeWisp is inactive, activate it (log which). Do not move or
  rescale wisps this session.
READBACK: chimney 5/5 MH_BrickChimney with new values; smoke pieces
  active count + material values logged; Chimney_Small still inactive.
LJ DECISION (flagged): bigger chimney / stronger crook tilt / animated
  smoke. Default NO — visibility first, proportions only on LJ's word.

=====================================================================
SECTION 6 — SIGNS (lighting/contrast, NO text-size change)
=====================================================================
State: Sign_KeepAway, Sign_Beware on MH_SignWood (Planks039 lighter
tint); SignLight_Left/Right #BFD9FF intensity 2.7 after +35%, range 3.
Diagnosis: boards read as small dark squares; text unreadable from spawn.
Fix = board value + light reach. Text size/position UNCHANGED.

Edit MH_SignWood: Base Color -> #E8E2D4 (pale weathered board so dark
  text separates), Smoothness 0.5 -> 0.3, Normal Scale 0.6.
  Rollback: Gate 0 tint / 0.5 / Gate 0 normal.
SignLight_Left/Right: range 3 -> 4.5 (intensity stays 2.7, color and
  positions (15.2,1.2,8.0)/(23.4,1.2,8.0) unchanged). Rollback range 3.
Gate 0: log sign pieces' Element 0, active, and the text component
  values (text string, font size) READ-ONLY for the audit record.
READBACK: 2/2 MH_SignWood new values; lights range 4.5; text values
  logged unchanged.
LJ DECISION (flagged, needs his explicit yes): enlarging sign text or
  sign boards. Standing rule: do not change text size without LJ say-so.
  If boards read but text still fails at spawn, that is his call.

=====================================================================
SECTION 7 — DOOR YELLOW GLOW CHECK
=====================================================================
State: FrontDoor_Open = MH_DoorWood (tint #6B3A26 family); DoorGlow_Plane,
DoorLightSpill, DoorLight_Pool exist as glow pieces (verify-only Dec 18).
Diagnosis: no yellow glow visible in LJ's shot — either glow pieces
inactive, emission lost, or too dim against FacadeFill 54.
Fix = verify, restore emission if lost, modest lift. Door stays shut
(no teleport work).

Gate 0: log FrontDoor_Open Element 0/active/position; log DoorGlow_Plane,
  DoorLightSpill, DoorLight_Pool: active, Element 0 material, base color,
  emission on/off + color + intensity; log any door point light
  (name/pos/color/intensity/range) if one exists.
If glow material emission is OFF or material is default Lit: restore
  Emission ON, color #FFC24D (warm yellow), intensity 1.6, Base Color
  #FFC24D, Smoothness 0. If emission already on: raise intensity x1.35
  (match tonight's lighting lift), cap 2.2. Log before/after either way.
  If a door point light exists: intensity x1.35, color unchanged
  (warm yellow family), range unchanged. If none exists, do NOT create
  one this session — flag in report (new light = LJ-visible change).
READBACK: door MH_DoorWood; glow pieces active with emission values
  logged; no other warm light added outdoors.
ROLLBACK: Gate 0 emission/intensity values.

=====================================================================
SECTION 8 — EYE SHAPE (non-twin, dormer) — VERIFY/FRAME ONLY
=====================================================================
LJ RULE: eyes unchanged — no emission, halo, or pane material changes.
This section only makes the non-twin shape READ: left flat in wall,
right in dormer box (EyeDormerBox_Right gets MH_Siding_Tiled2 in
Section 1, which already helps the dormer read as structure).
Gate 0 + verify only:
  EyeWindow_Left_Flat / EyeWindow_Right_4Pane: active, Element 0 =
  eyeorange, GUID refs exactly 2, positions/scales logged.
  EyeDormerBox_Right: active, Element 0 after Section 1 =
  MH_Siding_Tiled2. EyeHalo_Left/Right: #FF9A2A intensity 2 range 10
  (unchanged — if readback differs, REPORT, do not fix without LJ).
  Inactive template duplicates EyeWindow_L/R: confirm still inactive.
Frame trim (only if pieces exist): log any eye frame/trim pieces around
  both panes; if Element 0 is None/pink/flat-Lit, assign MH_TrimWood
  (rollback = Gate 0 material). If no frame pieces exist, report that —
  do not create geometry.
LJ DECISION (flagged): eye size/shape changes, brow geometry over eyes,
  any emission change. All default NO tonight.

=====================================================================
FINAL SWEEP + UPLOAD (every session)
=====================================================================
- Readbacks: eyeorange refs 2, teeth A6/B5/C5, walkway refs 3, trees
  372 MH_BarkV2, SpawnPoint (20,0,3), camera Zoom Max 90 / FOV 38,
  ambient/moonlight/fill at +35% values (0.749 / 1.485 / 54).
- Scene saved; backups retained; temp scripts/tasks removed + verified.
- Private re-upload to Monster House 6b1a1dc49e1d7fd48f621a9d via
  autologon fallback; Upload Successful -> Not Now only; never Portal/
  Release/Publish. Report upload size + result immediately.
- Cleanup autologon (AutoAdminLogon=0, DefaultPassword deleted, readback),
  stop EC2, verify Stopped, report time. Never leave box idle.
- Report per section: pieces changed, before/after values, deviations.
  Visual verdict UNVERIFIED until LJ screenshot viewed (Bug Department
  before/after audit uses LJ's 00:50 shot as BEFORE).

LJ DECISIONS SUMMARY (flagged above, none executed without his yes):
1. Wrinkle/brow geometry deepening (Section 2).
2. Tooth emission (Section 3) — default no.
3. Chimney size/crook/animation (Section 5) — default no.
4. Sign text/board enlargement (Section 6) — standing rule.
5. New door point light if none exists (Section 7).
6. Eye size/shape/emission (Section 8) — LJ already said eyes unchanged.
SAFE TO EXECUTE WITHOUT ASKING: Sections 1-8 as written (material
variants, tint/tiling/normal/smoothness edits with rollback values,
sign-light range, door-glow emission restore/lift, smoke lift, verifies).
