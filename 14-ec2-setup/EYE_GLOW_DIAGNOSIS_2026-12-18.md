# Eye Glow Diagnosis — eyes stopped glowing (LJ verdict 2026-12-18 18:40 PST)

LJ checked the Dec 18 yard-fix upload in-app and said the eyes no longer
glow. They were confirmed glowing orange in-app on 2026-12-09 (first
in-app screenshot, viewed by Jett: two glowing yellow-orange square eyes).
This file is records-only diagnosis + an exact verify/restore spec for the
next desktop session. No session was started for this.

## What the records establish

- Eye panes: `EyeWindow_Left_Flat` (17, 7.6, 26.92), scale (2, 2.4, 0.14),
  flat in the wall; `EyeWindow_Right_4Pane` (23, 7.6, 25.3), same scale,
  in the dormer. Source: `ec2-setup/shell-extension/sections/cum6_after_section_6.json`.
  Duplicate-name trap: inactive template pieces `EyeWindow_L` / `EyeWindow_R`
  also exist — assignments must land on the live BuiltWorld panes.
- Material `eyeorange`: base + emission `#FFA63D`, created in the Dec 6
  photo-gate fix run; read ORANGE in Play that night
  (`PHOTO_GATE_VERDICT_2026-12-06.md`), glowing in-app Dec 9.
  **No record anywhere states an emission intensity multiplier.** Every
  source (`texture-phase/TEXTURE_RUNSHEET.md`, `FACADE_DARKNESS_NOTE.md`,
  `TEXTURE_COVERAGE_CHECK_2026-12-17.md`) says only "emissive #FFA63D" —
  i.e. almost certainly emission intensity 1.0, no HDR headroom, no bloom
  in Highrise to sell it. The "glow" was always just a bright orange pane
  against a near-black facade.
- `EyeHalo_Left` (17, 7.6, 26.1) / `EyeHalo_Right` (23, 7.6, 24.6): orange
  point lights `#FF9A2A`, built from cum6 placements (builder-placed, NOT
  Dec 6 additions), recorded intensity 1, range 10 (placement note said
  range ~3.5; the Dec 6 fix set 1/10). They only spill halo onto siding —
  the pane emission is what reads as the eye.
- Dec 6 added lights (different provenance — created in the fix run, then
  reparented by direct scene-file edit): `mouthteethlight` `#FFA63D`
  intensity 8 range 9, world (20, 2.35, 24.05); `keepawaysignlight`
  (15.2, 1.2, 8.0) and `bewaresignlight` (23.4, 1.2, 8.0), `#BFD9FF`
  intensity 2 range 3.
- **Proven Dec 18: `bewaresignlight` is NOT in the live `Room.unity`** —
  only in an older backup. So at least one Dec 6 light never persisted
  into the live scene (or was lost in a later save). `keepawaysignlight`
  and `mouthteethlight` are the same provenance class and must be assumed
  missing until read back. EyeHalo lights are builder-placed cum6 pieces,
  a safer class, but still unverified since Dec 9.
- Every texture run sheet said "do not touch eyeorange panes," and the
  Dec 17 coverage check listed both panes DONE/do-not-touch. No run
  *intended* to touch them. But Dec 17 also produced a proven accident of
  exactly this kind: RoofRearSlab silently picked up MH_ShinglesDark
  during a RoofHole multi-select and had to be restored. Multi-select
  material bleed in that session is documented fact, not speculation.
- Changes between the Dec 9 glowing screenshot and now: S3 porch wood
  (Dec 9–10), S4 trim wood (Dec 10), Dec 17 texture-gap pass (67 pieces,
  incl. `EyeDormerBox_Right` → MH_Siding — the dormer box wrapping the
  right eye pane), roof-slope material fix, Dec 17 lawn session (24
  placeholders deactivated by scene-YAML `m_IsActive` edit; moonlight
  1→1.1), Dec 18 yard fix (FacadeFill_Cold created; edits via Unity
  editor script in batchmode; moon material changed).

## Ranked diagnosis

