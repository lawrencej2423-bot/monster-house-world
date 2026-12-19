# Monster House — Tree Rebuild v2, 2026-12-18

LJ in-app verdict on the yard-fix upload (screenshot 1:33pm, sent 18:40 PST):
"trees still look fake." Viewed screenshot confirms: two straight fence-post
trunks with flat sawn tops, straight stick branches poked through them,
floating stubs with visible cut ends, no taper, no forks, no roots, bark
near-black with white vertical streaks. v1 added branches to a bad trunk;
v2 replaces the whole tree. **Prep only — EC2 stays stopped until LJ gives
the named-session go.** No door/teleport, no games, no Release/Publish.

## Why v1 reads fake (design targets)

1. Trunk is one straight untapered cylinder (1.6 wide × 13 tall) ending in a
   flat disc — the single biggest tell in the screenshot.
2. Branches are single straight sticks; joints meet at a point on the trunk
   surface, so bases poke through / stubs float with cut ends showing.
3. No forks: every limb ends once, bluntly. Film trees fork 2–3 levels to
   claw-like twig tips.
4. Left/right are exact mirrors — reads manufactured from spawn.
5. No root flare: poles planted in flat lawn.
6. MH_Bark tint 808080 crushes the diffuse to black; Smoothness 0.5 turns
   the vertical grain into white streak highlights.

## v2 design (piece-by-piece, stock primitives only)

Stock check (TEMPLATE_STOCKING_LIST.md + cum6 placements): `UnityCylinder`
and `UnityCone` templates both exist in-scene (cone = SmokeWisp piece). No
sphere template is stocked, so joint knuckles are short fat cylinders
(burls) and tips/root flares are cones. No whole-object tree model, no
leaves (film-correct).

- **Trunk**: 6 stacked segments, diameter 2.35→0.92 (L) / 2.5→0.98 (R),
  each kinked/offset, leaning inward toward the house; knuckle burl at
  every kink. No flat top: crown forks into 3 limbs.
- **Limbs**: 6 per main tree (crown-inward over roof edge, crown-outward,
  crown-front/back, low inward claw, front claw, low outward). Each limb =
  3 kinked tapering segments → fork knuckle → 2 children (unequal leader +
  lesser) → each forks again into twigs ending in cone tips. Side twig on
  crown/low-inward limbs. 3 fork levels total.
- **Buried joints**: every segment base overlaps 0.55–0.7× its diameter
  back inside its parent; fork knuckles (1.18× diameter) swallow the seam.
  Nothing pokes through, nothing floats.
- **Roots**: cone flare skirt (3.0 wide, apex up) + 5 radiating root chains
  (2 tapering segments each) diving under the lawn.
- **Asymmetry**: different base diameters, lean, crown heights (L 13.0 /
  R 12.4), limb azimuths/elevations/lengths, root counts. No mirror.
- **Bounds**: tips top out y≈20.9 max (below ridge 21.1), inward claws
  reach x≈16.5 / x≈22.3 over the roof edges, front claws reach z≈18 over
  the yard. Grove trees simpler (2 fork levels), offset behind.
- **Piece count: 372** (A left 126, B right 122, C grove 124; 299 cylinders
  + 73 cones). Fine for batchmode; negligible upload size.

Conventions (same as v1 run sheet, verified Dec 18): cylinder long axis Y,
scale = (diameter, length, diameter), centre precomputed. Rotation is
(0, ry, rz) only — R = Ry(ry)·Rz(rz) maps +Y onto the segment direction;
roll is irrelevant on a cylinder. Cone scale is nominal unit (diameter,
length, diameter); the script normalizes against the actual SmokeWisp mesh
bounds and auto-flips if the apex is at −Y (see run sheet Step 0).

## Bark material — MH_BarkV2 (new material, old one untouched for rollback)

Duplicate MH_Bark → `Assets\Materials\MH_BarkV2.mat`, same diffuse/normal
maps, then: Base Color tint `808080` → **`A89F96`** (warm grey, lifts bark
out of black without going pale), Smoothness 0.5 → **0.2** (kills the white
streak sheen), Metallic 0, Normal Scale 1.0, Tiling (1,1) → **(2,2)**
(breaks the long vertical grain runs; segments are short so repeat reads as
bark plates, not stripes). Assign MH_BarkV2 Element 0 to every v2 piece.
Record old MH_Bark values in the session report; do not edit MH_Bark
itself (deactivated v1 pieces keep it = clean rollback).

## What gets deactivated (never deleted — rollback = reactivate)

Only after the matching v2 section passes its gate:
- After A: `GnarledTree_Left_Trunk`, `GnarledBranch_L1`, `GnarledBranch_L2`,
  `Branch_LA2`, `Branch_LA3`, `Branch_LB2`, `Branch_LB3`, `Branch_LC1`,
  `Branch_LC2`, `Branch_LD1`, `Branch_LD2`, `Branch_LE1`, `Branch_LE2`,
  `Branch_LF1`, `Branch_LF2` (15 pieces).
- After B: `GnarledTree_Right_Trunk`, `GnarledBranch_R1`,
  `GnarledBranch_R2`, `Branch_RA2`, `Branch_RA3`, `Branch_RB2`,
  `Branch_RB3`, `Branch_RC1`, `Branch_RC2`, `Branch_RD1`, `Branch_RD2`,
  `Branch_RE1`, `Branch_RE2`, `Branch_RF1`, `Branch_RF2` (15 pieces).
- After C: `GroveSilhouette_West`, `GroveSilhouette_East`,
  `Branch_GW1`–`GW4`, `Branch_GE1`–`GE4` (10 pieces).
- Recommended, same session: deactivate live BuiltWorld `TwistedTree`,
  `GnarledTree_West`, `GnarledTree_East` — own-name template pieces that
  read as the two short stumps in LJ's screenshot; v2 grove replaces them.
  Duplicate-name caution: deactivate the BuiltWorld instance only, verified
  by hierarchy path, never the BuilderTemplates copy.

## Desktop run sheet (batchmode route — RDP logon is broken)

Proven route from Dec 18: Unity Editor script in batchmode as
Administrator via scheduled task, section saves + readback log; upload via
GUI Unity console session invoking the upload window's own `OnUpload()`.
Do not retry interactive RDP logon. Stored Google/Builder ID login only;
Administrator password from SSM `/EC2Rescue/Passwords/i-05a00e41468f1f56b`
latest version (v10 at last report), never recorded/reported.

- **Step 0 (stop gate)**: backup `Room.unity` → `Room.unity.pre-treev2.bak`.
  Read back: `GnarledBranch_L1` (pos/rot/scale, Element 0 MH_Bark),
  `SmokeWisp` mesh bounds + which Y end is the apex (compare mean |x|,|z|
  of verts near maxY vs minY), `GnarledTree_Left_Trunk` transform. If the
  cone template is missing/not a cone → STOP, report; fallback is cylinder
  tips at 0.09 diameter (table cone rows become cylinders, same transform).
- **Script**: one editor script `TreeV2.cs` with the Appendix CSV embedded
  as a string array (name,kind,px,py,pz,rx,ry,rz,d,len,d — transcribe
  from Appendix verbatim, do not retype from the tables). For each row:
  duplicate source (`GnarledBranch_L1` for cyl, `SmokeWisp` for cone)
  under BuiltWorld, rename, set position / Quaternion.Euler(rx,ry,rz) /
  scale (cones: scale ÷ mesh bounds size; if apex at −Y, multiply
  rotation by 180° about X in local space), assign MH_BarkV2, set active.
  Strip any Lua/collider oddities inherited from SmokeWisp if present
  (keep MeshFilter/MeshRenderer; collider harmless either way — report
  what was inherited).
- **Section gates (sectional rule)**: run A → save → log readback
  (126/126 present, active, MH_BarkV2, spot transforms match table) →
  deactivate left v1 list → save. Same for B (122/122, right v1 list),
  then C (124/124, grove v1 list + stump pieces). A failed gate stops the
  session with prior sections saved and v1 still live for unbuilt trees.
- **Material**: create MH_BarkV2 before Section A (values above), read
  back tint/smoothness/tiling.
- **Final sweep**: 372 v2 active + MH_BarkV2; 40 v1/grove + 3 stumps
  inactive; SpawnPoint still (20,0,3); camera Zoom Max 90 / FOV 38
  readback; FacadeFill_Cold, moon, lawn untouched.
- **Upload + stop**: private re-upload to existing Monster House world
  `6b1a1dc49e1d7fd48f621a9d` via the proven OnUpload route, "Not Now",
  no Portal/Release/Publish. Remove temp scripts/tasks, stop EC2
  `i-05a00e41468f1f56b`, verify Stopped in-session (never-idle rule).
- **Report**: per-section counts/readbacks, cone apex finding, material
  old→new, deactivation counts, upload result/size, box stopped-verified,
  and the ask: LJ head-on in-app screenshot from spawn + one tree close-up.
  Visual verdict is LJ's viewed screenshot — counts prove nothing.

**Estimate (marked estimate)**: Step 0 + material ~15 min; script build +
A/B/C runs with gates ~30–40 min (batchmode, no per-piece clicking);
upload + stop ~15 min. **Total ≈ 60–90 min** desktop time, vs 2h18m for
v1 (mostly the RDP fight). Sections independently saveable.

## Per-piece tables

### Section A — Left main tree (base 6.8, 25.8) — 126 pieces

