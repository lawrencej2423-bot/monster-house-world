# Asset Inventory — LIVE on-disk verification, 2026-12-05

Prep crew C verification, 2026-12-05 (PST). Checked by listing and
file-typing the actual files on disk. No downloads were made in this
pass, no browser / AWS / Unity session was touched, and nothing
requiring a sign-in was downloaded.

Sources confirmed by LJ on the 2026-12-05 voice call
(`ASSET_SOURCES_LJ.md`): **Sketchfab** and **OpenGameArt**, free only.

## Summary — verified truth

| Source | Status on disk |
|---|---|
| OpenGameArt | **6 / 6 assets FULLY downloaded** — model files present, licenses present. ~21 MB total (21,678,184 B incl. unzipped Poker Pack). No login was needed. |
| Sketchfab previews | **15 / 15 must-have preview images present** (JPG, 1920×1080, all valid JPEG). These are pictures only — **not models**. |
| Sketchfab models | **0 downloaded.** No FBX, GLB, glTF, USDZ or STL anywhere in `assets-downloads/`. All 47 manifest models (15 must-have + 32 nice-to-have) still require LJ's free Sketchfab sign-in at download time. |
| OpenGameArt preview images in `your_files/` | 7 PNGs present (all valid PNG), all derived from the Poker Pack download. The other 5 OGA models are single `.blend` files with **no preview image inside** — no screenshot exists for them on disk. |

Locations checked:
- `~/workspace/your_files/monster-house-assets/` — 22 files, 7.4 MB
- `~/workspace/goals/highrise-world-build/files/monster-house-assets/` — identical 22-file copy (same filenames/sizes)
- `~/workspace/highrise-bot/world-building/assets-downloads/` — 69 files total: 18 `.blend`, 13 `.obj`, 13 `.mtl`, 16 `.png`, 6 `LICENSE.txt`, 1 `.zip`, 2 `.md` (the manifest + OGA log)

---

## 1. Sketchfab previews — PRESENT (images only)

Folder: `~/workspace/your_files/monster-house-assets/` (duplicate copy in
`~/workspace/goals/highrise-world-build/files/monster-house-assets/`)

All 15 are valid JPEG, 1920×1080. One preview per must-have in
`assets-downloads/SKETCHFAB_DOWNLOAD_MANIFEST.md`:

| File | Size | Manifest # | Model |
|---|---|---|---|
| sketchfab-monster-house.jpg | 142 KB | 1 | Haunted House - Halloween Monster House — Arsyuta777 |
| sketchfab-haunted-diorama.jpg | 143 KB | 2 | Haunted House - Animated Halloween Diorama — Arsyuta777 |
| sketchfab-dead-tree-max3dd.jpg | 342 KB | 3 | Dead Tree — MaX3Dd |
| sketchfab-dead-tree-lowpoly.jpg | 131 KB | 4 | Low Poly: Dead Tree — ClintonAbbott.Art |
| sketchfab-broken-planks.jpg | 199 KB | 5 | Broken Wooden Planks \| Game Ready — Skipperino |
| sketchfab-planks-cc0.jpg | 172 KB | 6 | CC0 - Planks broken — plaggy |
| sketchfab-wooden-sign.jpg | 63 KB | 7 | Wooden Sign - Baked Low Poly — JeffK |
| sketchfab-poker-table.jpg | 315 KB | 8 | Stylized Poker Table - Game Asset — Morgan.J |
| sketchfab-blackjack-table.jpg | 48 KB | 9 | Blackjack Table — ddemon26 |
| sketchfab-poker-chips-cards.jpg | 153 KB | 10 | Low Poly Poker Chips & Cards — Designed By Jonathan |
| sketchfab-playing-cards-joker.jpg | 196 KB | 11 | Playing Cards With Joker — SparklingIce5773 |
| sketchfab-pa-speakers.jpg | 59 KB | 12 | PA Speakers Low-Poly — TheGiwi |
| sketchfab-microphone-stand.jpg | 46 KB | 13 | Microphone Stand With Boom Arm — JMGameDev |
| sketchfab-concert-stage.jpg | 163 KB | 14 | Simple Concert Stage — gluttonia |
| sketchfab-vintage-radio.jpg | 301 KB | 15 | Vintage Radio — Fabb's Lab |

**Licenses for Sketchfab models: NOT on disk.** No LICENSE / credit /
attribution file exists in either preview folder. License info lives
only in the manifest (see §3). Per the manifest rule, the exact CC BY
attribution line must be copied from the Sketchfab download popup at
download time — that step has not happened for any model.

**LJ's call-out stands (2026-12-05): none of these previews is the
95% Monster House replica.** The Sketchfab "Haunted House" model is
dressing / reference only — the house structure is built piece by
piece from the 77 facade pieces, per the piece-by-piece build rule.

---

## 2. OpenGameArt — FULLY DOWNLOADED (models + licenses)

Folder: `~/workspace/highrise-bot/world-building/assets-downloads/opengameart/`
Log: `assets-downloads/DOWNLOAD_LOG_OGA.md` — 6/6 OK, 0 failed, 0 login-blocked.

