# Sketchfab Download Manifest — Monster House World

Prepared 2026-12-05. **Nothing has been downloaded yet.**
Merged from `sketchfab-assets-exterior.md` + `sketchfab-assets-interior.md`, with format rules from `sketchfab-import-notes.md`.

**Format rule for every model below (unless a format is explicitly stated on its listing):**
Preferred format = **FBX first** (the model's original format, if it is FBX — Unity / Highrise Studio import FBX natively).
Fallback = OBJ (static props only, keep the .MTL + textures in the same folder).
If only GLB/glTF is offered: download GLB at a modest texture resolution and convert GLB → FBX in Blender before importing — Unity does not read GLB natively.
Never take USDZ or STL.

**License rule:** CC0 and CC BY are the safe set. CC BY = credit the author — copy the exact attribution line from the Sketchfab download popup at download time and keep it with the asset.
**MUST-VERIFY-ON-PAGE** = the license was NOT shown in the page text checked during research. Do not download that model until its license is read on its Sketchfab page and confirmed as CC0 / CC BY (or Free Standard). If it turns out CC BY-NC or CC BY-ND, skip it — NC is risky for a published world and ND forbids rescaling / retexturing / optimising.

Counts: **47 models total — 15 must-haves, 32 nice-to-haves. 6 models flagged MUST-VERIFY-ON-PAGE.**

---

## MUST-HAVES (download these first)

### Facade / house

| # | Model | URL | License | Format | Goes in |
|---|-------|-----|---------|--------|---------|
| 1 | Haunted House - Halloween Monster House — Arsyuta777 | https://sketchfab.com/3d-models/haunted-house-halloween-monster-house-3755c5de632f46b5b3d782086febff03 | **MUST-VERIFY-ON-PAGE** (not shown) | FBX first | Facade — centerpiece: cartoon monster house, glowing eye windows, mouth-porch with jagged grin. 7.3k tris |
| 2 | Haunted House - Animated Halloween Diorama — Arsyuta777 | https://sketchfab.com/3d-models/haunted-house-animated-halloween-diorama-855d189e6a6948f8a1ce9a12f73533d5 | **MUST-VERIFY-ON-PAGE** (not shown) | FBX / GLB / BLEND stated on listing — take FBX | Facade / yard — backup house + parts donor: porch, chimney, picket fence, stone path, dead tree. 4,698 tris; strip animation in Unity |

### Yard — dead trees, planks, sign

| # | Model | URL | License | Format | Goes in |
|---|-------|-----|---------|--------|---------|
| 3 | Dead Tree — MaX3Dd | https://sketchfab.com/3d-models/dead-tree-33ccce6111604656a4b5709483670ec3 | CC Attribution | FBX first | Yard — main gnarled bare tree. 3.3k tris |
| 4 | Low Poly: Dead Tree — ClintonAbbott.Art | https://sketchfab.com/3d-models/low-poly-dead-tree-addc2aef9e534a93a8798320fea440ef | CC Attribution | FBX first | Yard — second tree, stylised, matches Highrise low-poly look. 1.9k tris |
| 5 | Broken Wooden Planks \| Game Ready — Skipperino | https://sketchfab.com/3d-models/broken-wooden-planks-game-ready-de9f2b52cc0f444ca9e48ba2bd1a4af9 | CC Attribution | FBX first | Facade — splintered teeth for the mouth-porch, boarded windows. Only 160 tris |
| 6 | CC0 - Planks broken — plaggy | https://sketchfab.com/3d-models/cc0-planks-broken-2fa7bd6c03734515af110026f7c357a6 | CC0 1.0 (no credit needed) | FBX first | Facade / porch — extra broken planks, easiest license on the list |
| 7 | Wooden Sign - Baked Low Poly — JeffK (@jeffkolada) | https://sketchfab.com/3d-models/wooden-sign-baked-low-poly-0d2fbde1a0a446a1b3bb808664a7e08a | CC Attribution | FBX first | Yard — KEEP AWAY / BEWARE lawn sign; sign-face texture is set up to be edited, paint the text straight on |

### Interior — game floor

| # | Model | URL | License | Format | Goes in |
|---|-------|-----|---------|--------|---------|
| 8 | Stylized Poker Table - Game Asset — Morgan.J (@MorganJ45) | https://sketchfab.com/3d-models/stylized-poker-table-game-asset-48fd86c57c2b497a900223d8f115f188 | CC Attribution | FBX first | Interior — PokerTable_Main + Overflow: table + chairs + chips + cards in one asset |
| 9 | Blackjack Table — ddemon26 | https://sketchfab.com/3d-models/blackjack-table-27a26194c5cf45688d0863289aec0d1d | CC Attribution | FBX first | Interior — BlackjackTable_Main (also PvP blackjack). Only blackjack table confirmed free. 2.8k tris |
| 10 | Low Poly Poker Chips & Cards — Designed By Jonathan | https://sketchfab.com/3d-models/low-poly-poker-chips-cards-8420090cc79a49d9a0b85f53c5074616 | CC Attribution | FBX first | Interior — chips + cards dressing for both tables |
| 11 | Playing Cards With Joker — SparklingIce5773 | https://sketchfab.com/3d-models/playing-cards-with-joker-cfcba6dcda9640d1873538377b4ea841 | **MUST-VERIFY-ON-PAGE** (not shown) | FBX first | Interior — full deck: one card mesh + 54 texture atlases incl. both Jokers |
| 12 | PA Speakers Low-Poly — TheGiwi | https://sketchfab.com/3d-models/pa-speakers-low-poly-071eb97ed2bf429c821a8ebfcf3554d4 | CC Attribution | FBX first | Interior — stage / radio booth speakers. Only 614 tris |
| 13 | Microphone Stand With Boom Arm (Legged) — JMGameDev | https://sketchfab.com/3d-models/microphone-stand-with-boom-arm-legged-9bee76120cd8472b9f68db91d820f5ff | CC Attribution | FBX first | Interior — trivia host / radio host mic |
| 14 | Simple Concert Stage — gluttonia | https://sketchfab.com/3d-models/simple-concert-stage-d5c7733d06d24947bf60b3a0fe203f69 | CC Attribution | FBX first | Interior — trivia / radio stage platform. 6.5k tris |
| 15 | Vintage Radio — Fabb's Lab (@FabbLab) | https://sketchfab.com/3d-models/vintage-radio-44c20c4f42ee4db3b54460aea9db3b11 | CC Attribution | **.blend / .FBX / .obj stated — take FBX** | Interior — radio booth hero prop |

---

## NICE-TO-HAVES (download after the must-haves are in)

### Facade / house alternates and parts donors

| # | Model | URL | License | Format | Goes in |
|---|-------|-----|---------|--------|---------|
| 16 | Low Poly Haunted House — hazeletc | https://sketchfab.com/3d-models/low-poly-haunted-house-1b8a0044d259462396a831ba2d74f3c8 | CC Attribution | FBX first | Facade — light alternate house base. 3.3k tris |
| 17 | Haunted House — STAIN (@stevecoutinho1) | https://sketchfab.com/3d-models/haunted-house-143a923124024890a82872144f7485db | CC Attribution | FBX first | Facade — alternate house. 32.6k tris |
| 18 | simple low poly house - halloween style — MrPuppet | https://sketchfab.com/3d-models/simple-low-poly-house-halloween-style-cd508540aa2148c9bf870a70c1d74037 | CC Attribution | FBX first | Facade — crooked-house alternate. 3.9k tris |
| 19 | Low Poly Haunted House — mrarfeen | https://sketchfab.com/3d-models/low-poly-haunted-house-38554605bdbc42139a58b94e34e0d115 | Free Standard | FBX first | Facade — alternate, heavier. 73.9k tris |
| 20 | Rustic Stilt House — iGauravRajput | https://sketchfab.com/3d-models/rustic-stilt-house-3d-model-free-83591383b9fb4286aeb2d288c94df6ad | CC Attribution | FBX first | Facade / porch — weathered wood / siding donor. 28.5k tris |
| 21 | Chimney - 3December — zhixson | https://sketchfab.com/3d-models/chimney-3december-9a6388702e7b49ff81b724e3b8352633 | CC Attribution | FBX first | Facade — standalone chimney, tilt it for the crooked roofline. 5.4k tris |
| 22 | chimney_top — sam_ogon | https://sketchfab.com/3d-models/chimney-top-94f5499ea3e44e41906c043a794e2390 | CC Attribution | FBX first | Facade — light chimney cap. 140 tris |

### Yard — more trees, fence, signs, dressing

| # | Model | URL | License | Format | Goes in |
|---|-------|-----|---------|--------|---------|
| 23 | Spooky halloween tree — n-malmberg | https://sketchfab.com/3d-models/spooky-halloween-tree-29afefd67e6648e0a9275bc15937e6bf | CC Attribution | FBX first | Yard — third tree variety. 7.7k tris |
| 24 | PSX Dead Tree Pack — FlunkedPunk | https://sketchfab.com/3d-models/psx-dead-tree-pack-40510061c9814223b204f03941e4c589 | CC Attribution | FBX first | Yard — 3 extra dead trees, extremely light. 1.2k tris total |
| 25 | Skeletal Tree FREE — SR Studios Kerala | https://sketchfab.com/3d-models/skeletal-tree-free-b14cd22c878c4d7c83379ab3d53cf7a9 | **MUST-VERIFY-ON-PAGE** (not shown) | FBX first | Yard — cartoon branchy dead tree, game-ready / Unity-supported. 6.6k tris |
| 26 | Low Poly Dead Tree Pack — Al_Zafari (@AlZafari) | https://sketchfab.com/3d-models/low-poly-dead-tree-pack-game-ready-3d-models-eea6bf538ee147389e262f859b6e010e | **MUST-VERIFY-ON-PAGE** (not shown in page text; author description says free for personal or commercial projects — confirm on page) | FBX first | Yard — pack of varied dead trees in one download |
| 27 | Low Poly Wooden Fence - Game Ready — Deepak_saxena | https://sketchfab.com/3d-models/low-poly-wooden-fence-game-ready-d60cf344ae1f49b08ccec0fed26d409e | CC Attribution | FBX first (listing states .blend — take FBX original if offered, otherwise GLB → Blender → FBX) | Yard — fence run, built to be duplicated. 608 tris |
| 28 | Stylized Wooden Modular Fences — g_williams | https://sketchfab.com/3d-models/stylized-wooden-modular-fences-5ac113ae8f3a4d66956fc0ba16434a78 | CC Attribution | FBX first | Yard — modular / broken fence sections. 10.2k tris |
| 29 | Cartoon Wood Fence — The Elliseran Modeller (@kenlong) | https://sketchfab.com/3d-models/cartoon-wood-fence-e21aad085cba4503b92f73dd81df4b33 | CC Attribution | FBX first | Yard — cartoon fence, closest to the film look. 384 tris |
| 30 | Wooden planks (rotten) — shadowdraak | https://sketchfab.com/3d-models/wooden-planks-rotten-f20d249e4fb8415fbbc1f96a9b1ac4b6 | CC Attribution | FBX first | Facade / porch — rotten siding and porch boards. 2.1k tris |
| 31 | Damaged wooden floor \| Low-Poly \| Game-Ready — kEam (@keam.wf) | https://sketchfab.com/3d-models/damaged-wooden-floor-low-poly-game-ready-7ff4d3d795ab4f199d275a322f557b78 | CC Attribution | FBX first | Facade / porch — damaged porch floor. 3.9k tris |
| 32 | Warning Signs Set — Caboose3d | https://sketchfab.com/3d-models/warning-signs-set-2e8ef8f837c445578e3d08bdcd37ee3b | CC Attribution | FBX first | Yard — extra warning signs. 356 tris |
| 33 | Wooden Sign - Low poly — lightguard | https://sketchfab.com/3d-models/wooden-sign-low-poly-923ce9265cf244558ffa3b8c127d8111 | CC Attribution | FBX first | Yard — lightest blank sign, add text as texture/decal in Unity. 48 tris |
| 34 | Cartoon style Wooden Sign (Free) — zma08 | https://sketchfab.com/3d-models/cartoon-style-wooden-sign-free-5d3f984e8dfb41898b4272017f95d3df | CC Attribution | FBX first | Yard — cartoon BEWARE sign. 958 tris |
| 35 | Dead Bush — Inuciian | https://sketchfab.com/3d-models/dead-bush-5fcc300e817d440f826b0cb24e3c652c | CC Attribution | FBX first | Yard — dead bushes along fence / foundation. 114 tris |
| 36 | Dry bush — Luis Gustavo (@Luissantos2) | https://sketchfab.com/3d-models/dry-bush-1c2983644d6243f7993c3d8cbd11fe0d | CC Attribution | FBX first | Yard — dry scrub dressing. 12 tris |

### Interior — alternates and extra dressing

| # | Model | URL | License | Format | Goes in |
|---|-------|-----|---------|--------|---------|
| 37 | Poker Table — Pieter Ferreira (@Badboy17Aiden) | https://sketchfab.com/3d-models/poker-table-a48473a5ae7c437496a7aa388f8c458b | CC Attribution | FBX first | Interior — alternate poker table, includes deck + chips |
| 38 | Casino Poker Table — Nathan Powell (@npowell) | https://sketchfab.com/3d-models/casino-poker-table-f36fc75d825148618aa6e5cbfb43f28e | CC Attribution | FBX first | Interior — alternate poker table, low-poly. 2.5k tris |
| 39 | Bar Stool Chair — Blizzy (@jeffbas) | https://sketchfab.com/3d-models/bar-stool-chair-12e2eba4f9484593a841fe64b9c1fe4c | CC Attribution | FBX first | Interior — seating at poker / blackjack tables |
| 40 | Wooden Stool (low poly) — Saandy | https://sketchfab.com/3d-models/wooden-stool-low-poly-9b975361717b4da79b18480bcc4e6dc8 | CC Attribution | FBX first | Interior — extra seating. 146 tris |
| 41 | Bar Chair — NTSC | https://sketchfab.com/3d-models/bar-chair-c67c1ab0022045cc88439ae45f2f6a08 | CC Attribution | FBX first | Interior — cartoony seating, closest to Highrise style. 196 tris |
| 42 | Low-Poly Stage w/ tiered seating & screen — JeffK (@jeffkolada) | https://sketchfab.com/3d-models/low-poly-stage-w-tiered-seating-screen-08cd1c0b4ce045069cb614097d8ca5f7 | CC Attribution | FBX first | Interior — stage + 16:9 screen frame for the trivia StageScreen. 154 tris |
| 43 | Stage speakers — Piotr Pisiak (@piopis) | https://sketchfab.com/3d-models/stage-speakers-71aeb652b17946238b99b8546aee131e | CC Attribution | FBX first | Interior — second speaker set. 3.6k tris |
| 44 | Electro Voice microphone — Kesenkai | https://sketchfab.com/3d-models/electro-voice-microphone-e7b87940f67f4f318ff5c43a88bca7fd | CC Attribution | FBX first | Interior — retro mic alternate for stage / radio |
| 45 | 1930s Cathedral Style Radios Type B — Mad_Lobster_Workshop | https://sketchfab.com/3d-models/1930s-cathedral-style-radios-type-b-d506d204efc24ed09cdd60db3252ddbd | CC Attribution | FBX first | Interior — radio booth dressing, haunted-house period look |
| 46 | Evil Radio — Samuel F. Angrick-Johanns (Oneironauticus) | https://sketchfab.com/3d-models/evil-radio-9b7ce6c741a44442810fcd34d5b859f6 | CC Attribution | FBX first | Interior — radio booth accent, occult-dial vintage radio. 2.2k tris |
| 47 | DJ booth for stage - nolight — Miguelangelo Rosario | https://sketchfab.com/models/c4217f668ab348ec85b128cf0282c0c7/embed | **MUST-VERIFY-ON-PAGE** (not shown in search results; URL from the source list is an embed link — open the model page from Sketchfab search to download) | FBX first | Interior — DJ booth for the radio/stage area |

---

## Not in the manifest — excluded on purpose (do not download)

- **CC BY-NC (NonCommercial) models** — Haunted house scene (Katydid), Wooden Fences [Low Poly] (MrUnity): excluded per the import notes — NC is risky for a published world.
- **CC BY-NC-ND model** — Poker Chip Set (matveuk): No Derivatives forbids the rescaling/optimising the build needs.
- **Too heavy without a decimation pass** — Porch scan (jillcos, 784.8k tris), BCR888_Chimney (168.3k tris), The Ancient Gnarled Tree (844.7k tris), The Watchful House (1.2M tris), Poker set (Matth_mat, 628.9k tris), Music_concert_stage_Low_poly (221k tris). Reference only unless deliberately decimated.
- **Paid / not free** — all kraffing casino tables and packs, David Henson's DJ booth, Agustín Hönnun's Casino Pack, HQ3DMOD poker items: Sketchfab Store / Fab paid items, excluded from both source lists.
- **Unconfirmed free status** — Poker Board Game Table (Vertice Studios): page says "Downloadable" but showed no license and no explicit free price, so it is not counted above. Verify on the page before ever relying on it.

---

## What LJ needs to do

- **Sign in with a free Sketchfab account at download time.** Sketchfab free downloads require the downloader to be signed in — that sign-in is LJ's, with his own account/password, which only he can enter. No paid plan is needed and nothing in this manifest costs money: every model above is a free download, and the paid Store/Fab items were excluded.
- At each Download click: read the license in the download window, and for the 6 MUST-VERIFY-ON-PAGE models confirm the license is CC0 / CC BY / Free Standard before downloading — if it is NC or ND, skip that model and use the next pick in its category.
- For every CC BY model, copy the attribution line Sketchfab shows in the download popup — the credits list for the world is built from those lines.
- Pick FBX when it is offered (see the format rule at the top); everything else — unzipping, importing into the Unity project, scaling, materials, placing — happens after the downloads, on the build side.