| Piece | Kind | Position (centre) | Rotation (rx, ry, rz)° | Scale (d, len, d) | Role |
|---|---|---|---|---|---|
| TreeL_01 | cyl | (6.71, 0.89, 25.86) | (0.00, -146.31, -4.95) | (2.35, 3.60, 2.35) | L trunk seg1 |
| TreeL_02 | cyl | (6.74, 2.91, 25.84) | (0.00, 36.03, -10.06) | (2.00, 4.04, 2.00) | L trunk seg2 |
| TreeL_03 | cyl | (6.62, 2.10, 25.92) | (0.00, 36.03, -10.06) | (2.36, 2.20, 2.36) | L trunk kink1 |
| TreeL_04 | cyl | (7.07, 5.20, 25.72) | (0.00, -16.86, -8.91) | (1.72, 3.69, 1.72) | L trunk seg3 |
| TreeL_05 | cyl | (6.95, 4.40, 25.68) | (0.00, -16.86, -8.91) | (2.03, 1.89, 2.03) | L trunk kink2 |
| TreeL_06 | cyl | (7.33, 7.45, 25.67) | (0.00, 63.43, -8.10) | (1.45, 3.45, 1.45) | L trunk seg4 |
| TreeL_07 | cyl | (7.28, 6.60, 25.78) | (0.00, 63.43, -8.10) | (1.71, 1.59, 1.71) | L trunk kink3 |
| TreeL_08 | cyl | (7.60, 9.70, 25.52) | (0.00, -6.63, -11.13) | (1.18, 3.25, 1.18) | L trunk seg5 |
| TreeL_09 | cyl | (7.42, 8.80, 25.50) | (0.00, -6.63, -11.13) | (1.39, 1.30, 1.39) | L trunk kink4 |
| TreeL_10 | cyl | (7.98, 11.84, 25.44) | (0.00, 39.81, -11.05) | (0.92, 2.82, 0.92) | L trunk seg6 |
| TreeL_11 | cyl | (7.85, 11.00, 25.55) | (0.00, 39.81, -11.05) | (1.09, 1.01, 1.09) | L trunk kink5 |
| TreeL_12 | cone | (6.80, 0.62, 25.80) | (0.00, 0.00, -0.00) | (3.00, 1.70, 3.00) | L root flare skirt |
| TreeL_13 | cyl | (7.33, 0.82, 25.81) | (0.00, -1.59, -113.18) | (0.58, 2.55, 0.58) | L root1a |
| TreeL_14 | cyl | (9.04, 0.11, 25.86) | (0.00, -1.59, -111.16) | (0.32, 1.85, 0.32) | L root1b |
| TreeL_15 | cyl | (6.99, 0.82, 26.30) | (0.00, -69.35, -113.18) | (0.58, 2.55, 0.58) | L root2a |
| TreeL_16 | cyl | (7.59, 0.11, 27.90) | (0.00, -69.35, -111.16) | (0.32, 1.85, 0.32) | L root2b |
| TreeL_17 | cyl | (6.37, 0.82, 26.11) | (0.00, -144.42, -113.18) | (0.58, 2.55, 0.58) | L root3a |
| TreeL_18 | cyl | (4.98, 0.11, 27.10) | (0.00, -144.42, -111.16) | (0.32, 1.85, 0.32) | L root3b |
| TreeL_19 | cyl | (6.35, 0.82, 25.52) | (0.00, 147.62, -113.18) | (0.58, 2.55, 0.58) | L root4a |
| TreeL_20 | cyl | (4.91, 0.11, 24.60) | (0.00, 147.62, -111.16) | (0.32, 1.85, 0.32) | L root4b |
| TreeL_21 | cyl | (6.88, 0.82, 25.28) | (0.00, 81.39, -113.18) | (0.58, 2.55, 0.58) | L root5a |
| TreeL_22 | cyl | (7.14, 0.11, 23.59) | (0.00, 81.39, -111.16) | (0.32, 1.85, 0.32) | L root5b |
| TreeL_23 | cyl | (8.64, 13.48, 25.25) | (0.00, 6.00, -46.00) | (0.71, 2.23, 0.71) | L crown-inward seg1 |
| TreeL_24 | cyl | (9.70, 14.91, 24.75) | (0.00, 57.24, -36.42) | (0.24, 2.03, 0.24) | L crown-inward-twig seg1 |
| TreeL_25 | cone | (10.06, 15.79, 24.22) | (0.00, 48.93, -35.83) | (0.13, 0.50, 0.13) | L crown-inward-twig tip |
| TreeL_26 | cyl | (9.95, 14.69, 24.97) | (0.00, 20.61, -50.71) | (0.57, 2.20, 0.57) | L crown-inward seg2 |
| TreeL_27 | cyl | (11.27, 15.82, 24.36) | (0.00, 30.98, -55.44) | (0.42, 2.10, 0.42) | L crown-inward seg3 |
| TreeL_28 | cyl | (12.01, 16.41, 23.91) | (0.00, 15.52, -61.64) | (0.41, 0.50, 0.41) | L crown-inward fork |
| TreeL_29 | cyl | (12.47, 16.73, 23.60) | (0.00, 34.17, -59.67) | (0.28, 1.64, 0.28) | L crown-inwarda seg1 |
| TreeL_30 | cyl | (13.55, 17.47, 22.90) | (0.00, 31.61, -60.75) | (0.19, 1.59, 0.19) | L crown-inwarda seg2 |
| TreeL_31 | cyl | (14.14, 17.86, 22.54) | (0.00, 28.35, -64.97) | (0.17, 0.50, 0.17) | L crown-inwarda fork |
| TreeL_32 | cyl | (14.62, 18.19, 22.02) | (0.00, 47.12, -64.87) | (0.09, 1.72, 0.09) | L crown-inwardaa seg1 |
| TreeL_33 | cone | (15.19, 18.58, 21.41) | (0.00, 44.49, -65.80) | (0.09, 0.40, 0.09) | L crown-inwardaa tip |
| TreeL_34 | cyl | (14.77, 18.05, 22.60) | (0.00, -5.57, -72.85) | (0.07, 1.44, 0.07) | L crown-inwardab seg1 |
| TreeL_35 | cone | (15.51, 18.29, 22.67) | (0.00, -1.78, -68.52) | (0.09, 0.40, 0.09) | L crown-inwardab tip |
| TreeL_36 | cyl | (12.50, 16.62, 23.97) | (0.00, -7.11, -67.48) | (0.22, 1.35, 0.22) | L crown-inwardb seg1 |
| TreeL_37 | cyl | (13.64, 17.05, 24.10) | (0.00, -5.58, -71.62) | (0.15, 1.31, 0.15) | L crown-inwardb seg2 |
| TreeL_38 | cyl | (14.26, 17.26, 24.16) | (0.00, 8.29, -73.06) | (0.13, 0.50, 0.13) | L crown-inwardb fork |
| TreeL_39 | cyl | (14.83, 17.53, 23.87) | (0.00, 27.28, -66.59) | (0.07, 1.51, 0.07) | L crown-inwardba seg1 |
| TreeL_40 | cone | (15.49, 17.85, 23.51) | (0.00, 42.58, -74.27) | (0.09, 0.40, 0.09) | L crown-inwardba tip |
| TreeL_41 | cyl | (14.80, 17.31, 24.34) | (0.00, -18.48, -84.14) | (0.06, 1.22, 0.06) | L crown-inwardbb seg1 |
| TreeL_42 | cone | (15.42, 17.38, 24.57) | (0.00, -33.96, -86.77) | (0.09, 0.40, 0.09) | L crown-inwardbb tip |
| TreeL_43 | cyl | (7.67, 13.48, 25.40) | (0.00, -168.00, -46.00) | (0.60, 2.10, 0.60) | L crown-outward seg1 |
| TreeL_44 | cyl | (6.68, 14.72, 26.12) | (0.00, -114.14, -49.75) | (0.20, 1.93, 0.20) | L crown-outward-twig seg1 |
| TreeL_45 | cone | (6.35, 15.39, 26.83) | (0.00, -124.58, -42.90) | (0.11, 0.42, 0.11) | L crown-outward-twig tip |
| TreeL_46 | cyl | (6.50, 14.73, 25.73) | (0.00, -158.82, -41.39) | (0.48, 2.07, 0.48) | L crown-outward seg2 |
| TreeL_47 | cyl | (5.52, 16.13, 26.18) | (0.00, -148.19, -32.62) | (0.36, 1.98, 0.36) | L crown-outward seg3 |
| TreeL_48 | cyl | (5.07, 16.96, 26.47) | (0.00, -145.00, -32.00) | (0.35, 0.50, 0.35) | L crown-outward fork |
| TreeL_49 | cyl | (4.89, 17.49, 26.75) | (0.00, -122.10, -31.91) | (0.24, 1.55, 0.24) | L crown-outwarda seg1 |
| TreeL_50 | cyl | (4.57, 18.70, 27.42) | (0.00, -107.77, -32.00) | (0.16, 1.51, 0.16) | L crown-outwarda seg2 |
| TreeL_51 | cyl | (4.45, 19.34, 27.80) | (0.00, -114.11, -32.41) | (0.15, 0.50, 0.15) | L crown-outwarda fork |
| TreeL_52 | cyl | (4.42, 20.05, 28.17) | (0.00, -94.88, -27.28) | (0.08, 1.73, 0.08) | L crown-outwardaa seg1 |
| TreeL_53 | cone | (4.37, 20.88, 28.59) | (0.00, -110.67, -32.00) | (0.09, 0.40, 0.09) | L crown-outwardaa tip |
| TreeL_54 | cyl | (4.17, 19.85, 28.02) | (0.00, -142.12, -34.84) | (0.06, 1.35, 0.06) | L crown-outwardab seg1 |
| TreeL_55 | cone | (3.83, 20.45, 28.28) | (0.00, -139.80, -41.36) | (0.09, 0.40, 0.09) | L crown-outwardab tip |
| TreeL_56 | cyl | (4.73, 17.31, 26.49) | (0.00, -175.57, -44.11) | (0.18, 1.20, 0.18) | L crown-outwardb seg1 |
| TreeL_57 | cyl | (3.96, 18.07, 26.58) | (0.00, -171.74, -47.80) | (0.13, 1.17, 0.13) | L crown-outwardb seg2 |
| TreeL_58 | cyl | (3.53, 18.46, 26.64) | (0.00, -170.94, -47.84) | (0.11, 0.50, 0.11) | L crown-outwardb fork |
| TreeL_59 | cyl | (3.17, 18.91, 26.82) | (0.00, -152.59, -42.15) | (0.06, 1.30, 0.06) | L crown-outwardba seg1 |
| TreeL_60 | cone | (2.75, 19.44, 27.04) | (0.00, -151.37, -42.76) | (0.09, 0.40, 0.09) | L crown-outwardba tip |
| TreeL_61 | cyl | (3.17, 18.75, 26.47) | (0.00, 154.90, -53.77) | (0.05, 1.06, 0.05) | L crown-outwardbb seg1 |
| TreeL_62 | cone | (2.74, 19.10, 26.26) | (0.00, 143.30, -59.14) | (0.09, 0.40, 0.09) | L crown-outwardbb tip |
| TreeL_63 | cyl | (8.30, 13.37, 24.84) | (0.00, 72.00, -52.00) | (0.53, 1.85, 0.53) | L crown-front seg1 |
| TreeL_64 | cyl | (8.31, 14.46, 23.72) | (0.00, 116.50, -43.22) | (0.18, 1.71, 0.18) | L crown-front-twig seg1 |
| TreeL_65 | cone | (8.02, 15.13, 23.17) | (0.00, 131.51, -36.45) | (0.10, 0.40, 0.10) | L crown-front-twig tip |
| TreeL_66 | cyl | (8.62, 14.30, 23.65) | (0.00, 79.60, -55.10) | (0.42, 1.83, 0.42) | L crown-front seg2 |
| TreeL_67 | cyl | (8.83, 15.23, 22.41) | (0.00, 81.26, -51.55) | (0.31, 1.75, 0.31) | L crown-front seg3 |
| TreeL_68 | cyl | (8.93, 15.77, 21.73) | (0.00, 80.74, -58.09) | (0.31, 0.50, 0.31) | L crown-front fork |
| TreeL_69 | cyl | (8.83, 16.12, 21.23) | (0.00, 101.85, -55.74) | (0.21, 1.50, 0.21) | L crown-fronta seg1 |
| TreeL_70 | cyl | (8.60, 16.85, 20.07) | (0.00, 100.85, -61.46) | (0.14, 1.47, 0.14) | L crown-fronta seg2 |
| TreeL_71 | cyl | (8.47, 17.20, 19.44) | (0.00, 100.72, -61.74) | (0.13, 0.50, 0.13) | L crown-fronta fork |
| TreeL_72 | cyl | (8.14, 17.61, 18.89) | (0.00, 121.12, -57.51) | (0.07, 1.64, 0.07) | L crown-frontaa seg1 |
| TreeL_73 | cone | (7.77, 18.09, 18.25) | (0.00, 109.09, -51.08) | (0.09, 0.40, 0.09) | L crown-frontaa tip |
| TreeL_74 | cyl | (8.54, 17.46, 18.96) | (0.00, 82.53, -62.12) | (0.05, 1.19, 0.05) | L crown-frontab seg1 |
| TreeL_75 | cone | (8.63, 17.76, 18.39) | (0.00, 68.24, -63.95) | (0.09, 0.40, 0.09) | L crown-frontab tip |
| TreeL_76 | cyl | (9.22, 16.02, 21.45) | (0.00, 43.73, -57.98) | (0.16, 1.14, 0.16) | L crown-frontb seg1 |
| TreeL_77 | cyl | (9.93, 16.55, 20.90) | (0.00, 30.44, -62.56) | (0.11, 1.11, 0.11) | L crown-frontb seg2 |
| TreeL_78 | cone | (10.41, 16.82, 20.63) | (0.00, 23.40, -69.13) | (0.09, 0.40, 0.09) | L crown-frontb tip |
| TreeL_79 | cyl | (8.13, 9.01, 25.32) | (0.00, 14.00, -74.00) | (0.56, 2.21, 0.56) | L low-inward-claw seg1 |
| TreeL_80 | cyl | (9.57, 9.73, 24.41) | (0.00, 57.77, -61.70) | (0.19, 2.06, 0.19) | L low-inward-claw-twig seg1 |
| TreeL_81 | cone | (10.09, 10.24, 23.61) | (0.00, 44.75, -68.89) | (0.10, 0.40, 0.10) | L low-inward-claw-twig tip |
| TreeL_82 | cyl | (9.86, 9.59, 24.85) | (0.00, 17.09, -69.56) | (0.45, 2.18, 0.45) | L low-inward-claw seg2 |
| TreeL_83 | cyl | (11.55, 10.29, 24.34) | (0.00, 16.67, -66.42) | (0.34, 2.10, 0.34) | L low-inward-claw seg3 |
| TreeL_84 | cyl | (12.47, 10.71, 24.06) | (0.00, 10.50, -76.84) | (0.33, 0.50, 0.33) | L low-inward-claw fork |
| TreeL_85 | cyl | (13.08, 10.88, 23.78) | (0.00, 24.87, -76.43) | (0.22, 1.67, 0.22) | L low-inward-clawa seg1 |
| TreeL_86 | cyl | (14.36, 11.24, 23.01) | (0.00, 38.29, -76.49) | (0.15, 1.63, 0.15) | L low-inward-clawa seg2 |
| TreeL_87 | cyl | (14.99, 11.43, 22.52) | (0.00, 27.59, -78.29) | (0.14, 0.50, 0.14) | L low-inward-clawa fork |
| TreeL_88 | cyl | (15.52, 11.68, 22.00) | (0.00, 43.89, -70.97) | (0.07, 1.69, 0.07) | L low-inward-clawaa seg1 |
| TreeL_89 | cone | (16.15, 11.97, 21.42) | (0.00, 29.90, -82.96) | (0.09, 0.40, 0.09) | L low-inward-clawaa tip |
| TreeL_90 | cyl | (15.69, 11.57, 22.48) | (0.00, 2.92, -78.98) | (0.06, 1.53, 0.06) | L low-inward-clawab seg1 |
| TreeL_91 | cone | (16.50, 11.73, 22.45) | (0.00, -8.32, -72.25) | (0.09, 0.40, 0.09) | L low-inward-clawab tip |
| TreeL_92 | cyl | (13.07, 10.73, 24.24) | (0.00, -16.47, -88.08) | (0.17, 1.46, 0.17) | L low-inward-clawb seg1 |
| TreeL_93 | cyl | (14.33, 10.78, 24.74) | (0.00, -28.03, -87.99) | (0.12, 1.43, 0.12) | L low-inward-clawb seg2 |
| TreeL_94 | cyl | (14.96, 10.81, 25.08) | (0.00, -43.38, -91.31) | (0.11, 0.50, 0.11) | L low-inward-clawb fork |
| TreeL_95 | cyl | (15.61, 10.80, 25.43) | (0.00, -28.45, -90.77) | (0.06, 1.58, 0.06) | L low-inward-clawba seg1 |
| TreeL_96 | cone | (16.36, 10.78, 25.84) | (0.00, -30.24, -99.78) | (0.09, 0.40, 0.09) | L low-inward-clawba tip |
| TreeL_97 | cyl | (15.23, 10.79, 25.65) | (0.00, -64.44, -91.25) | (0.04, 1.35, 0.04) | L low-inward-clawbb seg1 |
| TreeL_98 | cone | (15.54, 10.77, 26.32) | (0.00, -69.44, -97.97) | (0.09, 0.40, 0.09) | L low-inward-clawbb tip |
| TreeL_99 | cyl | (7.79, 11.26, 24.96) | (0.00, 96.00, -66.00) | (0.50, 1.90, 0.50) | L front-claw seg1 |
| TreeL_100 | cyl | (7.70, 11.98, 23.52) | (0.00, 89.38, -60.26) | (0.40, 1.88, 0.40) | L front-claw seg2 |
| TreeL_101 | cyl | (7.83, 12.85, 22.15) | (0.00, 78.31, -54.30) | (0.30, 1.81, 0.30) | L front-claw seg3 |
| TreeL_102 | cyl | (7.98, 13.38, 21.43) | (0.00, 67.70, -63.21) | (0.29, 0.50, 0.29) | L front-claw fork |
| TreeL_103 | cyl | (8.00, 13.68, 20.89) | (0.00, 86.93, -60.66) | (0.20, 1.49, 0.20) | L front-clawa seg1 |
| TreeL_104 | cyl | (8.04, 14.45, 19.75) | (0.00, 89.48, -50.84) | (0.13, 1.46, 0.13) | L front-clawa seg2 |
| TreeL_105 | cyl | (8.05, 14.91, 19.18) | (0.00, 76.08, -41.06) | (0.12, 0.50, 0.12) | L front-clawa fork |
| TreeL_106 | cyl | (7.99, 15.48, 18.74) | (0.00, 97.23, -38.21) | (0.06, 1.55, 0.06) | L front-clawaa seg1 |
| TreeL_107 | cone | (7.94, 16.14, 18.23) | (0.00, 85.83, -34.08) | (0.09, 0.40, 0.09) | L front-clawaa tip |
| TreeL_108 | cyl | (8.32, 15.31, 18.89) | (0.00, 46.84, -44.69) | (0.05, 1.21, 0.05) | L front-clawab seg1 |
| TreeL_109 | cone | (8.64, 15.79, 18.56) | (0.00, 45.09, -36.19) | (0.09, 0.40, 0.09) | L front-clawab tip |
| TreeL_110 | cyl | (8.30, 13.56, 21.18) | (0.00, 38.19, -66.19) | (0.15, 1.10, 0.15) | L front-clawb seg1 |
| TreeL_111 | cyl | (8.96, 13.95, 20.53) | (0.00, 51.37, -68.36) | (0.10, 1.07, 0.10) | L front-clawb seg2 |
| TreeL_112 | cone | (9.31, 14.17, 20.10) | (0.00, 47.51, -73.21) | (0.09, 0.40, 0.09) | L front-clawb tip |
| TreeL_113 | cyl | (6.75, 6.80, 25.63) | (0.00, 164.00, -70.00) | (0.47, 1.75, 0.47) | L low-outward seg1 |
| TreeL_114 | cyl | (5.43, 7.31, 25.20) | (0.00, 159.69, -69.29) | (0.38, 1.73, 0.38) | L low-outward seg2 |
| TreeL_115 | cyl | (4.14, 7.93, 24.74) | (0.00, 160.94, -60.94) | (0.28, 1.66, 0.28) | L low-outward seg3 |
| TreeL_116 | cyl | (3.46, 8.33, 24.51) | (0.00, 175.66, -53.96) | (0.28, 0.50, 0.28) | L low-outward fork |
| TreeL_117 | cyl | (3.08, 8.68, 24.65) | (0.00, -159.14, -49.03) | (0.19, 1.31, 0.19) | L low-outwarda seg1 |
| TreeL_118 | cyl | (2.24, 9.51, 24.93) | (0.00, -164.83, -44.52) | (0.13, 1.28, 0.13) | L low-outwarda seg2 |
| TreeL_119 | cyl | (1.81, 9.96, 25.04) | (0.00, -170.98, -51.50) | (0.11, 0.50, 0.11) | L low-outwarda fork |
| TreeL_120 | cyl | (1.43, 10.37, 25.28) | (0.00, -147.93, -48.13) | (0.06, 1.30, 0.06) | L low-outwardaa seg1 |
| TreeL_121 | cone | (0.98, 10.84, 25.56) | (0.00, -155.78, -47.97) | (0.09, 0.40, 0.09) | L low-outwardaa tip |
| TreeL_122 | cyl | (1.49, 10.25, 24.88) | (0.00, 153.07, -51.39) | (0.05, 0.99, 0.05) | L low-outwardab seg1 |
| TreeL_123 | cone | (1.11, 10.60, 24.69) | (0.00, 157.81, -43.89) | (0.09, 0.40, 0.09) | L low-outwardab tip |
| TreeL_124 | cyl | (3.15, 8.60, 24.32) | (0.00, 148.61, -52.80) | (0.15, 1.08, 0.15) | L low-outwardb seg1 |
| TreeL_125 | cyl | (2.49, 9.23, 23.92) | (0.00, 148.50, -48.56) | (0.10, 1.06, 0.10) | L low-outwardb seg2 |
| TreeL_126 | cone | (2.13, 9.63, 23.68) | (0.00, 139.11, -39.87) | (0.09, 0.40, 0.09) | L low-outwardb tip |

