# Monster House — Yard Reference Push, 2026-12-19 (tonight)

LJ order (2026-12-19 ~00:55 PST): spend the night making the world as
close to the reference picture as possible; Bug Department audits give
before/after. This sheet is the YARD portion. It executes AFTER the
separate +35% world-lighting session (ambient/moonlight/facade fill/
sign+mouth lights; LJ correction: eyes unchanged — eyeorange emission
stays ×3.0, EyeHalos stay intensity 2; the eye lines in
LIGHTING_35_2026-12-19.md are superseded). Sectional build rule: one
section at a time, save + readback gate before the next. Private
re-upload only at the end; NEVER Release/Publish/Portal. No
door/teleport, no games wiring. SpawnPoint stays (20,0,3); camera
Zoom Max 90 / FOV 38 unchanged. EC2 stopped + verified at session end;
never idle on credits.

Evidence viewed for this spec:
- Latest in-app shot 2026-12-19 00:49 PST
  (`workspace/user/files/011C02EF-...-6C364242-....jpg`), steep top-down:
  eyes glow (blown pale — LJ said leave eyes), lawn flat uniform olive,
  walkway a wide smooth pale slab with an oval foreground pad, signs two
  small dark squares on the lawn, right tree trunk thick and straight in
  its lower half with thin straight twigs crossing the roof, root spikes
  reading as stakes at the right base, left tree cropped at frame edge,
  fence barely visible at the bottom edge, sky flat black (moon out of
  frame), facade/teeth still dark (lighting session addresses value).
- Tree close-up 2026-12-18 18:40 PST (`2B7903E9-...jpg`): PRE-v2 state
  (fence-post trunks, stick branches, flat tops, stump cylinders). Use
  only as the "before" the 372-piece v2 was built to kill; do not
  re-diagnose v2 from it.

Reference (DESIGN.md §2 + topic file): film yard = patchy dead
brown-olive lawn lighter/warmer than house shadow, cracked pale concrete
walk with slab joints, bare gnarled trees clawing over roof edges (NO
leaves — correct), KEEP AWAY/BEWARE signs legible from street, picket
fence foreground, storm sky with small blue-silver cloud-veiled moon
behind roofline, cold moonlight, warm glow only eyes/door.

Global method (proven Dec 18): SSM Run Command + Unity Editor batchmode
script as Administrator via scheduled task, section saves + readback
log; upload via autologon console-session fallback
(UPLOAD_FALLBACK_2026-12-18.md). Stored Google/Builder ID login only,
never ask LJ; Administrator password from SSM
`/EC2Rescue/Passwords/i-05a00e41468f1f56b` latest version, never
output/recorded. Backup `Room.unity` → `Room.unity.pre-yardpush.bak`
before Section Y1. Every added piece: BuiltWorld child, MH_BarkV2 or
named material below, active, name prefix `YP_` so rollback = deactivate
all `YP_*` + restore tabled material values. Deactivate, never delete.

Step 0 readback gate (stop on surprise): lighting-session values landed
(ambient 0.749, Moonlight_Main 1.485, FacadeFill_Cold 54, SignLights
2.7, mouthteethlight 10.8, eyeorange emission ×3.0 unchanged); tree v2
372/372 MH_BarkV2 active; lawn plane (20,0.02,15) scale (4,1,3)
MH_LawnGrassV2; walkways 3/3 MH_WalkwayV2; MoonDisc (28,36,62) Ø6
MH_MoonDisc_v2 + MoonVeil_1/2/3 present; sign pieces + fence pieces
listed by name/transform/Element 0 (record actuals — sign/fence names
have duplicate template copies; BuiltWorld instances only, by path).

---

## Y1 — Trees: density and claw silhouette (targeted additions only)

Assessment of v2 from the 00:49 shot: the rebuild fixed taper/forks/
roots on paper (372/372 readback), but in frame the silhouette is still
sparse — twigs read as a few long thin straight sticks crossing the
roof, crown density is low against the sky, lower right trunk still
reads straight/thick, and root-chain tips poke out of the lawn as
isolated stakes. Film trees are dense multi-tier claws. Fix = ADD
secondary twig clusters onto existing v2 limbs; do NOT rebuild trunks,
do NOT move v2 pieces.

