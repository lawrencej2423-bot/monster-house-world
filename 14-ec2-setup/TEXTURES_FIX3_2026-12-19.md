# TEXTURES FIX3 — iteration3 drag-and-drop (2026-12-19)
Texture Manager. Inventory checked first: READY_TO_DRAG had 25 JPGs covering all
categories; only improved V3 variants made, CC0-derivatives of existing CC0 sources,
generator 15-texture-phase/make_fix3.py. READY_TO_DRAG now 31 JPGs + MANIFEST.
Reason: LJ screenshots too dark zoomed in/out — value/contrast lifts, cold palette kept.

| File | Source | Apply to | Settings |
|---|---|---|---|
| MH_SidingV3_Diff_1K.jpg | SidingHiCon | siding/walls (refs5) | base #E8EEF2, emission map 0.20,0.22,0.26 keep |
| MH_BarkV3_Diff_1K.jpg | Bark | all tree pieces | bark refs, cold rim emission keep |
| MH_ShinglesV3_Diff_1K.jpg | Shingles | roof slabs | tiling as current |
| MH_LawnV3_Diff_1K.jpg | LawnGrassV2 | lawn plane | dead brown-olive, dirt patches stay #A68B62 |
| MH_SignWoodV3_Diff_1K.jpg | TrimWood | sign board bodies (not text faces) | text faces MH_SignKeepAway/Beware unchanged, tiling(1,1) |
| MH_ToothV3_Diff_1K.jpg | ToothWoodHi | teeth A/B/C + splinters | grey-blue, emission lift keep |

Desktop: pull repo, copy 15-texture-phase/READY_TO_DRAG/*.jpg -> Unity Assets\Textures\,
swap material maps only (no geometry), sentinel readback refs, private upload proven
GUI route (UPLOAD_RETRY_2026-12-19), Not Now only, cleanup, EC2 stop verified.
Rollback: point maps back to previous files (all retained).
