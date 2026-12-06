# Monster House Asset Inventory — LOCAL ONLY (Crew 1)

Date of inventory: 2026-12-05 (local filesystem check only)
Scope checked: `~/workspace/highrise-bot/world-building/` including `repo/` and `ec2-setup/`
Method: `find` file listing + counts by extension, reading ASSETS.md, DESIGN.md,
repo/06-assets/ASSETS_GUIDE.md + assets_manifest.json, the other manifests, and
ec2-setup/TEMPLATE_STOCKING_LIST.md. NO web, NO EC2/AWS, NO downloads were done.

---

## 1. Every asset / template / Lua / UXML / image file present, with counts

### Total files in world-building tree: 138

| Extension | Count | What it is |
|---|---|---|
| .md | 79 | Docs, manifests' human versions, run sheets |
| .lua | 22 | Scripts + Placements data (see list below) |
| .yml | 9 | GitHub Actions workflows |
| .py | 8 | Converters / QA / bug-department tools |
| .json | 6 | Manifests + placements data |
| .txt | 5 | PASS_OFF.txt, PASTE_PROMPT.txt, DM notes |
| .uxml | 3 | UI documents |
| .pyc | 2 | Python bytecode caches (not assets) |
| .ps1 | 1 | ec2-setup/stage_project.ps1 |
| .log | 1 | unity-hunt/run4_watch.log |
| .cs | 1 | Editor build script |
| .bak | 1 | Pre-revert TeleportDoor backup |
| **Images / models / Unity assets** | **0** | **No .png/.jpg/.webp/.gif, no .fbx/.obj, no .prefab/.unity/.asset/.mat anywhere in this tree** |

### Lua files — 22 file instances, 19 unique basenames

Core game/world scripts in `repo/` (17 files):

- `repo/03-scripts-card-games/BlackjackStation.lua`
- `repo/03-scripts-card-games/CardStationShared.lua`
- `repo/03-scripts-card-games/PokerStation.lua`
- `repo/04-scripts-party-games/radio/RadioBooth.lua`
- `repo/04-scripts-party-games/radio/RadioBoothUI.lua`
- `repo/04-scripts-party-games/rps/RPSArena.lua`
- `repo/04-scripts-party-games/rps/RPSArenaUI.lua`
- `repo/04-scripts-party-games/rps/RPSPodiumTrigger.lua`
- `repo/04-scripts-party-games/shared/PartyGameChatHook.lua`
- `repo/04-scripts-party-games/shared/PartyGameCommon.lua`
- `repo/04-scripts-party-games/shared/StationPresence.lua`
- `repo/04-scripts-party-games/shared/StationSpotTrigger.lua`
- `repo/04-scripts-party-games/trivia/TriviaScreenUI.lua`
- `repo/04-scripts-party-games/trivia/TriviaStage.lua`
- `repo/05-builder/builder.lua`
- `repo/10-interior/TeleportDoor.lua`
- `repo/11-atmosphere/Lightning.lua`

Duplicates / data files outside `repo/` (5 files):

- `ec2-setup/door-revert/TeleportDoor.lua` — reverted copy, byte-relevant duplicate of repo TeleportDoor (plus `repo-TeleportDoor.lua.pre-revert.bak`, the cleanup-version backup)
- `ec2-setup/fix-deploy/builder.lua` — duplicate of repo builder
- `ec2-setup/fix-deploy/Placements.lua` — placement data module, 77,044 bytes, 203 entries
- `finisher-prep/test-output/Placements.lua` — converter test output (duplicate data)
- `finisher-prep/test-output/Placements-interior-wins.lua` — converter test output (duplicate data)

All 18 Lua scripts named in ec2-setup/WIRING_PLAN.md are present (the 17 core
scripts above + Placements.lua). No required .lua file is missing.

### UXML files — 3 (all present, all in repo/)

- `repo/04-scripts-party-games/radio/RadioBooth.uxml` (Bind: `radioSignLabel`)
- `repo/04-scripts-party-games/rps/RPSArena.uxml` (Bind: `rpsBannerLabel`)
- `repo/04-scripts-party-games/trivia/TriviaScreen.uxml` (Bind: `triviaScreenLabel`)

### C# — 1

- `ec2-setup/editor-build/WorldBuilderEditor.cs` — the editor-side static builder that placed 202 objects on the EC2 box

### JSON data / manifests — 6