### Section B — Right main tree (base 33.2, 25.8) — 122 pieces

| Piece | Kind | Position (centre) | Rotation (rx, ry, rz)° | Scale (d, len, d) | Role |
|---|---|---|---|---|---|
| TreeR_01 | cyl | (33.32, 0.81, 25.73) | (0.00, 32.47, -6.47) | (2.50, 3.44, 2.50) | R trunk seg1 |
| TreeR_02 | cyl | (33.34, 2.58, 25.74) | (0.00, -135.00, -9.18) | (2.12, 3.93, 2.12) | R trunk seg2 |
| TreeR_03 | cyl | (33.42, 1.90, 25.66) | (0.00, -135.00, -9.18) | (2.50, 2.33, 2.50) | R trunk kink1 |
| TreeR_04 | cyl | (33.07, 4.79, 25.84) | (0.00, 150.64, -9.47) | (1.80, 3.76, 1.80) | R trunk seg3 |
| TreeR_05 | cyl | (33.18, 4.00, 25.90) | (0.00, 150.64, -9.47) | (2.12, 1.98, 2.12) | R trunk kink2 |
| TreeR_06 | cyl | (32.80, 7.04, 25.81) | (0.00, -124.82, -7.26) | (1.50, 3.49, 1.50) | R trunk seg4 |
| TreeR_07 | cyl | (32.86, 6.20, 25.72) | (0.00, -124.82, -7.26) | (1.77, 1.65, 1.77) | R trunk kink3 |
| TreeR_08 | cyl | (32.57, 9.24, 25.81) | (0.00, 132.44, -12.73) | (1.24, 3.21, 1.24) | R trunk seg5 |
| TreeR_09 | cyl | (32.70, 8.40, 25.95) | (0.00, 132.44, -12.73) | (1.46, 1.36, 1.46) | R trunk kink4 |
| TreeR_10 | cyl | (32.24, 11.28, 25.70) | (0.00, -142.85, -12.29) | (0.98, 2.78, 0.98) | R trunk seg6 |
| TreeR_11 | cyl | (32.38, 10.50, 25.60) | (0.00, -142.85, -12.29) | (1.16, 1.08, 1.16) | R trunk kink5 |
| TreeR_12 | cone | (33.20, 0.62, 25.80) | (0.00, 0.00, -0.00) | (3.00, 1.70, 3.00) | R root flare skirt |
| TreeR_13 | cyl | (33.80, 0.81, 25.72) | (0.00, 7.92, -111.32) | (0.58, 2.71, 0.58) | R root1a |
| TreeR_14 | cyl | (35.65, 0.11, 25.46) | (0.00, 7.92, -109.44) | (0.32, 1.97, 0.32) | R root1b |
| TreeR_15 | cyl | (33.47, 0.81, 26.35) | (0.00, -63.86, -111.32) | (0.58, 2.71, 0.58) | R root2a |
| TreeR_16 | cyl | (34.29, 0.11, 28.02) | (0.00, -63.86, -109.44) | (0.32, 1.97, 0.32) | R root2b |
| TreeR_17 | cyl | (32.74, 0.81, 26.20) | (0.00, -139.30, -111.32) | (0.58, 2.71, 0.58) | R root3a |
| TreeR_18 | cyl | (31.33, 0.11, 27.41) | (0.00, -139.30, -109.44) | (0.32, 1.97, 0.32) | R root3b |
| TreeR_19 | cyl | (32.64, 0.81, 25.57) | (0.00, 157.91, -111.32) | (0.58, 2.71, 0.58) | R root4a |
| TreeR_20 | cyl | (30.91, 0.11, 24.87) | (0.00, 157.91, -109.44) | (0.32, 1.97, 0.32) | R root4b |
| TreeR_21 | cyl | (33.33, 0.81, 25.20) | (0.00, 78.08, -111.32) | (0.58, 2.71, 0.58) | R root5a |
| TreeR_22 | cyl | (33.71, 0.11, 23.38) | (0.00, 78.08, -109.44) | (0.32, 1.97, 0.32) | R root5b |
| TreeR_23 | cyl | (31.51, 12.85, 25.79) | (0.00, 174.00, -50.00) | (0.74, 2.32, 0.74) | R crown-inward seg1 |
| TreeR_24 | cyl | (30.29, 14.29, 25.34) | (0.00, 133.27, -35.80) | (0.25, 2.11, 0.25) | R crown-inward-twig seg1 |
| TreeR_25 | cone | (29.83, 15.20, 24.84) | (0.00, 125.33, -46.63) | (0.14, 0.52, 0.14) | R crown-inward-twig tip |
| TreeR_26 | cyl | (30.15, 14.13, 25.58) | (0.00, 165.93, -43.07) | (0.59, 2.28, 0.59) | R crown-inward seg2 |
| TreeR_27 | cyl | (28.76, 15.42, 25.38) | (0.00, 179.07, -53.67) | (0.44, 2.18, 0.44) | R crown-inward seg3 |
| TreeR_28 | cyl | (27.89, 16.07, 25.37) | (0.00, -175.79, -61.15) | (0.44, 0.50, 0.44) | R crown-inward fork |
| TreeR_29 | cyl | (27.40, 16.47, 25.60) | (0.00, -154.59, -53.40) | (0.29, 1.73, 0.29) | R crown-inwarda seg1 |
| TreeR_30 | cyl | (26.31, 17.35, 26.28) | (0.00, -139.95, -59.23) | (0.20, 1.68, 0.20) | R crown-inwarda seg2 |
| TreeR_31 | cyl | (25.76, 17.77, 26.75) | (0.00, -149.51, -71.35) | (0.18, 0.50, 0.18) | R crown-inwarda fork |
| TreeR_32 | cyl | (25.21, 18.18, 27.35) | (0.00, -132.63, -63.61) | (0.09, 1.98, 0.09) | R crown-inwardaa seg1 |
| TreeR_33 | cone | (24.57, 18.64, 28.05) | (0.00, -127.83, -73.39) | (0.09, 0.40, 0.09) | R crown-inwardaa tip |
| TreeR_34 | cyl | (25.14, 17.88, 26.70) | (0.00, 175.34, -79.99) | (0.07, 1.38, 0.07) | R crown-inwardab seg1 |
| TreeR_35 | cone | (24.41, 18.02, 26.64) | (0.00, 176.77, -72.68) | (0.09, 0.40, 0.09) | R crown-inwardab tip |
| TreeR_36 | cyl | (27.50, 16.32, 25.14) | (0.00, 149.29, -61.31) | (0.23, 1.32, 0.23) | R crown-inwardb seg1 |
| TreeR_37 | cyl | (26.54, 16.82, 24.67) | (0.00, 159.53, -69.43) | (0.16, 1.28, 0.16) | R crown-inwardb seg2 |
| TreeR_38 | cyl | (25.97, 17.05, 24.46) | (0.00, 166.67, -79.49) | (0.14, 0.50, 0.14) | R crown-inwardb fork |
| TreeR_39 | cyl | (25.36, 17.16, 24.46) | (0.00, -179.18, -79.08) | (0.07, 1.37, 0.07) | R crown-inwardba seg1 |
| TreeR_40 | cone | (24.63, 17.31, 24.49) | (0.00, -166.56, -71.98) | (0.09, 0.40, 0.09) | R crown-inwardba tip |
| TreeR_41 | cyl | (25.55, 17.06, 24.15) | (0.00, 144.62, -88.50) | (0.06, 1.14, 0.06) | R crown-inwardbb seg1 |
| TreeR_42 | cone | (25.04, 17.06, 23.78) | (0.00, 129.40, -101.44) | (0.09, 0.40, 0.09) | R crown-inwardbb tip |
| TreeR_43 | cyl | (32.47, 12.84, 25.95) | (0.00, -14.00, -44.00) | (0.54, 1.90, 0.54) | R crown-outward seg1 |
| TreeR_44 | cyl | (33.35, 14.03, 26.57) | (0.00, -61.39, -45.58) | (0.18, 1.75, 0.18) | R crown-outward-twig seg1 |
| TreeR_45 | cone | (33.67, 14.69, 27.15) | (0.00, -69.67, -39.05) | (0.10, 0.40, 0.10) | R crown-outward-twig tip |
| TreeR_46 | cyl | (33.54, 13.93, 26.34) | (0.00, -27.08, -50.61) | (0.43, 1.87, 0.43) | R crown-outward seg2 |
| TreeR_47 | cyl | (34.61, 15.00, 26.86) | (0.00, -23.93, -44.69) | (0.33, 1.79, 0.33) | R crown-outward seg3 |
| TreeR_48 | cyl | (35.19, 15.63, 27.11) | (0.00, -37.73, -36.52) | (0.32, 0.50, 0.32) | R crown-outward fork |
| TreeR_49 | cyl | (35.50, 16.21, 27.17) | (0.00, -11.14, -28.86) | (0.21, 1.58, 0.21) | R crown-outwarda seg1 |
| TreeR_50 | cyl | (36.20, 17.46, 27.39) | (0.00, -24.42, -32.00) | (0.15, 1.54, 0.15) | R crown-outwarda seg2 |
| TreeR_51 | cyl | (36.57, 18.12, 27.56) | (0.00, -8.82, -41.29) | (0.13, 0.50, 0.13) | R crown-outwarda fork |
| TreeR_52 | cyl | (37.10, 18.76, 27.44) | (0.00, 12.54, -39.90) | (0.07, 1.81, 0.07) | R crown-outwardaa seg1 |
| TreeR_53 | cone | (37.70, 19.50, 27.30) | (0.00, 22.18, -40.97) | (0.09, 0.40, 0.09) | R crown-outwardaa tip |
| TreeR_54 | cyl | (36.92, 18.65, 27.83) | (0.00, -37.63, -39.60) | (0.05, 1.47, 0.05) | R crown-outwardab seg1 |
| TreeR_55 | cone | (37.32, 19.26, 28.14) | (0.00, -32.86, -47.25) | (0.09, 0.40, 0.09) | R crown-outwardab tip |
| TreeR_56 | cyl | (35.27, 15.93, 27.42) | (0.00, -75.36, -47.97) | (0.17, 1.08, 0.17) | R crown-outwardb seg1 |
| TreeR_57 | cyl | (35.48, 16.63, 28.08) | (0.00, -67.74, -40.75) | (0.11, 1.05, 0.11) | R crown-outwardb seg2 |
| TreeR_58 | cone | (35.64, 17.07, 28.43) | (0.00, -55.95, -44.82) | (0.09, 0.40, 0.09) | R crown-outwardb tip |
| TreeR_59 | cyl | (32.01, 12.81, 26.24) | (0.00, -96.00, -44.00) | (0.50, 1.74, 0.50) | R crown-back seg1 |
| TreeR_60 | cyl | (32.21, 13.99, 27.08) | (0.00, -43.17, -32.57) | (0.17, 1.60, 0.17) | R crown-back-twig seg1 |
| TreeR_61 | cone | (32.54, 14.71, 27.41) | (0.00, -52.97, -33.34) | (0.09, 0.40, 0.09) | R crown-back-twig tip |
| TreeR_62 | cyl | (31.96, 13.77, 27.30) | (0.00, -88.07, -53.63) | (0.40, 1.71, 0.40) | R crown-back seg2 |
| TreeR_63 | cyl | (32.09, 14.69, 28.44) | (0.00, -76.96, -48.17) | (0.30, 1.64, 0.30) | R crown-back seg3 |
| TreeR_64 | cyl | (32.23, 15.24, 29.03) | (0.00, -82.84, -39.91) | (0.29, 0.50, 0.29) | R crown-back fork |
| TreeR_65 | cyl | (32.40, 15.68, 29.28) | (0.00, -54.75, -34.69) | (0.20, 1.32, 0.20) | R crown-backa seg1 |
| TreeR_66 | cyl | (32.75, 16.63, 29.94) | (0.00, -70.20, -42.19) | (0.13, 1.29, 0.13) | R crown-backa seg2 |
| TreeR_67 | cyl | (32.89, 17.11, 30.35) | (0.00, -67.68, -32.20) | (0.12, 0.50, 0.12) | R crown-backa fork |
| TreeR_68 | cyl | (33.08, 17.73, 30.56) | (0.00, -49.72, -24.67) | (0.06, 1.46, 0.06) | R crown-backaa seg1 |
| TreeR_69 | cone | (33.30, 18.44, 30.82) | (0.00, -34.98, -32.00) | (0.09, 0.40, 0.09) | R crown-backaa tip |
| TreeR_70 | cyl | (32.81, 17.51, 30.69) | (0.00, -103.46, -41.10) | (0.05, 1.15, 0.05) | R crown-backab seg1 |
| TreeR_71 | cone | (32.72, 17.98, 31.10) | (0.00, -88.94, -44.69) | (0.09, 0.40, 0.09) | R crown-backab tip |
| TreeR_72 | cyl | (32.12, 15.58, 29.30) | (0.00, -111.68, -40.12) | (0.15, 1.10, 0.15) | R crown-backb seg1 |
| TreeR_73 | cyl | (31.95, 16.39, 29.88) | (0.00, -98.77, -32.56) | (0.10, 1.07, 0.10) | R crown-backb seg2 |
| TreeR_74 | cone | (31.90, 16.89, 30.19) | (0.00, -103.81, -33.32) | (0.09, 0.40, 0.09) | R crown-backb tip |
| TreeR_75 | cyl | (31.94, 8.54, 25.73) | (0.00, 164.00, -80.00) | (0.60, 2.33, 0.60) | R low-inward-claw seg1 |
| TreeR_76 | cyl | (30.04, 9.00, 25.79) | (0.00, -155.09, -73.40) | (0.20, 2.17, 0.20) | R low-inward-claw-twig seg1 |
| TreeR_77 | cone | (29.04, 9.34, 26.25) | (0.00, -151.90, -70.18) | (0.11, 0.42, 0.11) | R low-inward-claw-twig tip |
| TreeR_78 | cyl | (30.04, 8.88, 25.29) | (0.00, 171.18, -80.04) | (0.48, 2.30, 0.48) | R low-inward-claw seg2 |
| TreeR_79 | cyl | (28.11, 9.22, 24.88) | (0.00, 163.68, -81.01) | (0.36, 2.22, 0.36) | R low-inward-claw seg3 |
| TreeR_80 | cyl | (27.06, 9.39, 24.57) | (0.00, 160.49, -76.03) | (0.35, 0.50, 0.35) | R low-inward-claw fork |
| TreeR_81 | cyl | (26.37, 9.62, 24.57) | (0.00, 179.36, -71.19) | (0.24, 1.76, 0.24) | R low-inward-clawa seg1 |
| TreeR_82 | cyl | (24.83, 10.09, 24.41) | (0.00, 168.07, -75.83) | (0.16, 1.72, 0.16) | R low-inward-clawa seg2 |
| TreeR_83 | cyl | (24.01, 10.30, 24.23) | (0.00, 179.04, -77.60) | (0.15, 0.50, 0.15) | R low-inward-clawa fork |
| TreeR_84 | cyl | (23.20, 10.56, 24.45) | (0.00, -165.53, -72.70) | (0.08, 1.89, 0.08) | R low-inward-clawaa seg1 |
| TreeR_85 | cone | (22.27, 10.87, 24.67) | (0.00, -175.89, -63.52) | (0.09, 0.40, 0.09) | R low-inward-clawaa tip |
| TreeR_86 | cyl | (23.30, 10.38, 23.99) | (0.00, 160.86, -83.97) | (0.06, 1.62, 0.06) | R low-inward-clawab seg1 |
| TreeR_87 | cone | (22.49, 10.47, 23.70) | (0.00, 152.56, -86.36) | (0.09, 0.40, 0.09) | R low-inward-clawab tip |
| TreeR_88 | cyl | (26.67, 9.45, 24.04) | (0.00, 126.03, -84.50) | (0.18, 1.55, 0.18) | R low-inward-clawb seg1 |
| TreeR_89 | cyl | (25.88, 9.60, 22.84) | (0.00, 120.46, -83.38) | (0.13, 1.52, 0.13) | R low-inward-clawb seg2 |
| TreeR_90 | cyl | (25.49, 9.69, 22.19) | (0.00, 108.10, -92.54) | (0.11, 0.50, 0.11) | R low-inward-clawb fork |
| TreeR_91 | cyl | (24.98, 9.77, 21.53) | (0.00, 127.76, -84.96) | (0.06, 1.78, 0.06) | R low-inward-clawba seg1 |
| TreeR_92 | cone | (24.40, 9.86, 20.78) | (0.00, 132.18, -76.74) | (0.09, 0.40, 0.09) | R low-inward-clawba tip |
| TreeR_93 | cyl | (25.57, 9.62, 21.51) | (0.00, 83.86, -95.77) | (0.05, 1.45, 0.05) | R low-inward-clawbb seg1 |
| TreeR_94 | cone | (25.65, 9.54, 20.73) | (0.00, 85.88, -95.44) | (0.09, 0.40, 0.09) | R low-inward-clawbb tip |
| TreeR_95 | cyl | (33.19, 6.40, 25.19) | (0.00, 58.00, -72.00) | (0.51, 1.94, 0.51) | R front-claw seg1 |
| TreeR_96 | cyl | (33.93, 6.95, 23.82) | (0.00, 67.30, -69.05) | (0.41, 1.92, 0.41) | R front-claw seg2 |
| TreeR_97 | cyl | (34.51, 7.46, 22.35) | (0.00, 69.68, -76.04) | (0.30, 1.85, 0.30) | R front-claw seg3 |
| TreeR_98 | cyl | (34.82, 7.68, 21.51) | (0.00, 73.70, -68.56) | (0.30, 0.50, 0.30) | R front-claw fork |
| TreeR_99 | cyl | (34.76, 7.96, 20.96) | (0.00, 96.84, -63.69) | (0.20, 1.48, 0.20) | R front-clawa seg1 |
| TreeR_100 | cyl | (34.57, 8.55, 19.74) | (0.00, 100.36, -64.91) | (0.14, 1.45, 0.14) | R front-clawa seg2 |
| TreeR_101 | cyl | (34.46, 8.86, 19.09) | (0.00, 94.92, -75.64) | (0.12, 0.50, 0.12) | R front-clawa fork |
| TreeR_102 | cyl | (34.16, 9.06, 18.47) | (0.00, 115.23, -73.79) | (0.06, 1.54, 0.06) | R front-clawaa seg1 |
| TreeR_103 | cone | (33.84, 9.29, 17.74) | (0.00, 99.50, -70.46) | (0.09, 0.40, 0.09) | R front-clawaa tip |
| TreeR_104 | cyl | (34.74, 9.04, 18.53) | (0.00, 63.50, -73.69) | (0.05, 1.39, 0.05) | R front-clawab seg1 |
| TreeR_105 | cone | (35.06, 9.26, 17.89) | (0.00, 63.13, -63.80) | (0.09, 0.40, 0.09) | R front-clawab tip |
| TreeR_106 | cyl | (35.24, 7.76, 21.26) | (0.00, 30.79, -81.32) | (0.16, 1.18, 0.16) | R front-clawb seg1 |
| TreeR_107 | cyl | (36.16, 7.88, 20.69) | (0.00, 32.92, -85.74) | (0.11, 1.15, 0.11) | R front-clawb seg2 |
| TreeR_108 | cone | (36.69, 7.93, 20.34) | (0.00, 40.01, -90.07) | (0.09, 0.40, 0.09) | R front-clawb tip |
| TreeR_109 | cyl | (33.67, 4.12, 25.97) | (0.00, -8.00, -76.00) | (0.45, 1.57, 0.45) | R low-outward seg1 |
| TreeR_110 | cyl | (34.92, 4.36, 26.25) | (0.00, -19.51, -85.56) | (0.36, 1.55, 0.36) | R low-outward seg2 |
| TreeR_111 | cyl | (36.12, 4.35, 26.80) | (0.00, -32.20, -96.66) | (0.27, 1.49, 0.27) | R low-outward seg3 |
| TreeR_112 | cyl | (36.74, 4.26, 27.20) | (0.00, -38.83, -104.27) | (0.27, 0.50, 0.27) | R low-outward fork |
| TreeR_113 | cyl | (37.18, 4.16, 27.30) | (0.00, -13.26, -103.02) | (0.18, 1.14, 0.18) | R low-outwarda seg1 |
| TreeR_114 | cyl | (38.17, 3.94, 27.54) | (0.00, -14.69, -101.61) | (0.12, 1.12, 0.12) | R low-outwarda seg2 |
| TreeR_115 | cyl | (38.70, 3.82, 27.68) | (0.00, -19.00, -99.15) | (0.11, 0.50, 0.11) | R low-outwarda fork |
| TreeR_116 | cyl | (39.22, 3.78, 27.70) | (0.00, -2.33, -94.64) | (0.06, 1.15, 0.06) | R low-outwardaa seg1 |
| TreeR_117 | cone | (39.85, 3.73, 27.74) | (0.00, -10.36, -91.97) | (0.09, 0.40, 0.09) | R low-outwardaa tip |
| TreeR_118 | cyl | (38.99, 3.75, 27.96) | (0.00, -43.39, -100.36) | (0.05, 0.90, 0.05) | R low-outwardab seg1 |
| TreeR_119 | cone | (39.37, 3.67, 28.29) | (0.00, -27.72, -94.27) | (0.09, 0.40, 0.09) | R low-outwardab tip |
| TreeR_120 | cyl | (36.92, 4.14, 27.57) | (0.00, -65.38, -106.81) | (0.14, 1.04, 0.14) | R low-outwardb seg1 |
| TreeR_121 | cyl | (37.19, 3.84, 28.44) | (0.00, -80.53, -109.64) | (0.10, 1.02, 0.10) | R low-outwardb seg2 |
| TreeR_122 | cone | (37.28, 3.66, 28.97) | (0.00, -80.79, -102.02) | (0.09, 0.40, 0.09) | R low-outwardb tip |