| # | Asset (folder) | Author | License (LICENSE.txt present in folder) | Model file(s) on disk |
|---|---|---|---|---|
| 1 | Poker Pack (`poker-pack/`) | mehrasaur | **CC0** — no attribution required | `poker_pack.zip` (6,543,450 B) + unzipped `dist/`: 13 `.blend` (table, card, 11 chips), 13 `.obj` + 13 `.mtl` pairs (Unity-ready OBJ route), preview PNGs |
| 2 | 3D Spooky Forest Set (`3d-spooky-forest-set/`) | recklessssss (Louis Brady) | **CC-BY 3.0** — credit Louis Brady / Recklessssss Studios | `Witchs_Forest_Assets.blend` (1,693,728 B) |
| 3 | 3 dead trees (`3-dead-trees/`) | p0ss | **CC-BY 3.0** — credit p0ss | `dead_trees.blend` (733,432 B) |
| 4 | Basic Wooden Fence (`basic-wooden-fence/`) | WeaponGuy | **CC0** — no attribution required | `picketfence_0.blend` (444,056 B) |
| 5 | Sign post (`sign-post/`) | cemkalyoncu | **CC-BY 3.0** — credit cemkalyoncu | `Sign_post.blend` (455,912 B) |
| 6 | Professional Speaker (`professional-speaker/`) | PushDXT | **CC0** — credit optional / appreciated | `professionalspeaker.blend` (119,359 B, zstd-compressed Blender file) |

License files: **6 / 6 present**, one `LICENSE.txt` in each asset
folder (Poker Pack's is at `poker-pack/LICENSE.txt`), each with
author, license, source URL and direct-file URL.

### OpenGameArt preview images — PRESENT

In `~/workspace/your_files/monster-house-assets/` (7 PNGs, all from
the Poker Pack — the only OGA asset that shipped previews):

- oga-contact-sheet.png (346 KB)
- oga-poker-pack-full-set.png (887 KB)
- oga-poker-table-top.png (650 KB)
- oga-poker-table-side.png (535 KB)
- oga-poker-chips-stack.png (2.5 MB)
- oga-poker-chip-1000.png (78 KB)
- oga-poker-card.png (16 KB)

Originals also on disk in `poker-pack/dist/preview_png/` (14 PNGs)
and `poker-pack/dist/preview.png` + `chips_stack.png`.

**No preview image exists** for the other 5 OGA models (Spooky Forest
Set, dead trees, fence, sign post, speaker) — they are `.blend`-only
and there is no Blender on this machine to render them. Their first
real picture comes when they are opened in Unity on the EC2 box.
Do not substitute a stock/web image for them.

---

## 3. Still requires LJ's Sketchfab sign-in — NOT downloaded

Sketchfab free downloads require the downloader to be signed in with
a free Sketchfab account. That sign-in is LJ's alone (his account /
password, entered by him only). No paid plan is needed; every model
below is a free download and paid Store/Fab items were excluded from
the manifest.

Manifest: `assets-downloads/SKETCHFAB_DOWNLOAD_MANIFEST.md`
**47 models total — 15 must-haves, 32 nice-to-haves, 6 MUST-VERIFY-ON-PAGE.**
Format rule for all: **FBX first**, OBJ fallback (static props, keep
.MTL + textures together), GLB → Blender → FBX if GLB is the only
offer. Never USDZ / STL.

### The 15 must-have FBX models (download these first, after sign-in)

Facade / house:
1. Haunted House - Halloween Monster House — Arsyuta777 — **MUST-VERIFY-ON-PAGE**
2. Haunted House - Animated Halloween Diorama — Arsyuta777 — **MUST-VERIFY-ON-PAGE**

Yard:
3. Dead Tree — MaX3Dd — CC BY
4. Low Poly: Dead Tree — ClintonAbbott.Art — CC BY
5. Broken Wooden Planks | Game Ready — Skipperino — CC BY
6. CC0 - Planks broken — plaggy — CC0
7. Wooden Sign - Baked Low Poly — JeffK — CC BY

Interior:
8. Stylized Poker Table - Game Asset — Morgan.J — CC BY
9. Blackjack Table — ddemon26 — CC BY
10. Low Poly Poker Chips & Cards — Designed By Jonathan — CC BY
11. Playing Cards With Joker — SparklingIce5773 — **MUST-VERIFY-ON-PAGE**
12. PA Speakers Low-Poly — TheGiwi — CC BY
13. Microphone Stand With Boom Arm (Legged) — JMGameDev — CC BY
14. Simple Concert Stage — gluttonia — CC BY
15. Vintage Radio — Fabb's Lab — CC BY (FBX explicitly offered)

### MUST-VERIFY-ON-PAGE (6 total — license not seen in research)

Must-haves: #1, #2, #11 above.
Nice-to-haves: #25 Skeletal Tree FREE (SR Studios Kerala),
#26 Low Poly Dead Tree Pack (Al_Zafari), #47 DJ booth for stage -
nolight (Miguelangelo Rosario; manifest URL is an embed link — open
the model page from Sketchfab search).
Rule: confirm CC0 / CC BY / Free Standard on the page at download
time; if CC BY-NC or CC BY-ND, **skip that model**.

### Also pending after sign-in

- 32 nice-to-have models (manifest #16–47): house alternates/parts
  donors, extra trees/fences/signs/bushes, interior alternates and
  dressing. All CC BY except #19 (Free Standard) and the 3
  MUST-VERIFY nice-to-haves above.
- For every CC BY download: copy the attribution line from the
  Sketchfab download popup and keep it with the asset — the world's
  credits list is built from those lines. None have been collected yet.
- Excluded on purpose (do not download): CC BY-NC and CC BY-NC-ND
  models, paid Store/Fab items, and the too-heavy reference-only
  models listed at the end of the manifest.

---

## Bottom line

- **In hand, usable now:** all 6 OpenGameArt assets (models + licenses),
  7 Poker Pack preview PNGs, 15 Sketchfab preview JPGs (reference only).
- **Not in hand:** every Sketchfab model file — 0/47 downloaded.
  The blocker is exactly one thing: LJ's Sketchfab sign-in.
- **No FBX exists anywhere in the asset downloads** — the first FBX
  will appear only after the sign-in downloads happen.