Exact approach (deterministic, script-generated, seed 1219):
- For each main tree (L/R) and each grove tree, enumerate active v2
  branch segments with length ≥ 1.2 and diameter ≤ 0.34 (outer limbs).
  From each such segment spawn 2 side twigs at 45% and 75% along its
  axis, azimuth offset ±55°±15° (seeded jitter), elevation +18°±10°
  from parent direction, length 0.9–1.6 (leader) / 0.6–1.0 (lesser),
  diameter 0.10→0.07, each twig = 2 kinked segments (kink 22° at 55%
  length) ending in a 0.09-diameter cylinder tip (cone template proven
  missing Dec 18 — cylinder-tip fallback is the standard now).
- Every twig base buried 0.6× its diameter inside the parent segment;
  knuckle cylinder 1.18× diameter at each kink. Names
  `YP_Twig_<tree>_<parentIndex>_<a|b>_<seg>`.
- Expected additions: main trees ~55–70 pieces each, grove ~30 each;
  hard cap 220 new pieces total — if enumeration exceeds cap, raise the
  parent-length threshold to 1.5 and re-enumerate (report count either
  way). Bounds guard: no tip above y=20.9, inward tips may reach
  x≈16.0/23.0 over roof edges (slightly deeper claw than v2's
  16.5/22.3), front tips z≥17.5 so nothing hangs over the walkway
  centre x 18.5–21.5 below y=6.
- Root stakes: read back root-chain tip positions; any tip ending above
  y=0.12 gets a `YP_RootCap` knuckle (Ø0.22, len 0.3) angled down into
  the lawn so no cut end shows. Cap 12.
- Bark: MH_BarkV2 tint `A89F96` → `B4A99C`, Smoothness 0.2 → 0.15,
  tiling (2,2) → (3,3). Small lift only — the +35% lighting does the
  heavy lifting; do not chase brightness here. Record old values.
- Gate: new-piece count + 10 spot transforms vs generator log, all
  MH_BarkV2, v2 372 still active, bounds guard log clean. Save.

Rollback: deactivate `YP_Twig_*`/`YP_RootCap_*`, restore bark values.

## Y2 — Lawn: patchiness and dead color

Assessment: lawn now reads olive (emission lift worked) but flat and
uniform — one value, no dirt, no dead patches, hard straight edges
against walkway/fence. Film lawn is patchy brown-olive/dirt, uneven.

- Material: MH_LawnGrassV2 tiling (12,9) → (16,12) (finer repeat, less
  smear at avatar scale); emission color (0.115,0.110,0.085) →
  (0.125,0.108,0.078) (warmer/deader, still under the 0.18 cap);
  Smoothness 0.15, Normal Scale 0.35 unchanged. Record old values.
- Dirt patches: 26 flat planes `YP_DirtPatch_01..26`, y=0.035–0.05
  (stagger to avoid z-fight), sizes 2.2×1.6 to 4.5×3.0, seeded
  positions across x 2–38 / z 1–27 EXCLUDING walkway strip x 17.8–22.2
  and sign bases; rotation Y seeded 0–180°. Material `MH_LawnDirtPatch`
  (new): MH_LawnGrassV2 diffuse, Base Color tint `8A7355` (dead dirt
  brown), Smoothness 0.1, Normal Scale 0.25, tiling (2,2), Emission ON
  map=diffuse color (0.085,0.068,0.048) — darker/warmer than lawn so
  patches read as bare earth, not holes.
- Dead-grass tufts: 40 small crossed-plane tufts is NOT available
  (no alpha-tested grass asset staged); instead 24 `YP_DeadTuft`
  clusters = 3 thin cylinders each (Ø0.05, len 0.55, splayed 25°,
  MH_LawnDirtPatch) at seeded lawn spots off-walkway. 72 pieces, cap
  exact. If piece budget is a concern, tufts are first to cut — report.
- Edge breakup: 14 `YP_LawnEdge` thin boxes (1.6×0.06×0.35,
  MH_LawnDirtPatch) along walkway edges x=17.9/22.1, z = 2,5,8,…,23
  alternating sides, slight Y-rotation jitter ±6°, so the lawn/walkway
  seam stops being ruler-straight.
- Gate: 26/26 patches, 24/24 tufts (72 pcs), 14/14 edges read back;
  no patch intersects walkway strip (log check); material values exact.