1. **Eye pane material assignment was silently overwritten** (most likely).
   Dec 17's 67-piece pass assigned materials by multi-select, and that
   same session provably bled a wrong material onto an unintended piece
   (RoofRearSlab). `EyeDormerBox_Right` was in the assignment list; the
   right pane sits inside it with a similar name. If either pane's
   Element 0 is now MH_Siding / MH_TrimWood / Lit instead of `eyeorange`,
   the eye is just a dark lit box — exactly "no longer glows." A
   batchmode-script save on Dec 18 from a stale in-memory scene is the
   same failure family (the Dec 6 camera-restore warning: never save
   stale in-memory values over disk).
2. **`eyeorange` material asset lost its emission** (likely). If the
   material was opened/inspected during any session (precedent: MH_Siding
   inspection on Dec 17 may have set a Detail Inputs Base Map), the
   Emission checkbox/keyword (`_EMISSION`) or emission color could have
   been cleared. Base color alone at #FFA63D under near-zero facade light
   reads dark brown, not glowing. This kills both eyes at once, matching
   a both-eyes verdict.
3. **EyeHalo lights missing/disabled** (possible, partial). Explains loss
   of halo spill, but NOT loss of the pane glow itself — emission is
   self-lit. If LJ's read is "eyes are orange but flat/dead," this plus
   #4 is the cause; if panes are dark, it's #1 or #2.
4. **Contrast erosion, no single break** (contributing). Emission was
   only ever intensity 1.0. Since Dec 9 the surroundings got brighter
   (ambient 0.555 was already in on Dec 9; moonlight +10% Dec 17;
   FacadeFill Dec 18 lifts the wall around the eyes), so the same pane
   reads less like a glow. This alone shouldn't make LJ say "no longer
   glow," but it lowers the margin so any small loss tips it.
5. **Panes deactivated or covered** (unlikely). The Dec 17 deactivation
   list (24 named pieces) contains no eye pieces; nothing was built over
   the facade Dec 18. Check anyway — it's one readback line.
6. **FacadeFill_Cold washing out the emission** (ruled out as a direct
   cause — math below). It can only add light to surrounding surfaces;
   it cannot subtract emission.

## FacadeFill washout math (qualitative, with numbers)