- `ec2-setup/editor-build/placements.json` — 203 entries (49,293 bytes)
- `repo/01-layout/layout_manifest.json` — 97 objects, 8 zones
- `repo/02-house-facade/facade_manifest.json` — 77 parts
- `repo/06-assets/assets_manifest.json` — 86 entries (see §2)
- `repo/10-interior/interior_manifest.json` — 79 objects, 10 zones
- `repo/11-atmosphere/atmosphere_manifest.json` — 10 entries

### Templates — 0 template files present

Templates for this build are NOT files. Per `ec2-setup/TEMPLATE_STOCKING_LIST.md`,
**132 unique template keys** (6 primitive: UnityThinBox, UnityBox, UnityCylinder,
UnityPointLight, UnityPrism, UnityCone + 126 named, e.g. PokerTable_Main,
BlackjackTable_Main, MonsterHouse_Facade, EyeWindow_L, DoorMouth) must be stocked
as inactive scene objects under `BuilderTemplates` **inside the Unity project on
the EC2 box**, covering all **203 placements** (77 facade + 47 layout + 79 interior).
Zero of those template objects exist as local files — they can only exist inside
a Unity scene/project, which is not in this tree.

### Images — 0 in the world-building tree; related images live OUTSIDE it

Not in scope tree, but on this machine (for the parent agent's awareness):

- `~/workspace/imagine_media/media-generation-monster-house-world-preview-0-05e9f0a0-d92a-48eb-95b9-67568f1391a1.webp` — AI porch/mouth preview
- `~/workspace/imagine_media/media-generation-monster-house-front-yard-previ-0-36b1912a-b95f-43b6-8e80-781648c95d35.webp` — AI front-yard preview
- `~/workspace/imagine_media/media-generation-monster-house-front-yard-highr-0-177b7d33-8c04-4cd8-b867-d6eb5480c83e.webp` — AI front-yard Highrise-style preview (the publish packet's thumbnail pick)
- `~/workspace/ts-spaces/github-and-muse/assets/monster-house-film-reference.jpg` — film reference image, held in the GitHub-and-Muse Space's assets, NOT in world-building/repo

---

## 2. What ASSETS.md and DESIGN.md say is required

### ASSETS.md (top-level, researched 2026-11-22, pre-Monster-House layout)

Key principle: World assets do NOT come from the user's in-app furniture.
Everything comes from (a) the Highrise Asset Catalog inside Studio, (b) Unity
primitives, (c) custom imported assets, or (d) built-in Studio Package components.

Required by zone (catalog search is a plan, not a confirmed listing — only the
Wooden Bench is a verified named catalog item):

- Poker: 2 game tables, 16 chairs with Anchor Points, chip/card props (CUSTOM/guess, fallback = primitives), dealer floor markers
- Blackjack: 2 long/half-moon tables, 10 stools with anchors, card shoe / chip tray props (CUSTOM/primitives)
- Stage/trivia/radio: stage platform, 2–4 speaker stacks (CUSTOM/guess), mic + stand (CUSTOM/guess), **PlayMusic component (BUILT-IN, verified)**, AudioShader / radio-URL audio (BUILT-IN), backdrop/screen, 10–15 audience seats (note: later design removed trivia audience seating — see ASSETS_GUIDE fix #2)
- Lounge: 3–4 sofas, 4–6 armchairs, 4–6 coffee tables, 2–4 benches (Wooden Bench verified), bar counter + shelf, 4–6 bar stools, 3–5 rugs
- Lighting: Unity scene lights, 4–8 lamp props, neon-style signage via emissive materials
- Decor/structure: floor/walls shell, 4–6 plants, 4–6 wall art/posters, rope/divider/railing, entrance dressing
- Every chair/stool/sofa/bench needs an Anchor Point or avatars cannot sit
- Rough total in ASSETS.md: ~50–70 placed objects, ~12–15 unique catalog assets; 0 Gold assumed, some catalog items may cost Gold — never buy without LJ's OK
- Custom candidates named in ASSETS.md §6: real poker table, real blackjack crescent table, chip stacks / playing cards / card shoe, speaker stacks, mic stand, branded art ("LJAAYY Radio" logo, house-rules posters)

### DESIGN.md (final Monster House design) + repo ASSETS_GUIDE / manifests

DESIGN.md §1 asset rule: "Prefer stock Highrise Studio catalog items… Where a
custom item is named (e.g. the marquee sign), build it from primitives + a
text/emoji sign panel; do not block the build waiting on a custom asset."

The later, authoritative manifests quantify the final design:

- `assets_manifest.json`: **86 entries** across 8 zones — front_yard 20, facade 12, poker 9, blackjack 11, trivia 9, radio 9, rps 7, vip_porch 9; ~147 placed objects after quantities (16 poker chairs, 14 blackjack stools, etc.). Source types: **UNITY 52, CAT-FREE 32, BUILT-IN 2**. 44 entries carry exact DESIGN names, 42 are proposed names.
- `layout_manifest.json`: 97 objects. `facade_manifest.json`: 77 parts (two non-twin orange eye windows, furrowed brow roofline, jagged splintered tooth planks, crooked smoking chimney, weathered siding). `interior_manifest.json`: 79 objects (games moved inside via front-door teleport). `atmosphere_manifest.json`: 10 entries (storm sky, moonlight #B9CFEA, lightning).
- Merged final build list: **203 placements** (77 facade + 47 layout + 79 interior), requiring the **132 BuilderTemplates keys** above.
- Film reference: `repo/00-reference/REFERENCE.md` is the authority for the ~95% replica look and lists 7+ external image URLs (poster/key art, film stills).

---

## 3. Required assets NOT present locally

1. **All Highrise Asset Catalog downloads — 0 present.** The 32 CAT-FREE entries
   in assets_manifest.json (tables, chairs, stools, benches incl. the verified
   Wooden Bench, plants, signs, etc.) were never downloaded as local files.
   By design they can only be downloaded inside Highrise Studio (on the EC2
   Unity project) — there is no local folder of catalog assets to "finish
   downloading" on this machine.
2. **All Unity project/scene files — 0 present.** No .unity scene, no .prefab,
   no .asset, no .mat, no model files (.fbx/.obj) in the tree. The built scene
   (202 placed objects) exists only in the Unity project on the EC2 box
   (`C:\Users\Administrator\Documents\Highrise Studio\Projects\MonsterHouse`),
   not locally.
3. **The 132 BuilderTemplates scene objects — 0 present locally.** They exist
   (per prior verified work) only inside that EC2 Unity scene; nothing in this
   tree can confirm or carry them.
4. **Film reference images — 0 downloaded into world-building.** REFERENCE.md
   lists 7+ external URLs (creating3d.com poster, andrewlrose.com poster,
   FandomWire still, Amazon still, wallpapercat still, dorkaholics still,
   blogs.es still); none of those image files are in `repo/00-reference/`
   (only REFERENCE.md itself, 16,105 bytes). One film-reference .jpg exists
   elsewhere on this machine in the GitHub-and-Muse Space assets (see §1).
5. **Custom-asset candidates — 0 present.** No files for: a real poker table
   model, a real blackjack crescent table model, chip stacks / playing cards,
   card shoe / chip tray, speaker-stack or mic-stand models, or branded
   textures (LJAAYY Radio logo, house-rules posters). The design's stated
   fallback for all of these is Unity primitives, which is what the facade/
   template plan actually uses — so these are "not present," not "blocking,"
   unless LJ wants the custom look.
6. **Audio files — 0 present.** No .mp3/.wav/.ogg in the tree. This matches the
   design: radio/trivia audio is the BUILT-IN PlayMusic component + AudioShader /
   stream URL inside Studio, not a local file — nothing to download locally.
7. **Portal thumbnail/preview images are not in the repo.** The 3 AI preview
   .webp files live in `~/workspace/imagine_media/` only (listed in §1); the
   repo/world-building tree holds no image to upload as a thumbnail.

### NOT missing (checked, do not re-flag)

- All 18 WIRING_PLAN Lua scripts + all 3 UXML documents are present.
- `PartyGameBridge` and `PartyGameStations` have no .lua files because they are
  not files — they are empty scene objects to create in Unity, carrying the
  present scripts PartyGameChatHook.lua and StationPresence.lua respectively.
- The example script names in the top-level SCRIPTS.md (CoinCollector.lua,
  WelcomeGreeter.lua, etc.) are official-docs examples, not project requirements.

---

## Bottom line

Locally complete: **all scripts (22 Lua incl. Placements data for 203 placements),
all 3 UXML, all 6 manifests, the editor builder (WorldBuilderEditor.cs), and all
design docs.** Locally absent: **every actual visual asset — 0 catalog downloads,
0 Unity scene/prefab/material/model files, 0 images in the tree.** Those assets
do not exist as downloadable local files in this project structure; the catalog
downloads and template stocking happen inside Highrise Studio on the EC2 box.
Any "download all the assets first" step therefore has to happen in Studio on
that box (or a replacement Studio machine), not from this workspace.