Rollback: deactivate `YP_DirtPatch_*`/`YP_DeadTuft_*`/`YP_LawnEdge_*`,
restore lawn material values.

## Y3 — Walkway: cracks, joints, value

Assessment: walkway value separation now works (pale vs olive) but it
reads as one smooth poured slab, too clean, and the oval foreground pad
(StreetSidewalk) reads like a UFO landing pad in the shot. Film walk =
cracked concrete slabs with joints and edge wear.

- Slab joints: 8 `YP_Joint` thin boxes (width = walkway width readback
  minus 0.1, 0.03 tall, 0.14 deep) laid across AisleWalkway/
  FrontWalkway_NorthLink at z = 4,7,10,13,16,19,22 and across
  StreetSidewalk at z=1.2; material `MH_WalkwayJoint` (new): base
  `#3A3F42`, Smoothness 0.1, Emission ON color (0.05,0.055,0.06) so
  joints read in shadow without glowing.
- Cracks: 18 `YP_Crack` thin boxes (0.7–1.8 long, 0.02 tall, 0.05
  wide, MH_WalkwayJoint) seeded on walkway surfaces, Y-rotation seeded,
  6 of them in forked pairs. Keep off the exact centre line x=20±0.3
  near spawn z 2–5 (avatar standing zone readability).
- Edge stones: 20 `YP_EdgeStone` short cylinders (Ø0.28, len 0.18,
  MH_WalkwayV2) half-buried along both walkway edges, z spacing ~2.2
  alternating, jitter ±0.15. Reads as broken concrete edging.
- Oval pad: do NOT delete/reshape StreetSidewalk (geometry change =
  LJ decision, flagged below). Mitigate: 2 joints across it (above) +
  4 dirt patches overlapping its rim (from Y2 list, place 4 of the 26
  at pad rim coordinates once pad transform is read back).
- Walkway material: MH_WalkwayV2 tiling (1,1) → (2,4) so concrete
  grain/crack detail in the diffuse reads at avatar scale; emission
  (0.34,0.35,0.37) unchanged (value already right; +35% lighting lifts
  the rest). Record old tiling.
- Gate: joints 8/8, cracks 18/18, stones 20/20, tiling readback.

Rollback: deactivate `YP_Joint_*`/`YP_Crack_*`/`YP_EdgeStone_*`,
restore tiling (1,1).

## Y4 — Moon, veils, storm sky

Assessment: moon out of frame in the 00:49 shot; sky reads flat black,
no storm depth. Current state per records: MoonDisc (28,36,62) Ø6
MH_MoonDisc_v2 (Base `#93A9C2`, Emission `#B9CFEA`×0.35), MoonVeil_1/2/3
cloud pieces, StormCloudLayer_High/Low, StormSkybox, lightning rig
(double-flash 7–18s, yard-side).

- Readback first: MoonDisc transform/material, veils, cloud layers,
  skybox material, lightning script presence. Report actuals; fix only
  drift from tabled values, do not redesign blind.
- Add depth: 4 `YP_StormBank` duplicates of StormCloudLayer_High at
  (6,40,58) scale (16,3.2,1), (34,43,60) (14,2.8,1), (18,46,64)
  (20,3.6,1), (28,33,54) (10,2.0,1) — layered banks behind/around the
  moon so the disc sits IN weather, not on black. Same cloud material;
  if material has emission, halve it on a duplicate `MH_StormBank` so
  banks stay darker than moon. Record which.
- Moon size: keep Ø6 (LJ decision flag below if he wants smaller);
  emission ×0.35 → ×0.30 so eyes (×3.0, untouched) stay brightest
  objects in frame after +35% world lift. Record old value.
- Lightning: verify rig present/active; do NOT change timing/intensity
  tonight (wiring-adjacent; separate decision).
- Gate: banks 4/4 transforms/material, moon values read back.

Rollback: deactivate `YP_StormBank_*`, restore moon emission ×0.35.

## Y5 — Fence, signs, foreground depth

Assessment: fence is a dark strip at the frame's bottom edge; signs are
two unreadable dark squares mid-lawn (backs or unlit faces from this
angle); foreground is empty flat lawn — no depth layers between spawn
and house. Film: picket fence across the front with a gate gap at the
walk, signs planted facing the street, dead shrubs/rocks/fallen
branches giving foreground parallax.