FacadeFill_Cold: point light (20, 6, 16), intensity 6, range 22.
Distance to left pane (17, 7.6, 26.92): √(3² + 1.6² + 10.92²) ≈ 11.4.
To right pane (23, 7.6, 25.3): √(3² + 1.6² + 9.3²) ≈ 9.9.
URP point lights use physical falloff: illuminance ≈ intensity / d²,
further windowed toward range. At the panes that's ≈ 6/130 ≈ 0.046
(left) and ≈ 6/98 ≈ 0.06 (right), before the range window trims it more.
Emission at intensity 1.0 outputs ~1.0 × #FFA63D regardless of lights.
So the fill adds roughly **5%** on top of the pane's own output and
cannot dim, cancel, or color-shift the emission in any visible way.
On the surrounding siding (dark albedo ~0.1–0.2) it adds ~0.005–0.012 —
a slight lift that trims eye-to-wall contrast a little (cause #4), not a
washout. **Do not remove or dim FacadeFill to fix the eyes.** If anything,
the fix is raising emission headroom so the eyes win against every
future lighting change.

## Verification spec — read back FIRST, change nothing until read

In the live scene (`Room.unity`, BuiltWorld instances — mind the inactive
`EyeWindow_L/R` template duplicates):

1. `EyeWindow_Left_Flat`: active? parent? position (17, 7.6, 26.92)?
   MeshRenderer Element 0 material name — must be `eyeorange`.
2. `EyeWindow_Right_4Pane`: same; position (23, 7.6, 25.3); Element 0
   must be `eyeorange`.
3. Scene-file cross-check: count `eyeorange` material GUID references in
   `Room.unity` — expect exactly 2 (the two panes). 0 or 1 confirms
   cause #1 and says which eye lost it.
4. `eyeorange` material asset: shader (URP Lit expected), Base Color
   `#FFA63D`, **Emission checkbox ON**, Emission color hex AND intensity
   multiplier (read the HDR intensity value, not just the swatch),
   Metallic 0, Smoothness value. If Emission is off or color is black →
   cause #2 confirmed.
5. `EyeHalo_Left` / `EyeHalo_Right`: present? active? parent? world
   position (17, 7.6, 26.1) / (23, 7.6, 24.6)? Light component enabled?
   type Point, color `#FF9A2A`, intensity, range — record actuals.
6. `keepawaysignlight`, `bewaresignlight`, `mouthteethlight`: present in
   live scene at all? (beware already proven absent Dec 18.) For any
   present: parent, world position, enabled, color, intensity, range.
7. FacadeFill_Cold readback (20, 6, 16) #BFD9FF int 6 range 22 enabled —
   confirm no drift; Moonlight_Main 1.1 #B9CFEA; ambient 0.555. Record
   only; do not change lighting in the eye-fix pass, so LJ's next shot
   isolates the eye change.

## Restore spec — apply only what's missing/wrong, then read back

- **Panes:** Element 0 = `eyeorange` on both live panes. Nothing else on
  the panes changes (position/scale untouched).
- **`eyeorange` material:** URP Lit; Base Color `#FFA63D`; Emission ON;
  Emission color `#FFA63D` with **intensity multiplier 3.0** (up from the
  unrecorded, presumably 1.0). Rationale: moon disc emission is
  0.35 × #B9CFEA — eyes at 3.0 read ~8× the moon's emission and stay
  the brightest warm thing in frame even with FacadeFill lifting the
  wall; without bloom, 3.0 reads as a strong glow, not a blow-out
  (the Dec 6 white-eye failure was unlit white, a different defect).
  If LJ's shot reads blown to white-yellow, step to 2.0 — one number,
  reversible. Metallic 0; Smoothness 0.5 (match house materials).
  Prefer editing the existing asset so GUID refs stay valid; if the asset
  is gone, recreate as `eyeorange` and reassign both panes.
- **EyeHalo_Left/Right:** if missing/disabled/wrong, restore as point
  lights under BuiltWorld (root-level, world-space positions — do NOT
  parent to panes; Dec 6 parenting is the proven loss path):
  Left (17, 7.6, 26.1), Right (23, 7.6, 24.6), color `#FF9A2A`,
  intensity **2**, range **10**, enabled. (Intensity 2 vs recorded 1:
  halo must now read against FacadeFill-lit siding; range 10 keeps spill
  local to the eye surround. Step back to 1 if LJ sees orange blotches.)
- **`keepawaysignlight`:** recreate if absent — BuiltWorld root, world
  (15.2, 1.2, 8.0), `#BFD9FF`, intensity 2, range 3, enabled.
- **`bewaresignlight`:** known absent — recreate same pattern at
  (23.4, 1.2, 8.0), `#BFD9FF`, intensity 2, range 3, enabled.
  (Sign text size still untouched — LJ's call, separate decision.)
- **`mouthteethlight`:** recreate if absent — BuiltWorld root, world
  (20, 2.35, 24.05), `#FFA63D`, intensity 8, range 9, enabled.
  Teeth material `toothgrey` #54646E: verify 16 scene references while
  in there; reassign only if count is short.
- Save, read back every value above from the saved scene, private
  re-upload to existing Monster House world, no Release/Publish, stop
  and verify EC2 stopped. Visual verdict = LJ's next in-app head-on
  screenshot, viewed — editor proves nothing (no GPU).

## Bottom line for LJ

Most likely the Dec 17 texture pass (or a stale-scene save after it)
knocked the emissive material off the eye panes or zeroed its emission —
that session already proved it could bleed a wrong material onto a
neighbor piece. The new facade fill light is mathematically incapable
of washing the glow out (~5% at the panes). Fix is one short session:
read back panes/material/lights, restore `eyeorange` with emission
intensity 3.0, restore any missing Dec 6 lights (beware sign light is
already proven missing), re-upload private, LJ verdict shot.