### Section C — Grove trees (2.2 / 37.8, z 27.8) — 124 pieces

| Piece | Kind | Position (centre) | Rotation (rx, ry, rz)° | Scale (d, len, d) | Role |
|---|---|---|---|---|---|
| TreeGW_01 | cyl | (2.27, 1.09, 27.87) | (0.00, -45.00, -4.04) | (1.90, 3.98, 1.90) | TreeGW_ trunk seg1 |
| TreeGW_02 | cyl | (2.43, 3.63, 27.85) | (0.00, 51.34, -7.02) | (1.55, 3.94, 1.55) | TreeGW_ trunk seg2 |
| TreeGW_03 | cyl | (2.35, 2.60, 27.95) | (0.00, 51.34, -7.02) | (1.83, 1.71, 1.83) | TreeGW_ trunk kink1 |
| TreeGW_04 | cyl | (2.61, 6.29, 27.78) | (0.00, -53.13, -5.49) | (1.22, 3.65, 1.22) | TreeGW_ trunk seg3 |
| TreeGW_05 | cyl | (2.55, 5.20, 27.70) | (0.00, -53.13, -5.49) | (1.44, 1.34, 1.44) | TreeGW_ trunk kink2 |
| TreeGW_06 | cyl | (2.75, 8.84, 27.86) | (0.00, 38.66, -3.82) | (0.90, 3.17, 0.90) | TreeGW_ trunk seg4 |
| TreeGW_07 | cyl | (2.70, 7.80, 27.90) | (0.00, 38.66, -3.82) | (1.06, 0.99, 1.06) | TreeGW_ trunk kink3 |
| TreeGW_08 | cone | (2.20, 0.62, 27.80) | (0.00, 0.00, -0.00) | (3.00, 1.70, 3.00) | TreeGW_ root flare skirt |
| TreeGW_09 | cyl | (2.58, 0.85, 27.78) | (0.00, 2.69, -117.96) | (0.58, 2.26, 0.58) | TreeGW_ root1a |
| TreeGW_10 | cyl | (3.98, 0.13, 27.72) | (0.00, 2.69, -115.64) | (0.32, 1.60, 0.32) | TreeGW_ root1b |
| TreeGW_11 | cyl | (2.37, 0.85, 28.14) | (0.00, -63.01, -117.96) | (0.58, 2.26, 0.58) | TreeGW_ root2a |
| TreeGW_12 | cyl | (3.01, 0.13, 29.39) | (0.00, -63.01, -115.64) | (0.32, 1.60, 0.32) | TreeGW_ root2b |
| TreeGW_13 | cyl | (1.87, 0.85, 27.98) | (0.00, -151.28, -117.96) | (0.58, 2.26, 0.58) | TreeGW_ root3a |
| TreeGW_14 | cyl | (0.64, 0.13, 28.66) | (0.00, -151.28, -115.64) | (0.32, 1.60, 0.32) | TreeGW_ root3b |
| TreeGW_15 | cyl | (1.88, 0.85, 27.60) | (0.00, 147.27, -117.96) | (0.58, 2.26, 0.58) | TreeGW_ root4a |
| TreeGW_16 | cyl | (0.70, 0.13, 26.84) | (0.00, 147.27, -115.64) | (0.32, 1.60, 0.32) | TreeGW_ root4b |
| TreeGW_17 | cyl | (2.32, 0.85, 27.44) | (0.00, 70.92, -117.96) | (0.58, 2.26, 0.58) | TreeGW_ root5a |
| TreeGW_18 | cyl | (2.78, 0.13, 26.12) | (0.00, 70.92, -115.64) | (0.32, 1.60, 0.32) | TreeGW_ root5b |
| TreeGW_19 | cyl | (3.26, 10.65, 27.72) | (0.00, 10.00, -44.00) | (0.56, 1.94, 0.56) | TreeGW_crown-in seg1 |
| TreeGW_20 | cyl | (4.27, 11.94, 27.87) | (0.00, -36.43, -36.51) | (0.19, 1.79, 0.19) | TreeGW_crown-in-twig seg1 |
| TreeGW_21 | cone | (4.73, 12.71, 28.20) | (0.00, -27.37, -32.00) | (0.10, 0.40, 0.10) | TreeGW_crown-in-twig tip |
| TreeGW_22 | cyl | (4.38, 11.78, 27.49) | (0.00, 14.03, -48.07) | (0.45, 1.91, 0.45) | TreeGW_crown-in seg2 |
| TreeGW_23 | cyl | (5.64, 12.79, 27.24) | (0.00, 8.20, -57.57) | (0.34, 1.84, 0.34) | TreeGW_crown-in seg3 |
| TreeGW_24 | cyl | (6.41, 13.28, 27.13) | (0.00, 3.06, -51.02) | (0.33, 0.50, 0.33) | TreeGW_crown-in fork |
| TreeGW_25 | cyl | (6.83, 13.72, 26.92) | (0.00, 26.13, -46.79) | (0.21, 1.58, 0.21) | TreeGW_crown-ina seg1 |
| TreeGW_26 | cyl | (7.81, 14.69, 26.43) | (0.00, 27.12, -50.53) | (0.13, 1.53, 0.13) | TreeGW_crown-ina seg2 |
| TreeGW_27 | cone | (8.38, 15.20, 26.13) | (0.00, 34.50, -63.36) | (0.09, 0.40, 0.09) | TreeGW_crown-ina tip |
| TreeGW_28 | cyl | (6.76, 13.60, 27.25) | (0.00, -19.93, -49.19) | (0.17, 1.20, 0.17) | TreeGW_crown-inb seg1 |
| TreeGW_29 | cyl | (7.50, 14.37, 27.51) | (0.00, -18.72, -41.48) | (0.10, 1.16, 0.10) | TreeGW_crown-inb seg2 |
| TreeGW_30 | cone | (7.90, 14.86, 27.65) | (0.00, -22.10, -32.02) | (0.09, 0.40, 0.09) | TreeGW_crown-inb tip |
| TreeGW_31 | cyl | (2.48, 10.57, 27.89) | (0.00, -165.00, -44.00) | (0.49, 1.63, 0.49) | TreeGW_crown-out seg1 |
| TreeGW_32 | cyl | (1.66, 11.69, 27.90) | (0.00, 152.68, -29.74) | (0.17, 1.49, 0.17) | TreeGW_crown-out-twig seg1 |
| TreeGW_33 | cone | (1.30, 12.39, 27.72) | (0.00, 163.54, -32.00) | (0.09, 0.40, 0.09) | TreeGW_crown-out-twig tip |
| TreeGW_34 | cyl | (1.64, 11.60, 28.10) | (0.00, -168.05, -34.39) | (0.39, 1.61, 0.39) | TreeGW_crown-out seg2 |
| TreeGW_35 | cyl | (0.89, 12.74, 28.18) | (0.00, 177.74, -32.21) | (0.29, 1.54, 0.29) | TreeGW_crown-out seg3 |
| TreeGW_36 | cyl | (0.48, 13.39, 28.17) | (0.00, -167.44, -44.67) | (0.29, 0.50, 0.29) | TreeGW_crown-out fork |
| TreeGW_37 | cyl | (0.20, 13.75, 28.37) | (0.00, -143.89, -44.02) | (0.19, 1.25, 0.19) | TreeGW_crown-outa seg1 |
| TreeGW_38 | cyl | (-0.41, 14.53, 28.93) | (0.00, -130.64, -49.90) | (0.11, 1.21, 0.11) | TreeGW_crown-outa seg2 |
| TreeGW_39 | cone | (-0.73, 14.96, 29.33) | (0.00, -114.82, -55.31) | (0.09, 0.40, 0.09) | TreeGW_crown-outa tip |
| TreeGW_40 | cyl | (0.14, 13.63, 28.07) | (0.00, 163.84, -55.46) | (0.15, 1.05, 0.15) | TreeGW_crown-outb seg1 |
| TreeGW_41 | cyl | (-0.67, 14.13, 27.93) | (0.00, 178.07, -63.59) | (0.09, 1.02, 0.09) | TreeGW_crown-outb seg2 |
| TreeGW_42 | cone | (-1.19, 14.38, 27.92) | (0.00, -174.18, -67.30) | (0.09, 0.40, 0.09) | TreeGW_crown-outb tip |
| TreeGW_43 | cyl | (2.85, 8.02, 27.48) | (0.00, 70.00, -64.00) | (0.45, 1.54, 0.45) | TreeGW_front seg1 |
| TreeGW_44 | cyl | (3.31, 8.54, 26.41) | (0.00, 61.56, -68.86) | (0.36, 1.52, 0.36) | TreeGW_front seg2 |
| TreeGW_45 | cyl | (3.92, 9.08, 25.41) | (0.00, 55.32, -60.65) | (0.27, 1.46, 0.27) | TreeGW_front seg3 |
| TreeGW_46 | cyl | (4.28, 9.43, 24.88) | (0.00, 67.13, -53.78) | (0.27, 0.50, 0.27) | TreeGW_front fork |
| TreeGW_47 | cyl | (4.27, 9.75, 24.52) | (0.00, 91.46, -48.92) | (0.17, 1.18, 0.17) | TreeGW_fronta seg1 |
| TreeGW_48 | cyl | (4.15, 10.39, 23.67) | (0.00, 104.37, -58.61) | (0.11, 1.14, 0.11) | TreeGW_fronta seg2 |
| TreeGW_49 | cone | (4.01, 10.71, 23.15) | (0.00, 114.80, -67.53) | (0.09, 0.40, 0.09) | TreeGW_fronta tip |
| TreeGW_50 | cyl | (4.54, 9.60, 24.65) | (0.00, 41.66, -64.46) | (0.14, 0.96, 0.14) | TreeGW_frontb seg1 |
| TreeGW_51 | cyl | (5.16, 10.01, 24.17) | (0.00, 33.00, -59.11) | (0.08, 0.92, 0.08) | TreeGW_frontb seg2 |
| TreeGW_52 | cone | (5.54, 10.27, 23.94) | (0.00, 21.92, -69.41) | (0.09, 0.40, 0.09) | TreeGW_frontb tip |
| TreeGW_53 | cyl | (3.09, 5.33, 27.78) | (0.00, -8.00, -76.00) | (0.47, 1.69, 0.47) | TreeGW_low-in seg1 |
| TreeGW_54 | cyl | (4.43, 5.59, 28.07) | (0.00, -18.32, -84.72) | (0.38, 1.66, 0.38) | TreeGW_low-in seg2 |
| TreeGW_55 | cyl | (5.82, 5.66, 28.38) | (0.00, -4.63, -91.11) | (0.28, 1.60, 0.28) | TreeGW_low-in seg3 |
| TreeGW_56 | cyl | (6.61, 5.64, 28.44) | (0.00, -7.37, -103.01) | (0.28, 0.50, 0.28) | TreeGW_low-in fork |
| TreeGW_57 | cyl | (7.13, 5.58, 28.35) | (0.00, 9.64, -96.43) | (0.18, 1.29, 0.18) | TreeGW_low-ina seg1 |
| TreeGW_58 | cyl | (8.29, 5.40, 28.13) | (0.00, 12.39, -100.90) | (0.11, 1.25, 0.11) | TreeGW_low-ina seg2 |
| TreeGW_59 | cone | (8.95, 5.28, 27.97) | (0.00, 25.43, -93.67) | (0.09, 0.40, 0.09) | TreeGW_low-ina tip |
| TreeGW_60 | cyl | (6.93, 5.53, 28.68) | (0.00, -36.74, -105.46) | (0.14, 1.02, 0.14) | TreeGW_low-inb seg1 |
| TreeGW_61 | cyl | (7.66, 5.24, 29.20) | (0.00, -34.94, -111.30) | (0.09, 0.98, 0.09) | TreeGW_low-inb seg2 |
| TreeGW_62 | cone | (8.08, 5.04, 29.50) | (0.00, -39.88, -109.27) | (0.09, 0.40, 0.09) | TreeGW_low-inb tip |
| TreeGE_01 | cyl | (37.70, 1.09, 27.87) | (0.00, -144.46, -4.92) | (1.90, 3.99, 1.90) | TreeGE_ trunk seg1 |
| TreeGE_02 | cyl | (37.48, 3.63, 27.85) | (0.00, 138.24, -8.22) | (1.55, 3.94, 1.55) | TreeGE_ trunk seg2 |
| TreeGE_03 | cyl | (37.59, 2.60, 27.95) | (0.00, 138.24, -8.22) | (1.83, 1.71, 1.83) | TreeGE_ trunk kink1 |
| TreeGE_04 | cyl | (37.22, 6.29, 27.78) | (0.00, -136.40, -6.36) | (1.22, 3.65, 1.22) | TreeGE_ trunk seg3 |
| TreeGE_05 | cyl | (37.31, 5.20, 27.70) | (0.00, -136.40, -6.36) | (1.44, 1.34, 1.44) | TreeGE_ trunk kink2 |
| TreeGE_06 | cyl | (37.02, 8.84, 27.86) | (0.00, 150.26, -4.80) | (0.90, 3.17, 0.90) | TreeGE_ trunk seg4 |
| TreeGE_07 | cyl | (37.10, 7.80, 27.90) | (0.00, 150.26, -4.80) | (1.06, 0.99, 1.06) | TreeGE_ trunk kink3 |
| TreeGE_08 | cone | (37.80, 0.62, 27.80) | (0.00, 0.00, -0.00) | (3.00, 1.70, 3.00) | TreeGE_ root flare skirt |
| TreeGE_09 | cyl | (38.17, 0.85, 27.86) | (0.00, -8.38, -117.96) | (0.58, 2.26, 0.58) | TreeGE_ root1a |
| TreeGE_10 | cyl | (39.56, 0.13, 28.06) | (0.00, -8.38, -115.64) | (0.32, 1.60, 0.32) | TreeGE_ root1b |
| TreeGE_11 | cyl | (37.96, 0.85, 28.14) | (0.00, -64.73, -117.96) | (0.58, 2.26, 0.58) | TreeGE_ root2a |
| TreeGE_12 | cyl | (38.56, 0.13, 29.41) | (0.00, -64.73, -115.64) | (0.32, 1.60, 0.32) | TreeGE_ root2b |
| TreeGE_13 | cyl | (37.54, 0.85, 28.08) | (0.00, -133.22, -117.96) | (0.58, 2.26, 0.58) | TreeGE_ root3a |
| TreeGE_14 | cyl | (36.58, 0.13, 29.10) | (0.00, -133.22, -115.64) | (0.32, 1.60, 0.32) | TreeGE_ root3b |
| TreeGE_15 | cyl | (37.50, 0.85, 27.57) | (0.00, 142.38, -117.96) | (0.58, 2.26, 0.58) | TreeGE_ root4a |
| TreeGE_16 | cyl | (36.39, 0.13, 26.71) | (0.00, 142.38, -115.64) | (0.32, 1.60, 0.32) | TreeGE_ root4b |
| TreeGE_17 | cyl | (37.85, 0.85, 27.43) | (0.00, 81.93, -117.96) | (0.58, 2.26, 0.58) | TreeGE_ root5a |
| TreeGE_18 | cyl | (38.05, 0.13, 26.04) | (0.00, 81.93, -115.64) | (0.32, 1.60, 0.32) | TreeGE_ root5b |
| TreeGE_19 | cyl | (36.49, 10.65, 27.88) | (0.00, -170.00, -44.00) | (0.56, 1.94, 0.56) | TreeGE_crown-in seg1 |
| TreeGE_20 | cyl | (35.59, 11.83, 28.50) | (0.00, -114.98, -49.38) | (0.19, 1.79, 0.19) | TreeGE_crown-in-twig seg1 |
| TreeGE_21 | cone | (35.27, 12.44, 29.16) | (0.00, -129.61, -58.40) | (0.10, 0.40, 0.10) | TreeGE_crown-in-twig tip |
| TreeGE_22 | cyl | (35.37, 11.80, 27.99) | (0.00, 179.97, -45.33) | (0.45, 1.91, 0.45) | TreeGE_crown-in seg2 |
| TreeGE_23 | cyl | (34.15, 12.88, 27.89) | (0.00, 169.23, -54.13) | (0.34, 1.84, 0.34) | TreeGE_crown-in seg3 |
| TreeGE_24 | cyl | (33.42, 13.41, 27.75) | (0.00, 174.94, -65.12) | (0.33, 0.50, 0.33) | TreeGE_crown-in fork |
| TreeGE_25 | cyl | (32.93, 13.67, 27.92) | (0.00, -160.99, -63.48) | (0.21, 1.44, 0.21) | TreeGE_crown-ina seg1 |
| TreeGE_26 | cyl | (31.84, 14.18, 28.43) | (0.00, -147.58, -71.88) | (0.13, 1.39, 0.13) | TreeGE_crown-ina seg2 |
| TreeGE_27 | cone | (31.24, 14.41, 28.82) | (0.00, -149.50, -74.81) | (0.09, 0.40, 0.09) | TreeGE_crown-ina tip |
| TreeGE_28 | cyl | (33.03, 13.52, 27.41) | (0.00, 139.15, -77.90) | (0.17, 1.27, 0.17) | TreeGE_crown-inb seg1 |
| TreeGE_29 | cyl | (32.27, 13.81, 26.57) | (0.00, 123.72, -73.89) | (0.10, 1.23, 0.10) | TreeGE_crown-inb seg2 |
| TreeGE_30 | cone | (31.92, 14.00, 26.03) | (0.00, 115.94, -67.34) | (0.09, 0.40, 0.09) | TreeGE_crown-inb tip |
| TreeGE_31 | cyl | (37.27, 10.57, 27.71) | (0.00, 15.00, -44.00) | (0.49, 1.63, 0.49) | TreeGE_crown-out seg1 |
| TreeGE_32 | cyl | (38.21, 11.57, 27.80) | (0.00, -32.22, -48.25) | (0.17, 1.49, 0.17) | TreeGE_crown-out-twig seg1 |
| TreeGE_33 | cone | (38.71, 12.10, 28.13) | (0.00, -41.23, -48.88) | (0.09, 0.40, 0.09) | TreeGE_crown-out-twig tip |
| TreeGE_34 | cyl | (38.16, 11.52, 27.38) | (0.00, 27.59, -46.77) | (0.39, 1.61, 0.39) | TreeGE_crown-out seg2 |
| TreeGE_35 | cyl | (39.07, 12.46, 26.98) | (0.00, 18.73, -47.07) | (0.29, 1.54, 0.29) | TreeGE_crown-out seg3 |
| TreeGE_36 | cyl | (39.61, 12.98, 26.80) | (0.00, 30.85, -38.53) | (0.29, 0.50, 0.29) | TreeGE_crown-out fork |
| TreeGE_37 | cyl | (39.78, 13.44, 26.59) | (0.00, 49.60, -30.73) | (0.19, 1.31, 0.19) | TreeGE_crown-outa seg1 |
| TreeGE_38 | cyl | (40.24, 14.47, 26.16) | (0.00, 35.33, -32.00) | (0.11, 1.27, 0.11) | TreeGE_crown-outa seg2 |
| TreeGE_39 | cone | (40.54, 15.06, 25.95) | (0.00, 44.32, -34.14) | (0.09, 0.40, 0.09) | TreeGE_crown-outa tip |
| TreeGE_40 | cyl | (39.86, 13.28, 26.77) | (0.00, 6.06, -40.23) | (0.15, 0.97, 0.15) | TreeGE_crown-outb seg1 |
| TreeGE_41 | cyl | (40.49, 13.90, 26.78) | (0.00, -8.25, -52.42) | (0.09, 0.94, 0.09) | TreeGE_crown-outb seg2 |
| TreeGE_42 | cone | (40.91, 14.21, 26.84) | (0.00, -8.12, -64.51) | (0.09, 0.40, 0.09) | TreeGE_crown-outb tip |
| TreeGE_43 | cyl | (36.95, 8.02, 28.32) | (0.00, -110.00, -64.00) | (0.45, 1.54, 0.45) | TreeGE_front seg1 |
| TreeGE_44 | cyl | (36.60, 8.65, 29.37) | (0.00, -105.46, -54.25) | (0.36, 1.52, 0.36) | TreeGE_front seg2 |
| TreeGE_45 | cyl | (36.42, 9.48, 30.34) | (0.00, -93.23, -44.58) | (0.27, 1.46, 0.27) | TreeGE_front seg3 |
| TreeGE_46 | cyl | (36.39, 10.00, 30.85) | (0.00, -106.19, -41.75) | (0.27, 0.50, 0.27) | TreeGE_front fork |
| TreeGE_47 | cyl | (36.39, 10.36, 31.11) | (0.00, -90.22, -36.21) | (0.17, 1.12, 0.17) | TreeGE_fronta seg1 |
| TreeGE_48 | cyl | (36.42, 11.13, 31.78) | (0.00, -83.77, -47.10) | (0.11, 1.08, 0.11) | TreeGE_fronta seg2 |
| TreeGE_49 | cone | (36.46, 11.54, 32.21) | (0.00, -94.76, -39.05) | (0.09, 0.40, 0.09) | TreeGE_fronta tip |
| TreeGE_50 | cyl | (36.20, 10.28, 31.05) | (0.00, -132.82, -43.73) | (0.14, 0.96, 0.14) | TreeGE_frontb seg1 |
| TreeGE_51 | cyl | (35.84, 10.91, 31.54) | (0.00, -118.81, -45.66) | (0.08, 0.93, 0.08) | TreeGE_frontb seg2 |
| TreeGE_52 | cone | (35.65, 11.28, 31.87) | (0.00, -127.15, -41.27) | (0.09, 0.40, 0.09) | TreeGE_frontb tip |
| TreeGE_53 | cyl | (36.77, 5.33, 27.62) | (0.00, 172.00, -76.00) | (0.47, 1.69, 0.47) | TreeGE_low-in seg1 |
| TreeGE_54 | cyl | (35.40, 5.55, 27.58) | (0.00, -172.86, -88.81) | (0.38, 1.66, 0.38) | TreeGE_low-in seg2 |
| TreeGE_55 | cyl | (34.02, 5.67, 27.89) | (0.00, -159.68, -80.55) | (0.28, 1.60, 0.28) | TreeGE_low-in seg3 |
| TreeGE_56 | cyl | (33.28, 5.80, 28.16) | (0.00, -147.31, -84.58) | (0.28, 0.50, 0.28) | TreeGE_low-in fork |
| TreeGE_57 | cyl | (33.00, 5.86, 28.59) | (0.00, -123.12, -83.49) | (0.18, 1.27, 0.18) | TreeGE_low-ina seg1 |
| TreeGE_58 | cyl | (32.30, 5.89, 29.52) | (0.00, -131.82, -94.51) | (0.11, 1.22, 0.11) | TreeGE_low-ina seg2 |
| TreeGE_59 | cone | (31.87, 5.82, 30.02) | (0.00, -121.08, -106.94) | (0.09, 0.40, 0.09) | TreeGE_low-ina tip |
| TreeGE_60 | cyl | (32.86, 5.76, 28.15) | (0.00, 178.44, -94.84) | (0.14, 1.04, 0.14) | TreeGE_low-inb seg1 |
| TreeGE_61 | cyl | (31.90, 5.75, 28.16) | (0.00, -177.69, -85.27) | (0.09, 1.01, 0.09) | TreeGE_low-inb seg2 |
| TreeGE_62 | cone | (31.34, 5.80, 28.17) | (0.00, 175.53, -84.44) | (0.09, 0.40, 0.09) | TreeGE_low-inb tip |