- Signs: read back both sign pieces (name/path/transform/Element 0
  MH_SignWood) + SignLight_Left/Right (15.2,1.2,8.0)/(23.4,1.2,8.0)
  intensity 2.7 post-lighting. Rotate sign faces to face spawn/street
  (−Z, yaw 180°±8° seeded crooked — film signs are crooked), tilt
  roll ±5° opposite directions. Add `YP_SignPost` cylinder (Ø0.12,
  len 1.1, MH_TrimWood) under each sign if post is missing/thin on
  readback. Do NOT enlarge sign text or boards tonight (LJ decision).
- Fence: read back existing fence pieces (MH_PorchWood ×6 per Dec 17
  record). Add foreground picket runs `YP_Picket` boxes
  (0.16×1.05×0.05, MH_PorchWood, slight per-picket yaw/height jitter
  seeded, 2% missing/leaning 12°) along z=0.6 from x=2→17.4 and
  x=22.6→38, spacing 0.55 → ~56 pickets, gate gap at walkway
  x 17.4–22.6. Two horizontal rails per side `YP_FenceRail`
  (length per run, 0.09×0.14, y=0.35/0.8). Cap total fence pieces 62.
  Keep pickets south of spawn sightline centre so spawn view frames
  through the gate.
- Foreground dressing (all seeded, off walkway x 17.8–22.2, off spawn
  disc r=2 at (20,3)): 6 `YP_DeadShrub` (5 splayed thin cylinders
  Ø0.06 len 0.9–1.3, MH_BarkV2) at (6,0,6),(33,0,5),(10,0,14),
  (30,0,15),(4,0,20),(36,0,21); 8 `YP_Rock` squashed cylinders
  (Ø0.5–0.9, len 0.3, MH_WalkwayJoint) seeded; 3 `YP_FallenBranch`
  kinked 2-segment limbs (Ø0.14→0.08, total len ~2.4, MH_BarkV2) lying
  on lawn at (12,0.1,9) yaw 35°, (27,0.1,18) yaw −50°, (15,0.1,21)
  yaw 80°; 5 `YP_LeafPile` flat cylinders (Ø1.4–2.0, len 0.07,
  MH_LawnDirtPatch) seeded near fence/trees.
- Gate: sign transforms/lights read back, pickets+rails count exact,
  dressing counts exact, gate gap clear (no piece x 17.4–22.6 at z<2
  except walkway), spawn disc clear.

Rollback: deactivate all Y5 `YP_*`, restore sign rotations from Step 0
record.

---

## Final sweep + upload

- Counts: Y1 twigs/roots, Y2 26+72+14, Y3 8+18+20, Y4 4, Y5 signs/
  fence/dressing; v2 trees 372 active; eyeorange refs exactly 2;
  SpawnPoint (20,0,3); camera Zoom 90/FOV 38; lighting values as
  Step 0 (this session changes NO light intensities except moon
  emission ×0.30 in Y4).
- Private re-upload to Monster House `6b1a1dc49e1d7fd48f621a9d` via
  autologon fallback; Upload Successful → Not Now only. Report size.
- Cleanup temp scripts/tasks/sentinel, autologon off + DefaultPassword
  deleted readback, stop EC2 + verify Stopped, report time.
- Visual verdict stays UNVERIFIED until LJ's in-app screenshots
  (head-on spawn + zoomed-out) are viewed. No section is "done" on
  readbacks alone.

## LJ-decision flags (do not execute without his word)

1. Sign text/board enlargement for street legibility (standing rule).
2. StreetSidewalk oval pad reshape/narrowing (geometry change).
3. Moon diameter change from Ø6; lightning timing/intensity changes.
4. Camera pitch change if roof peak still clips at Zoom 90/FOV 38.
5. Eye emission ×3.0 blow-out — LJ explicitly said leave eyes
   (2026-12-19); revisit only if he reopens it.
6. Any door/teleport/games/Release/Publish — still gated behind yard
   regularity + viewed facade pass.

Estimate (marked): Y1 ~35 min, Y2 ~25, Y3 ~20, Y4 ~15, Y5 ~30,
upload+cleanup+stop ~30 → ~2.5h desktop, sectional gates included.