## Appendix — script CSV (name,kind,px,py,pz,rx,ry,rz,d,len,d)

```
TreeL_01,cyl,6.71, 0.89, 25.86,0.00, -146.31, -4.95,2.35, 3.60, 2.35
TreeL_02,cyl,6.74, 2.91, 25.84,0.00, 36.03, -10.06,2.00, 4.04, 2.00
TreeL_03,cyl,6.62, 2.10, 25.92,0.00, 36.03, -10.06,2.36, 2.20, 2.36
TreeL_04,cyl,7.07, 5.20, 25.72,0.00, -16.86, -8.91,1.72, 3.69, 1.72
TreeL_05,cyl,6.95, 4.40, 25.68,0.00, -16.86, -8.91,2.03, 1.89, 2.03
TreeL_06,cyl,7.33, 7.45, 25.67,0.00, 63.43, -8.10,1.45, 3.45, 1.45
TreeL_07,cyl,7.28, 6.60, 25.78,0.00, 63.43, -8.10,1.71, 1.59, 1.71
TreeL_08,cyl,7.60, 9.70, 25.52,0.00, -6.63, -11.13,1.18, 3.25, 1.18
TreeL_09,cyl,7.42, 8.80, 25.50,0.00, -6.63, -11.13,1.39, 1.30, 1.39
TreeL_10,cyl,7.98, 11.84, 25.44,0.00, 39.81, -11.05,0.92, 2.82, 0.92
TreeL_11,cyl,7.85, 11.00, 25.55,0.00, 39.81, -11.05,1.09, 1.01, 1.09
TreeL_12,cone,6.80, 0.62, 25.80,0.00, 0.00, -0.00,3.00, 1.70, 3.00
TreeL_13,cyl,7.33, 0.82, 25.81,0.00, -1.59, -113.18,0.58, 2.55, 0.58
TreeL_14,cyl,9.04, 0.11, 25.86,0.00, -1.59, -111.16,0.32, 1.85, 0.32
TreeL_15,cyl,6.99, 0.82, 26.30,0.00, -69.35, -113.18,0.58, 2.55, 0.58
TreeL_16,cyl,7.59, 0.11, 27.90,0.00, -69.35, -111.16,0.32, 1.85, 0.32
TreeL_17,cyl,6.37, 0.82, 26.11,0.00, -144.42, -113.18,0.58, 2.55, 0.58
TreeL_18,cyl,4.98, 0.11, 27.10,0.00, -144.42, -111.16,0.32, 1.85, 0.32
TreeL_19,cyl,6.35, 0.82, 25.52,0.00, 147.62, -113.18,0.58, 2.55, 0.58
TreeL_20,cyl,4.91, 0.11, 24.60,0.00, 147.62, -111.16,0.32, 1.85, 0.32
TreeL_21,cyl,6.88, 0.82, 25.28,0.00, 81.39, -113.18,0.58, 2.55, 0.58
TreeL_22,cyl,7.14, 0.11, 23.59,0.00, 81.39, -111.16,0.32, 1.85, 0.32
TreeL_23,cyl,8.64, 13.48, 25.25,0.00, 6.00, -46.00,0.71, 2.23, 0.71
TreeL_24,cyl,9.70, 14.91, 24.75,0.00, 57.24, -36.42,0.24, 2.03, 0.24
TreeL_25,cone,10.06, 15.79, 24.22,0.00, 48.93, -35.83,0.13, 0.50, 0.13
TreeL_26,cyl,9.95, 14.69, 24.97,0.00, 20.61, -50.71,0.57, 2.20, 0.57
TreeL_27,cyl,11.27, 15.82, 24.36,0.00, 30.98, -55.44,0.42, 2.10, 0.42
TreeL_28,cyl,12.01, 16.41, 23.91,0.00, 15.52, -61.64,0.41, 0.50, 0.41
TreeL_29,cyl,12.47, 16.73, 23.60,0.00, 34.17, -59.67,0.28, 1.64, 0.28
TreeL_30,cyl,13.55, 17.47, 22.90,0.00, 31.61, -60.75,0.19, 1.59, 0.19
TreeL_31,cyl,14.14, 17.86, 22.54,0.00, 28.35, -64.97,0.17, 0.50, 0.17
TreeL_32,cyl,14.62, 18.19, 22.02,0.00, 47.12, -64.87,0.09, 1.72, 0.09
TreeL_33,cone,15.19, 18.58, 21.41,0.00, 44.49, -65.80,0.09, 0.40, 0.09
TreeL_34,cyl,14.77, 18.05, 22.60,0.00, -5.57, -72.85,0.07, 1.44, 0.07
TreeL_35,cone,15.51, 18.29, 22.67,0.00, -1.78, -68.52,0.09, 0.40, 0.09
TreeL_36,cyl,12.50, 16.62, 23.97,0.00, -7.11, -67.48,0.22, 1.35, 0.22
TreeL_37,cyl,13.64, 17.05, 24.10,0.00, -5.58, -71.62,0.15, 1.31, 0.15
TreeL_38,cyl,14.26, 17.26, 24.16,0.00, 8.29, -73.06,0.13, 0.50, 0.13
TreeL_39,cyl,14.83, 17.53, 23.87,0.00, 27.28, -66.59,0.07, 1.51, 0.07
TreeL_40,cone,15.49, 17.85, 23.51,0.00, 42.58, -74.27,0.09, 0.40, 0.09
TreeL_41,cyl,14.80, 17.31, 24.34,0.00, -18.48, -84.14,0.06, 1.22, 0.06
TreeL_42,cone,15.42, 17.38, 24.57,0.00, -33.96, -86.77,0.09, 0.40, 0.09
TreeL_43,cyl,7.67, 13.48, 25.40,0.00, -168.00, -46.00,0.60, 2.10, 0.60
TreeL_44,cyl,6.68, 14.72, 26.12,0.00, -114.14, -49.75,0.20, 1.93, 0.20
TreeL_45,cone,6.35, 15.39, 26.83,0.00, -124.58, -42.90,0.11, 0.42, 0.11
TreeL_46,cyl,6.50, 14.73, 25.73,0.00, -158.82, -41.39,0.48, 2.07, 0.48
TreeL_47,cyl,5.52, 16.13, 26.18,0.00, -148.19, -32.62,0.36, 1.98, 0.36
TreeL_48,cyl,5.07, 16.96, 26.47,0.00, -145.00, -32.00,0.35, 0.50, 0.35
TreeL_49,cyl,4.89, 17.49, 26.75,0.00, -122.10, -31.91,0.24, 1.55, 0.24
TreeL_50,cyl,4.57, 18.70, 27.42,0.00, -107.77, -32.00,0.16, 1.51, 0.16
TreeL_51,cyl,4.45, 19.34, 27.80,0.00, -114.11, -32.41,0.15, 0.50, 0.15
TreeL_52,cyl,4.42, 20.05, 28.17,0.00, -94.88, -27.28,0.08, 1.73, 0.08
TreeL_53,cone,4.37, 20.88, 28.59,0.00, -110.67, -32.00,0.09, 0.40, 0.09
TreeL_54,cyl,4.17, 19.85, 28.02,0.00, -142.12, -34.84,0.06, 1.35, 0.06
TreeL_55,cone,3.83, 20.45, 28.28,0.00, -139.80, -41.36,0.09, 0.40, 0.09
TreeL_56,cyl,4.73, 17.31, 26.49,0.00, -175.57, -44.11,0.18, 1.20, 0.18
TreeL_57,cyl,3.96, 18.07, 26.58,0.00, -171.74, -47.80,0.13, 1.17, 0.13
TreeL_58,cyl,3.53, 18.46, 26.64,0.00, -170.94, -47.84,0.11, 0.50, 0.11
TreeL_59,cyl,3.17, 18.91, 26.82,0.00, -152.59, -42.15,0.06, 1.30, 0.06
TreeL_60,cone,2.75, 19.44, 27.04,0.00, -151.37, -42.76,0.09, 0.40, 0.09
TreeL_61,cyl,3.17, 18.75, 26.47,0.00, 154.90, -53.77,0.05, 1.06, 0.05
TreeL_62,cone,2.74, 19.10, 26.26,0.00, 143.30, -59.14,0.09, 0.40, 0.09
TreeL_63,cyl,8.30, 13.37, 24.84,0.00, 72.00, -52.00,0.53, 1.85, 0.53
TreeL_64,cyl,8.31, 14.46, 23.72,0.00, 116.50, -43.22,0.18, 1.71, 0.18
TreeL_65,cone,8.02, 15.13, 23.17,0.00, 131.51, -36.45,0.10, 0.40, 0.10
TreeL_66,cyl,8.62, 14.30, 23.65,0.00, 79.60, -55.10,0.42, 1.83, 0.42
TreeL_67,cyl,8.83, 15.23, 22.41,0.00, 81.26, -51.55,0.31, 1.75, 0.31
TreeL_68,cyl,8.93, 15.77, 21.73,0.00, 80.74, -58.09,0.31, 0.50, 0.31
TreeL_69,cyl,8.83, 16.12, 21.23,0.00, 101.85, -55.74,0.21, 1.50, 0.21
TreeL_70,cyl,8.60, 16.85, 20.07,0.00, 100.85, -61.46,0.14, 1.47, 0.14
TreeL_71,cyl,8.47, 17.20, 19.44,0.00, 100.72, -61.74,0.13, 0.50, 0.13
TreeL_72,cyl,8.14, 17.61, 18.89,0.00, 121.12, -57.51,0.07, 1.64, 0.07
TreeL_73,cone,7.77, 18.09, 18.25,0.00, 109.09, -51.08,0.09, 0.40, 0.09
TreeL_74,cyl,8.54, 17.46, 18.96,0.00, 82.53, -62.12,0.05, 1.19, 0.05
TreeL_75,cone,8.63, 17.76, 18.39,0.00, 68.24, -63.95,0.09, 0.40, 0.09
TreeL_76,cyl,9.22, 16.02, 21.45,0.00, 43.73, -57.98,0.16, 1.14, 0.16
TreeL_77,cyl,9.93, 16.55, 20.90,0.00, 30.44, -62.56,0.11, 1.11, 0.11
TreeL_78,cone,10.41, 16.82, 20.63,0.00, 23.40, -69.13,0.09, 0.40, 0.09
TreeL_79,cyl,8.13, 9.01, 25.32,0.00, 14.00, -74.00,0.56, 2.21, 0.56
TreeL_80,cyl,9.57, 9.73, 24.41,0.00, 57.77, -61.70,0.19, 2.06, 0.19
TreeL_81,cone,10.09, 10.24, 23.61,0.00, 44.75, -68.89,0.10, 0.40, 0.10
TreeL_82,cyl,9.86, 9.59, 24.85,0.00, 17.09, -69.56,0.45, 2.18, 0.45
TreeL_83,cyl,11.55, 10.29, 24.34,0.00, 16.67, -66.42,0.34, 2.10, 0.34
TreeL_84,cyl,12.47, 10.71, 24.06,0.00, 10.50, -76.84,0.33, 0.50, 0.33
TreeL_85,cyl,13.08, 10.88, 23.78,0.00, 24.87, -76.43,0.22, 1.67, 0.22
TreeL_86,cyl,14.36, 11.24, 23.01,0.00, 38.29, -76.49,0.15, 1.63, 0.15
TreeL_87,cyl,14.99, 11.43, 22.52,0.00, 27.59, -78.29,0.14, 0.50, 0.14
TreeL_88,cyl,15.52, 11.68, 22.00,0.00, 43.89, -70.97,0.07, 1.69, 0.07
TreeL_89,cone,16.15, 11.97, 21.42,0.00, 29.90, -82.96,0.09, 0.40, 0.09
TreeL_90,cyl,15.69, 11.57, 22.48,0.00, 2.92, -78.98,0.06, 1.53, 0.06
TreeL_91,cone,16.50, 11.73, 22.45,0.00, -8.32, -72.25,0.09, 0.40, 0.09
TreeL_92,cyl,13.07, 10.73, 24.24,0.00, -16.47, -88.08,0.17, 1.46, 0.17
TreeL_93,cyl,14.33, 10.78, 24.74,0.00, -28.03, -87.99,0.12, 1.43, 0.12
TreeL_94,cyl,14.96, 10.81, 25.08,0.00, -43.38, -91.31,0.11, 0.50, 0.11
TreeL_95,cyl,15.61, 10.80, 25.43,0.00, -28.45, -90.77,0.06, 1.58, 0.06
TreeL_96,cone,16.36, 10.78, 25.84,0.00, -30.24, -99.78,0.09, 0.40, 0.09
TreeL_97,cyl,15.23, 10.79, 25.65,0.00, -64.44, -91.25,0.04, 1.35, 0.04
TreeL_98,cone,15.54, 10.77, 26.32,0.00, -69.44, -97.97,0.09, 0.40, 0.09
TreeL_99,cyl,7.79, 11.26, 24.96,0.00, 96.00, -66.00,0.50, 1.90, 0.50
TreeL_100,cyl,7.70, 11.98, 23.52,0.00, 89.38, -60.26,0.40, 1.88, 0.40
TreeL_101,cyl,7.83, 12.85, 22.15,0.00, 78.31, -54.30,0.30, 1.81, 0.30
TreeL_102,cyl,7.98, 13.38, 21.43,0.00, 67.70, -63.21,0.29, 0.50, 0.29
TreeL_103,cyl,8.00, 13.68, 20.89,0.00, 86.93, -60.66,0.20, 1.49, 0.20
TreeL_104,cyl,8.04, 14.45, 19.75,0.00, 89.48, -50.84,0.13, 1.46, 0.13
TreeL_105,cyl,8.05, 14.91, 19.18,0.00, 76.08, -41.06,0.12, 0.50, 0.12
TreeL_106,cyl,7.99, 15.48, 18.74,0.00, 97.23, -38.21,0.06, 1.55, 0.06
TreeL_107,cone,7.94, 16.14, 18.23,0.00, 85.83, -34.08,0.09, 0.40, 0.09
TreeL_108,cyl,8.32, 15.31, 18.89,0.00, 46.84, -44.69,0.05, 1.21, 0.05
TreeL_109,cone,8.64, 15.79, 18.56,0.00, 45.09, -36.19,0.09, 0.40, 0.09
TreeL_110,cyl,8.30, 13.56, 21.18,0.00, 38.19, -66.19,0.15, 1.10, 0.15
TreeL_111,cyl,8.96, 13.95, 20.53,0.00, 51.37, -68.36,0.10, 1.07, 0.10
TreeL_112,cone,9.31, 14.17, 20.10,0.00, 47.51, -73.21,0.09, 0.40, 0.09
TreeL_113,cyl,6.75, 6.80, 25.63,0.00, 164.00, -70.00,0.47, 1.75, 0.47
TreeL_114,cyl,5.43, 7.31, 25.20,0.00, 159.69, -69.29,0.38, 1.73, 0.38
TreeL_115,cyl,4.14, 7.93, 24.74,0.00, 160.94, -60.94,0.28, 1.66, 0.28
TreeL_116,cyl,3.46, 8.33, 24.51,0.00, 175.66, -53.96,0.28, 0.50, 0.28
TreeL_117,cyl,3.08, 8.68, 24.65,0.00, -159.14, -49.03,0.19, 1.31, 0.19
TreeL_118,cyl,2.24, 9.51, 24.93,0.00, -164.83, -44.52,0.13, 1.28, 0.13
TreeL_119,cyl,1.81, 9.96, 25.04,0.00, -170.98, -51.50,0.11, 0.50, 0.11
TreeL_120,cyl,1.43, 10.37, 25.28,0.00, -147.93, -48.13,0.06, 1.30, 0.06
TreeL_121,cone,0.98, 10.84, 25.56,0.00, -155.78, -47.97,0.09, 0.40, 0.09
TreeL_122,cyl,1.49, 10.25, 24.88,0.00, 153.07, -51.39,0.05, 0.99, 0.05
TreeL_123,cone,1.11, 10.60, 24.69,0.00, 157.81, -43.89,0.09, 0.40, 0.09
TreeL_124,cyl,3.15, 8.60, 24.32,0.00, 148.61, -52.80,0.15, 1.08, 0.15
TreeL_125,cyl,2.49, 9.23, 23.92,0.00, 148.50, -48.56,0.10, 1.06, 0.10
TreeL_126,cone,2.13, 9.63, 23.68,0.00, 139.11, -39.87,0.09, 0.40, 0.09
TreeR_01,cyl,33.32, 0.81, 25.73,0.00, 32.47, -6.47,2.50, 3.44, 2.50
TreeR_02,cyl,33.34, 2.58, 25.74,0.00, -135.00, -9.18,2.12, 3.93, 2.12
TreeR_03,cyl,33.42, 1.90, 25.66,0.00, -135.00, -9.18,2.50, 2.33, 2.50
TreeR_04,cyl,33.07, 4.79, 25.84,0.00, 150.64, -9.47,1.80, 3.76, 1.80
TreeR_05,cyl,33.18, 4.00, 25.90,0.00, 150.64, -9.47,2.12, 1.98, 2.12
TreeR_06,cyl,32.80, 7.04, 25.81,0.00, -124.82, -7.26,1.50, 3.49, 1.50
TreeR_07,cyl,32.86, 6.20, 25.72,0.00, -124.82, -7.26,1.77, 1.65, 1.77
TreeR_08,cyl,32.57, 9.24, 25.81,0.00, 132.44, -12.73,1.24, 3.21, 1.24
TreeR_09,cyl,32.70, 8.40, 25.95,0.00, 132.44, -12.73,1.46, 1.36, 1.46
TreeR_10,cyl,32.24, 11.28, 25.70,0.00, -142.85, -12.29,0.98, 2.78, 0.98
TreeR_11,cyl,32.38, 10.50, 25.60,0.00, -142.85, -12.29,1.16, 1.08, 1.16
TreeR_12,cone,33.20, 0.62, 25.80,0.00, 0.00, -0.00,3.00, 1.70, 3.00
TreeR_13,cyl,33.80, 0.81, 25.72,0.00, 7.92, -111.32,0.58, 2.71, 0.58
TreeR_14,cyl,35.65, 0.11, 25.46,0.00, 7.92, -109.44,0.32, 1.97, 0.32
TreeR_15,cyl,33.47, 0.81, 26.35,0.00, -63.86, -111.32,0.58, 2.71, 0.58
TreeR_16,cyl,34.29, 0.11, 28.02,0.00, -63.86, -109.44,0.32, 1.97, 0.32
TreeR_17,cyl,32.74, 0.81, 26.20,0.00, -139.30, -111.32,0.58, 2.71, 0.58
TreeR_18,cyl,31.33, 0.11, 27.41,0.00, -139.30, -109.44,0.32, 1.97, 0.32
TreeR_19,cyl,32.64, 0.81, 25.57,0.00, 157.91, -111.32,0.58, 2.71, 0.58
TreeR_20,cyl,30.91, 0.11, 24.87,0.00, 157.91, -109.44,0.32, 1.97, 0.32
TreeR_21,cyl,33.33, 0.81, 25.20,0.00, 78.08, -111.32,0.58, 2.71, 0.58
TreeR_22,cyl,33.71, 0.11, 23.38,0.00, 78.08, -109.44,0.32, 1.97, 0.32
TreeR_23,cyl,31.51, 12.85, 25.79,0.00, 174.00, -50.00,0.74, 2.32, 0.74
TreeR_24,cyl,30.29, 14.29, 25.34,0.00, 133.27, -35.80,0.25, 2.11, 0.25
TreeR_25,cone,29.83, 15.20, 24.84,0.00, 125.33, -46.63,0.14, 0.52, 0.14
TreeR_26,cyl,30.15, 14.13, 25.58,0.00, 165.93, -43.07,0.59, 2.28, 0.59
TreeR_27,cyl,28.76, 15.42, 25.38,0.00, 179.07, -53.67,0.44, 2.18, 0.44
TreeR_28,cyl,27.89, 16.07, 25.37,0.00, -175.79, -61.15,0.44, 0.50, 0.44
TreeR_29,cyl,27.40, 16.47, 25.60,0.00, -154.59, -53.40,0.29, 1.73, 0.29
TreeR_30,cyl,26.31, 17.35, 26.28,0.00, -139.95, -59.23,0.20, 1.68, 0.20
TreeR_31,cyl,25.76, 17.77, 26.75,0.00, -149.51, -71.35,0.18, 0.50, 0.18
TreeR_32,cyl,25.21, 18.18, 27.35,0.00, -132.63, -63.61,0.09, 1.98, 0.09
TreeR_33,cone,24.57, 18.64, 28.05,0.00, -127.83, -73.39,0.09, 0.40, 0.09
TreeR_34,cyl,25.14, 17.88, 26.70,0.00, 175.34, -79.99,0.07, 1.38, 0.07
TreeR_35,cone,24.41, 18.02, 26.64,0.00, 176.77, -72.68,0.09, 0.40, 0.09
TreeR_36,cyl,27.50, 16.32, 25.14,0.00, 149.29, -61.31,0.23, 1.32, 0.23
TreeR_37,cyl,26.54, 16.82, 24.67,0.00, 159.53, -69.43,0.16, 1.28, 0.16
TreeR_38,cyl,25.97, 17.05, 24.46,0.00, 166.67, -79.49,0.14, 0.50, 0.14
TreeR_39,cyl,25.36, 17.16, 24.46,0.00, -179.18, -79.08,0.07, 1.37, 0.07
TreeR_40,cone,24.63, 17.31, 24.49,0.00, -166.56, -71.98,0.09, 0.40, 0.09
TreeR_41,cyl,25.55, 17.06, 24.15,0.00, 144.62, -88.50,0.06, 1.14, 0.06
TreeR_42,cone,25.04, 17.06, 23.78,0.00, 129.40, -101.44,0.09, 0.40, 0.09
TreeR_43,cyl,32.47, 12.84, 25.95,0.00, -14.00, -44.00,0.54, 1.90, 0.54
TreeR_44,cyl,33.35, 14.03, 26.57,0.00, -61.39, -45.58,0.18, 1.75, 0.18
TreeR_45,cone,33.67, 14.69, 27.15,0.00, -69.67, -39.05,0.10, 0.40, 0.10
TreeR_46,cyl,33.54, 13.93, 26.34,0.00, -27.08, -50.61,0.43, 1.87, 0.43
TreeR_47,cyl,34.61, 15.00, 26.86,0.00, -23.93, -44.69,0.33, 1.79, 0.33
TreeR_48,cyl,35.19, 15.63, 27.11,0.00, -37.73, -36.52,0.32, 0.50, 0.32
TreeR_49,cyl,35.50, 16.21, 27.17,0.00, -11.14, -28.86,0.21, 1.58, 0.21
TreeR_50,cyl,36.20, 17.46, 27.39,0.00, -24.42, -32.00,0.15, 1.54, 0.15
TreeR_51,cyl,36.57, 18.12, 27.56,0.00, -8.82, -41.29,0.13, 0.50, 0.13
TreeR_52,cyl,37.10, 18.76, 27.44,0.00, 12.54, -39.90,0.07, 1.81, 0.07
TreeR_53,cone,37.70, 19.50, 27.30,0.00, 22.18, -40.97,0.09, 0.40, 0.09
TreeR_54,cyl,36.92, 18.65, 27.83,0.00, -37.63, -39.60,0.05, 1.47, 0.05
TreeR_55,cone,37.32, 19.26, 28.14,0.00, -32.86, -47.25,0.09, 0.40, 0.09
TreeR_56,cyl,35.27, 15.93, 27.42,0.00, -75.36, -47.97,0.17, 1.08, 0.17
TreeR_57,cyl,35.48, 16.63, 28.08,0.00, -67.74, -40.75,0.11, 1.05, 0.11
TreeR_58,cone,35.64, 17.07, 28.43,0.00, -55.95, -44.82,0.09, 0.40, 0.09
TreeR_59,cyl,32.01, 12.81, 26.24,0.00, -96.00, -44.00,0.50, 1.74, 0.50
TreeR_60,cyl,32.21, 13.99, 27.08,0.00, -43.17, -32.57,0.17, 1.60, 0.17
TreeR_61,cone,32.54, 14.71, 27.41,0.00, -52.97, -33.34,0.09, 0.40, 0.09
TreeR_62,cyl,31.96, 13.77, 27.30,0.00, -88.07, -53.63,0.40, 1.71, 0.40
TreeR_63,cyl,32.09, 14.69, 28.44,0.00, -76.96, -48.17,0.30, 1.64, 0.30
TreeR_64,cyl,32.23, 15.24, 29.03,0.00, -82.84, -39.91,0.29, 0.50, 0.29
TreeR_65,cyl,32.40, 15.68, 29.28,0.00, -54.75, -34.69,0.20, 1.32, 0.20
TreeR_66,cyl,32.75, 16.63, 29.94,0.00, -70.20, -42.19,0.13, 1.29, 0.13
TreeR_67,cyl,32.89, 17.11, 30.35,0.00, -67.68, -32.20,0.12, 0.50, 0.12
TreeR_68,cyl,33.08, 17.73, 30.56,0.00, -49.72, -24.67,0.06, 1.46, 0.06
TreeR_69,cone,33.30, 18.44, 30.82,0.00, -34.98, -32.00,0.09, 0.40, 0.09
TreeR_70,cyl,32.81, 17.51, 30.69,0.00, -103.46, -41.10,0.05, 1.15, 0.05
TreeR_71,cone,32.72, 17.98, 31.10,0.00, -88.94, -44.69,0.09, 0.40, 0.09
TreeR_72,cyl,32.12, 15.58, 29.30,0.00, -111.68, -40.12,0.15, 1.10, 0.15
TreeR_73,cyl,31.95, 16.39, 29.88,0.00, -98.77, -32.56,0.10, 1.07, 0.10
TreeR_74,cone,31.90, 16.89, 30.19,0.00, -103.81, -33.32,0.09, 0.40, 0.09
TreeR_75,cyl,31.94, 8.54, 25.73,0.00, 164.00, -80.00,0.60, 2.33, 0.60
TreeR_76,cyl,30.04, 9.00, 25.79,0.00, -155.09, -73.40,0.20, 2.17, 0.20
TreeR_77,cone,29.04, 9.34, 26.25,0.00, -151.90, -70.18,0.11, 0.42, 0.11
TreeR_78,cyl,30.04, 8.88, 25.29,0.00, 171.18, -80.04,0.48, 2.30, 0.48
TreeR_79,cyl,28.11, 9.22, 24.88,0.00, 163.68, -81.01,0.36, 2.22, 0.36
TreeR_80,cyl,27.06, 9.39, 24.57,0.00, 160.49, -76.03,0.35, 0.50, 0.35
TreeR_81,cyl,26.37, 9.62, 24.57,0.00, 179.36, -71.19,0.24, 1.76, 0.24
TreeR_82,cyl,24.83, 10.09, 24.41,0.00, 168.07, -75.83,0.16, 1.72, 0.16
TreeR_83,cyl,24.01, 10.30, 24.23,0.00, 179.04, -77.60,0.15, 0.50, 0.15
TreeR_84,cyl,23.20, 10.56, 24.45,0.00, -165.53, -72.70,0.08, 1.89, 0.08
TreeR_85,cone,22.27, 10.87, 24.67,0.00, -175.89, -63.52,0.09, 0.40, 0.09
TreeR_86,cyl,23.30, 10.38, 23.99,0.00, 160.86, -83.97,0.06, 1.62, 0.06
TreeR_87,cone,22.49, 10.47, 23.70,0.00, 152.56, -86.36,0.09, 0.40, 0.09
TreeR_88,cyl,26.67, 9.45, 24.04,0.00, 126.03, -84.50,0.18, 1.55, 0.18
TreeR_89,cyl,25.88, 9.60, 22.84,0.00, 120.46, -83.38,0.13, 1.52, 0.13
TreeR_90,cyl,25.49, 9.69, 22.19,0.00, 108.10, -92.54,0.11, 0.50, 0.11
TreeR_91,cyl,24.98, 9.77, 21.53,0.00, 127.76, -84.96,0.06, 1.78, 0.06
TreeR_92,cone,24.40, 9.86, 20.78,0.00, 132.18, -76.74,0.09, 0.40, 0.09
TreeR_93,cyl,25.57, 9.62, 21.51,0.00, 83.86, -95.77,0.05, 1.45, 0.05
TreeR_94,cone,25.65, 9.54, 20.73,0.00, 85.88, -95.44,0.09, 0.40, 0.09
TreeR_95,cyl,33.19, 6.40, 25.19,0.00, 58.00, -72.00,0.51, 1.94, 0.51
TreeR_96,cyl,33.93, 6.95, 23.82,0.00, 67.30, -69.05,0.41, 1.92, 0.41
TreeR_97,cyl,34.51, 7.46, 22.35,0.00, 69.68, -76.04,0.30, 1.85, 0.30
TreeR_98,cyl,34.82, 7.68, 21.51,0.00, 73.70, -68.56,0.30, 0.50, 0.30
TreeR_99,cyl,34.76, 7.96, 20.96,0.00, 96.84, -63.69,0.20, 1.48, 0.20
TreeR_100,cyl,34.57, 8.55, 19.74,0.00, 100.36, -64.91,0.14, 1.45, 0.14
TreeR_101,cyl,34.46, 8.86, 19.09,0.00, 94.92, -75.64,0.12, 0.50, 0.12
TreeR_102,cyl,34.16, 9.06, 18.47,0.00, 115.23, -73.79,0.06, 1.54, 0.06
TreeR_103,cone,33.84, 9.29, 17.74,0.00, 99.50, -70.46,0.09, 0.40, 0.09
TreeR_104,cyl,34.74, 9.04, 18.53,0.00, 63.50, -73.69,0.05, 1.39, 0.05
TreeR_105,cone,35.06, 9.26, 17.89,0.00, 63.13, -63.80,0.09, 0.40, 0.09
TreeR_106,cyl,35.24, 7.76, 21.26,0.00, 30.79, -81.32,0.16, 1.18, 0.16
TreeR_107,cyl,36.16, 7.88, 20.69,0.00, 32.92, -85.74,0.11, 1.15, 0.11
TreeR_108,cone,36.69, 7.93, 20.34,0.00, 40.01, -90.07,0.09, 0.40, 0.09
TreeR_109,cyl,33.67, 4.12, 25.97,0.00, -8.00, -76.00,0.45, 1.57, 0.45
TreeR_110,cyl,34.92, 4.36, 26.25,0.00, -19.51, -85.56,0.36, 1.55, 0.36
TreeR_111,cyl,36.12, 4.35, 26.80,0.00, -32.20, -96.66,0.27, 1.49, 0.27
TreeR_112,cyl,36.74, 4.26, 27.20,0.00, -38.83, -104.27,0.27, 0.50, 0.27
TreeR_113,cyl,37.18, 4.16, 27.30,0.00, -13.26, -103.02,0.18, 1.14, 0.18
TreeR_114,cyl,38.17, 3.94, 27.54,0.00, -14.69, -101.61,0.12, 1.12, 0.12
TreeR_115,cyl,38.70, 3.82, 27.68,0.00, -19.00, -99.15,0.11, 0.50, 0.11
TreeR_116,cyl,39.22, 3.78, 27.70,0.00, -2.33, -94.64,0.06, 1.15, 0.06
TreeR_117,cone,39.85, 3.73, 27.74,0.00, -10.36, -91.97,0.09, 0.40, 0.09
TreeR_118,cyl,38.99, 3.75, 27.96,0.00, -43.39, -100.36,0.05, 0.90, 0.05
TreeR_119,cone,39.37, 3.67, 28.29,0.00, -27.72, -94.27,0.09, 0.40, 0.09
TreeR_120,cyl,36.92, 4.14, 27.57,0.00, -65.38, -106.81,0.14, 1.04, 0.14
TreeR_121,cyl,37.19, 3.84, 28.44,0.00, -80.53, -109.64,0.10, 1.02, 0.10
TreeR_122,cone,37.28, 3.66, 28.97,0.00, -80.79, -102.02,0.09, 0.40, 0.09
TreeGW_01,cyl,2.27, 1.09, 27.87,0.00, -45.00, -4.04,1.90, 3.98, 1.90
TreeGW_02,cyl,2.43, 3.63, 27.85,0.00, 51.34, -7.02,1.55, 3.94, 1.55
TreeGW_03,cyl,2.35, 2.60, 27.95,0.00, 51.34, -7.02,1.83, 1.71, 1.83
TreeGW_04,cyl,2.61, 6.29, 27.78,0.00, -53.13, -5.49,1.22, 3.65, 1.22
TreeGW_05,cyl,2.55, 5.20, 27.70,0.00, -53.13, -5.49,1.44, 1.34, 1.44
TreeGW_06,cyl,2.75, 8.84, 27.86,0.00, 38.66, -3.82,0.90, 3.17, 0.90
TreeGW_07,cyl,2.70, 7.80, 27.90,0.00, 38.66, -3.82,1.06, 0.99, 1.06
TreeGW_08,cone,2.20, 0.62, 27.80,0.00, 0.00, -0.00,3.00, 1.70, 3.00
TreeGW_09,cyl,2.58, 0.85, 27.78,0.00, 2.69, -117.96,0.58, 2.26, 0.58
TreeGW_10,cyl,3.98, 0.13, 27.72,0.00, 2.69, -115.64,0.32, 1.60, 0.32
TreeGW_11,cyl,2.37, 0.85, 28.14,0.00, -63.01, -117.96,0.58, 2.26, 0.58
TreeGW_12,cyl,3.01, 0.13, 29.39,0.00, -63.01, -115.64,0.32, 1.60, 0.32
TreeGW_13,cyl,1.87, 0.85, 27.98,0.00, -151.28, -117.96,0.58, 2.26, 0.58
TreeGW_14,cyl,0.64, 0.13, 28.66,0.00, -151.28, -115.64,0.32, 1.60, 0.32
TreeGW_15,cyl,1.88, 0.85, 27.60,0.00, 147.27, -117.96,0.58, 2.26, 0.58
TreeGW_16,cyl,0.70, 0.13, 26.84,0.00, 147.27, -115.64,0.32, 1.60, 0.32
TreeGW_17,cyl,2.32, 0.85, 27.44,0.00, 70.92, -117.96,0.58, 2.26, 0.58
TreeGW_18,cyl,2.78, 0.13, 26.12,0.00, 70.92, -115.64,0.32, 1.60, 0.32
TreeGW_19,cyl,3.26, 10.65, 27.72,0.00, 10.00, -44.00,0.56, 1.94, 0.56
TreeGW_20,cyl,4.27, 11.94, 27.87,0.00, -36.43, -36.51,0.19, 1.79, 0.19
TreeGW_21,cone,4.73, 12.71, 28.20,0.00, -27.37, -32.00,0.10, 0.40, 0.10
TreeGW_22,cyl,4.38, 11.78, 27.49,0.00, 14.03, -48.07,0.45, 1.91, 0.45
TreeGW_23,cyl,5.64, 12.79, 27.24,0.00, 8.20, -57.57,0.34, 1.84, 0.34
TreeGW_24,cyl,6.41, 13.28, 27.13,0.00, 3.06, -51.02,0.33, 0.50, 0.33
TreeGW_25,cyl,6.83, 13.72, 26.92,0.00, 26.13, -46.79,0.21, 1.58, 0.21
TreeGW_26,cyl,7.81, 14.69, 26.43,0.00, 27.12, -50.53,0.13, 1.53, 0.13
TreeGW_27,cone,8.38, 15.20, 26.13,0.00, 34.50, -63.36,0.09, 0.40, 0.09
TreeGW_28,cyl,6.76, 13.60, 27.25,0.00, -19.93, -49.19,0.17, 1.20, 0.17
TreeGW_29,cyl,7.50, 14.37, 27.51,0.00, -18.72, -41.48,0.10, 1.16, 0.10
TreeGW_30,cone,7.90, 14.86, 27.65,0.00, -22.10, -32.02,0.09, 0.40, 0.09
TreeGW_31,cyl,2.48, 10.57, 27.89,0.00, -165.00, -44.00,0.49, 1.63, 0.49
TreeGW_32,cyl,1.66, 11.69, 27.90,0.00, 152.68, -29.74,0.17, 1.49, 0.17
TreeGW_33,cone,1.30, 12.39, 27.72,0.00, 163.54, -32.00,0.09, 0.40, 0.09
TreeGW_34,cyl,1.64, 11.60, 28.10,0.00, -168.05, -34.39,0.39, 1.61, 0.39
TreeGW_35,cyl,0.89, 12.74, 28.18,0.00, 177.74, -32.21,0.29, 1.54, 0.29
TreeGW_36,cyl,0.48, 13.39, 28.17,0.00, -167.44, -44.67,0.29, 0.50, 0.29
TreeGW_37,cyl,0.20, 13.75, 28.37,0.00, -143.89, -44.02,0.19, 1.25, 0.19
TreeGW_38,cyl,-0.41, 14.53, 28.93,0.00, -130.64, -49.90,0.11, 1.21, 0.11
TreeGW_39,cone,-0.73, 14.96, 29.33,0.00, -114.82, -55.31,0.09, 0.40, 0.09
TreeGW_40,cyl,0.14, 13.63, 28.07,0.00, 163.84, -55.46,0.15, 1.05, 0.15
TreeGW_41,cyl,-0.67, 14.13, 27.93,0.00, 178.07, -63.59,0.09, 1.02, 0.09
TreeGW_42,cone,-1.19, 14.38, 27.92,0.00, -174.18, -67.30,0.09, 0.40, 0.09
TreeGW_43,cyl,2.85, 8.02, 27.48,0.00, 70.00, -64.00,0.45, 1.54, 0.45
TreeGW_44,cyl,3.31, 8.54, 26.41,0.00, 61.56, -68.86,0.36, 1.52, 0.36
TreeGW_45,cyl,3.92, 9.08, 25.41,0.00, 55.32, -60.65,0.27, 1.46, 0.27
TreeGW_46,cyl,4.28, 9.43, 24.88,0.00, 67.13, -53.78,0.27, 0.50, 0.27
TreeGW_47,cyl,4.27, 9.75, 24.52,0.00, 91.46, -48.92,0.17, 1.18, 0.17
TreeGW_48,cyl,4.15, 10.39, 23.67,0.00, 104.37, -58.61,0.11, 1.14, 0.11
TreeGW_49,cone,4.01, 10.71, 23.15,0.00, 114.80, -67.53,0.09, 0.40, 0.09
TreeGW_50,cyl,4.54, 9.60, 24.65,0.00, 41.66, -64.46,0.14, 0.96, 0.14
TreeGW_51,cyl,5.16, 10.01, 24.17,0.00, 33.00, -59.11,0.08, 0.92, 0.08
TreeGW_52,cone,5.54, 10.27, 23.94,0.00, 21.92, -69.41,0.09, 0.40, 0.09
TreeGW_53,cyl,3.09, 5.33, 27.78,0.00, -8.00, -76.00,0.47, 1.69, 0.47
TreeGW_54,cyl,4.43, 5.59, 28.07,0.00, -18.32, -84.72,0.38, 1.66, 0.38
TreeGW_55,cyl,5.82, 5.66, 28.38,0.00, -4.63, -91.11,0.28, 1.60, 0.28
TreeGW_56,cyl,6.61, 5.64, 28.44,0.00, -7.37, -103.01,0.28, 0.50, 0.28
TreeGW_57,cyl,7.13, 5.58, 28.35,0.00, 9.64, -96.43,0.18, 1.29, 0.18
TreeGW_58,cyl,8.29, 5.40, 28.13,0.00, 12.39, -100.90,0.11, 1.25, 0.11
TreeGW_59,cone,8.95, 5.28, 27.97,0.00, 25.43, -93.67,0.09, 0.40, 0.09
TreeGW_60,cyl,6.93, 5.53, 28.68,0.00, -36.74, -105.46,0.14, 1.02, 0.14
TreeGW_61,cyl,7.66, 5.24, 29.20,0.00, -34.94, -111.30,0.09, 0.98, 0.09
TreeGW_62,cone,8.08, 5.04, 29.50,0.00, -39.88, -109.27,0.09, 0.40, 0.09
TreeGE_01,cyl,37.70, 1.09, 27.87,0.00, -144.46, -4.92,1.90, 3.99, 1.90
TreeGE_02,cyl,37.48, 3.63, 27.85,0.00, 138.24, -8.22,1.55, 3.94, 1.55
TreeGE_03,cyl,37.59, 2.60, 27.95,0.00, 138.24, -8.22,1.83, 1.71, 1.83
TreeGE_04,cyl,37.22, 6.29, 27.78,0.00, -136.40, -6.36,1.22, 3.65, 1.22
TreeGE_05,cyl,37.31, 5.20, 27.70,0.00, -136.40, -6.36,1.44, 1.34, 1.44
TreeGE_06,cyl,37.02, 8.84, 27.86,0.00, 150.26, -4.80,0.90, 3.17, 0.90
TreeGE_07,cyl,37.10, 7.80, 27.90,0.00, 150.26, -4.80,1.06, 0.99, 1.06
TreeGE_08,cone,37.80, 0.62, 27.80,0.00, 0.00, -0.00,3.00, 1.70, 3.00
TreeGE_09,cyl,38.17, 0.85, 27.86,0.00, -8.38, -117.96,0.58, 2.26, 0.58
TreeGE_10,cyl,39.56, 0.13, 28.06,0.00, -8.38, -115.64,0.32, 1.60, 0.32
TreeGE_11,cyl,37.96, 0.85, 28.14,0.00, -64.73, -117.96,0.58, 2.26, 0.58
TreeGE_12,cyl,38.56, 0.13, 29.41,0.00, -64.73, -115.64,0.32, 1.60, 0.32
TreeGE_13,cyl,37.54, 0.85, 28.08,0.00, -133.22, -117.96,0.58, 2.26, 0.58
TreeGE_14,cyl,36.58, 0.13, 29.10,0.00, -133.22, -115.64,0.32, 1.60, 0.32
TreeGE_15,cyl,37.50, 0.85, 27.57,0.00, 142.38, -117.96,0.58, 2.26, 0.58
TreeGE_16,cyl,36.39, 0.13, 26.71,0.00, 142.38, -115.64,0.32, 1.60, 0.32
TreeGE_17,cyl,37.85, 0.85, 27.43,0.00, 81.93, -117.96,0.58, 2.26, 0.58
TreeGE_18,cyl,38.05, 0.13, 26.04,0.00, 81.93, -115.64,0.32, 1.60, 0.32
TreeGE_19,cyl,36.49, 10.65, 27.88,0.00, -170.00, -44.00,0.56, 1.94, 0.56
TreeGE_20,cyl,35.59, 11.83, 28.50,0.00, -114.98, -49.38,0.19, 1.79, 0.19
TreeGE_21,cone,35.27, 12.44, 29.16,0.00, -129.61, -58.40,0.10, 0.40, 0.10
TreeGE_22,cyl,35.37, 11.80, 27.99,0.00, 179.97, -45.33,0.45, 1.91, 0.45
TreeGE_23,cyl,34.15, 12.88, 27.89,0.00, 169.23, -54.13,0.34, 1.84, 0.34
TreeGE_24,cyl,33.42, 13.41, 27.75,0.00, 174.94, -65.12,0.33, 0.50, 0.33
TreeGE_25,cyl,32.93, 13.67, 27.92,0.00, -160.99, -63.48,0.21, 1.44, 0.21
TreeGE_26,cyl,31.84, 14.18, 28.43,0.00, -147.58, -71.88,0.13, 1.39, 0.13
TreeGE_27,cone,31.24, 14.41, 28.82,0.00, -149.50, -74.81,0.09, 0.40, 0.09
TreeGE_28,cyl,33.03, 13.52, 27.41,0.00, 139.15, -77.90,0.17, 1.27, 0.17
TreeGE_29,cyl,32.27, 13.81, 26.57,0.00, 123.72, -73.89,0.10, 1.23, 0.10
TreeGE_30,cone,31.92, 14.00, 26.03,0.00, 115.94, -67.34,0.09, 0.40, 0.09
TreeGE_31,cyl,37.27, 10.57, 27.71,0.00, 15.00, -44.00,0.49, 1.63, 0.49
TreeGE_32,cyl,38.21, 11.57, 27.80,0.00, -32.22, -48.25,0.17, 1.49, 0.17
TreeGE_33,cone,38.71, 12.10, 28.13,0.00, -41.23, -48.88,0.09, 0.40, 0.09
TreeGE_34,cyl,38.16, 11.52, 27.38,0.00, 27.59, -46.77,0.39, 1.61, 0.39
TreeGE_35,cyl,39.07, 12.46, 26.98,0.00, 18.73, -47.07,0.29, 1.54, 0.29
TreeGE_36,cyl,39.61, 12.98, 26.80,0.00, 30.85, -38.53,0.29, 0.50, 0.29
TreeGE_37,cyl,39.78, 13.44, 26.59,0.00, 49.60, -30.73,0.19, 1.31, 0.19
TreeGE_38,cyl,40.24, 14.47, 26.16,0.00, 35.33, -32.00,0.11, 1.27, 0.11
TreeGE_39,cone,40.54, 15.06, 25.95,0.00, 44.32, -34.14,0.09, 0.40, 0.09
TreeGE_40,cyl,39.86, 13.28, 26.77,0.00, 6.06, -40.23,0.15, 0.97, 0.15
TreeGE_41,cyl,40.49, 13.90, 26.78,0.00, -8.25, -52.42,0.09, 0.94, 0.09
TreeGE_42,cone,40.91, 14.21, 26.84,0.00, -8.12, -64.51,0.09, 0.40, 0.09
TreeGE_43,cyl,36.95, 8.02, 28.32,0.00, -110.00, -64.00,0.45, 1.54, 0.45
TreeGE_44,cyl,36.60, 8.65, 29.37,0.00, -105.46, -54.25,0.36, 1.52, 0.36
TreeGE_45,cyl,36.42, 9.48, 30.34,0.00, -93.23, -44.58,0.27, 1.46, 0.27
TreeGE_46,cyl,36.39, 10.00, 30.85,0.00, -106.19, -41.75,0.27, 0.50, 0.27
TreeGE_47,cyl,36.39, 10.36, 31.11,0.00, -90.22, -36.21,0.17, 1.12, 0.17
TreeGE_48,cyl,36.42, 11.13, 31.78,0.00, -83.77, -47.10,0.11, 1.08, 0.11
TreeGE_49,cone,36.46, 11.54, 32.21,0.00, -94.76, -39.05,0.09, 0.40, 0.09
TreeGE_50,cyl,36.20, 10.28, 31.05,0.00, -132.82, -43.73,0.14, 0.96, 0.14
TreeGE_51,cyl,35.84, 10.91, 31.54,0.00, -118.81, -45.66,0.08, 0.93, 0.08
TreeGE_52,cone,35.65, 11.28, 31.87,0.00, -127.15, -41.27,0.09, 0.40, 0.09
TreeGE_53,cyl,36.77, 5.33, 27.62,0.00, 172.00, -76.00,0.47, 1.69, 0.47
TreeGE_54,cyl,35.40, 5.55, 27.58,0.00, -172.86, -88.81,0.38, 1.66, 0.38
TreeGE_55,cyl,34.02, 5.67, 27.89,0.00, -159.68, -80.55,0.28, 1.60, 0.28
TreeGE_56,cyl,33.28, 5.80, 28.16,0.00, -147.31, -84.58,0.28, 0.50, 0.28
TreeGE_57,cyl,33.00, 5.86, 28.59,0.00, -123.12, -83.49,0.18, 1.27, 0.18
TreeGE_58,cyl,32.30, 5.89, 29.52,0.00, -131.82, -94.51,0.11, 1.22, 0.11
TreeGE_59,cone,31.87, 5.82, 30.02,0.00, -121.08, -106.94,0.09, 0.40, 0.09
TreeGE_60,cyl,32.86, 5.76, 28.15,0.00, 178.44, -94.84,0.14, 1.04, 0.14
TreeGE_61,cyl,31.90, 5.75, 28.16,0.00, -177.69, -85.27,0.09, 1.01, 0.09
TreeGE_62,cone,31.34, 5.80, 28.17,0.00, 175.53, -84.44,0.09, 0.40, 0.09```
