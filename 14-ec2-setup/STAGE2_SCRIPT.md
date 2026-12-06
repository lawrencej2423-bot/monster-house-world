# STAGE 2 SCRIPT — Monster House World: after project creation → Publish

Scope: everything AFTER the Studio Hub project exists and is open in Unity
2022.3.30f1, with the owner signed in to Highrise inside Unity (`Sign In`,
top-left). Steps in order. Do not skip.

---

## ⚠️ PATH DISCREPANCIES — read first, do not guess

1. **Staged source path:** STUDIO_GUI_CHECKLIST.md §C gives no absolute
   path ("open the staged project's `Assets` folder"). STAGING_NOTES.md +
   `stage_project.ps1` fix the on-box staged root at:
   `C:\MonsterHouse\repo\monster-house-world-main\staging\project\`
   → staged Assets are at
   `C:\MonsterHouse\repo\monster-house-world-main\staging\project\Assets\`
   Use that absolute path as the copy SOURCE.
2. **Destination path:** no source document names the new Studio project's
   folder — it is whatever folder Studio Hub created the project in.
   Destination = `<new project folder>\Assets\`. Confirm the folder before
   copying: the project folder must contain `Library\Highrise\hr`
   (checklist step 8a). If `Library\Highrise\hr` is missing, STOP and
   report — the project has not been through Studio Hub properly.
3. **Manifests:** the checklist never says where the 5 staged
   `Manifests\*.json` go. Per FINISHER_RUNBOOK §3.2 they are
   reference/re-conversion only — the game never reads them. Do NOT copy
   them into `Assets\`. If copied at all, they go at the project root in a
   `Manifests\` folder. The build does not depend on them.
4. **Placements.lua size:** local verified build = 76,818 bytes
   (STAGING_NOTES.md); the on-box regenerated file was reported at 77,031
   bytes. Both are the 203-placement `--interior-wins` build. Verify by
   placement count and the §2 spot-check below, not by byte size.

---

## 1. Copy the staged Assets into the project

Source root:
`C:\MonsterHouse\repo\monster-house-world-main\staging\project\`
Destination root: `<new project folder>\`

1. In File Explorer, open
   `C:\MonsterHouse\repo\monster-house-world-main\staging\project\Assets\Scripts\`.
2. Copy ALL contents (18 `.lua` files, including `Placements.lua` and
   `builder.lua`) into `<new project folder>\Assets\Scripts\`
   (create `Assets\Scripts` in the project if it does not exist).
3. Open `...\staging\project\Assets\UI\`. Copy ALL contents (3 `.uxml`:
   `RadioBooth.uxml`, `RPSArena.uxml`, `TriviaScreen.uxml`) into
   `<new project folder>\Assets\UI\` (create `Assets\UI` if needed).
4. Switch to Unity. Wait for import to finish (no spinning import
   indicator).
5. In the **Project** panel, confirm the copied scripts appear under
   `Assets/Scripts` and the UI files under `Assets/UI`.
6. Confirm a module script named exactly `Placements` is in
   `Assets/Scripts` (the builder loads it with `require("Placements")`).

### 1a. Interior-wins spot-check (mandatory)

7. Open `Placements.lua` and find `PokerTable_Main`. Its x coordinate
   must be ≈ **207.5** (inside the house). If it is **7.5** (yard), the
   staged file is the wrong build: STOP, re-run the converter on the box
   with `--interior-wins`
   (`C:\MonsterHouse\repo\monster-house-world-main`, script
   `12-finisher\convert_placements.py`), re-copy `Placements.lua`, redo
   step 4.

## 2. Scene setup

> ⚠️ UNVERIFIED PATH (flagged by checklist QA): the Hierarchy right-click
> path **3D Object > Create Empty** in steps 1 and 5 below could not be
> verified from the source docs. If the right-click menu differs, use the
> closest equivalent that creates an empty GameObject in the Hierarchy,
> and note the substitution in the report.

1. Right-click in the **Hierarchy** panel → **3D Object > Create Empty**
   (UNVERIFIED path, see note above).
2. Rename the new object to exactly `WorldBuilder`.
3. Select `WorldBuilder` in the Hierarchy.
4. Drag `builder.lua` from the Project panel onto `WorldBuilder` in the
   **Inspector** panel.
5. Right-click in the Hierarchy → **3D Object > Create Empty** again
   (UNVERIFIED path).
6. Rename this object to exactly `BuilderTemplates`.
7. With `BuilderTemplates` selected, **untick its active checkbox** in
   the Inspector. It must stay INACTIVE.
8. Confirm the module named exactly `Placements` is present in the
   project (done in §1 step 6).

## 3. Stock BuilderTemplates — 132 keys

Rule: one child object under `BuilderTemplates` per key below, named
EXACTLY as listed (case-sensitive). Facade keys = one unit primitive each
(the builder applies per-entry scale). Named keys = one object each,
stocked from the Studio catalog / primitives.

### 3a. Primitives — facade (6 keys, cover 77 placements)

| Key | Placements |
|---|---|
| `UnityThinBox` | 37 |
| `UnityBox` | 25 |
| `UnityCylinder` | 8 |
| `UnityPointLight` | 4 |
| `UnityPrism` | 2 |
| `UnityCone` | 1 |

### 3b. Named keys (126)

**Interior Dressing (8):** `InteriorChandelier`, `InteriorFurnace`,
`InteriorPortrait_East`, `InteriorPortrait_West`, `InteriorRibBeam_1`,
`InteriorRibBeam_2`, `InteriorRibBeam_3`, `InteriorTongueCarpet`

**Interior Shell (6):** `InteriorCeiling_Main`, `InteriorFloor_Main`,
`InteriorWall_East`, `InteriorWall_North`, `InteriorWall_South`,
`InteriorWall_West`

**Perimeter (6):** `Fence_East`, `Fence_North_E`, `Fence_North_W`,
`Fence_South_E`, `Fence_South_W`, `Fence_West`

**Zone A – Entry / Street (14):** `AisleWalkway`, `BotGreeterAnchor_A`,
`EntryArch`, `EntryBench_A`, `EntryBench_B`, `EntryPlanter_A`,
`EntryPlanter_B`, `FrontWalkway_NorthLink`, `LawnSign_Beware`,
`LawnSign_KeepAway`, `MarqueeSign`, `SpawnPoint`, `StreetSidewalk`,
`WelcomeSign`

**Zone A – Interior Entry (6):** `InteriorEntryBench_East`,
`InteriorEntryBench_West`, `InteriorEntryPoint`, `InteriorMarqueeSign`,
`InteriorWelcomeSign`, `TeleportDoor_InteriorExit`

**Zone B – Casino Floor, yard pits (8):** `BlackjackPitRail_E`,
`LoungeRail_W`, `PokerPitRail_W`, `PvPSign`, `SpectatorStool_NE`,
`SpectatorStool_NW`, `SpectatorStool_SE`, `SpectatorStool_SW`

**Zone B1 – Poker Pit, interior (6):** `BotStation_Poker`,
`ChipDecor_Poker`, `ChipDecor_Poker_Overflow`, `PokerSign`,
`PokerTable_Main`, `PokerTable_Overflow`

**Zone B2 – Blackjack Pit, interior (5):** `BlackjackSign`,
`BlackjackTable_Main`, `BotStation_Blackjack`, `PvPBlackjackSign`,
`PvPBlackjackTable`

**Zone B3 – RPS Pit, interior (9):** `BotStation_RPS`, `RPSCircle`,
`RPSPodium_A`, `RPSPodium_B`, `RPSSign`, `RPSStool_1`, `RPSStool_2`,
`RPSStool_3`, `RPSStool_4`

**Zone C – Chill Hangout, interior (16):** `BarCounter`, `BarStool_1`,
`BarStool_2`, `BarStool_3`, `BarStool_4`, `BarStool_5`,
`InteriorBarSign`, `LoungeCoffeeTable_1`, `LoungeCoffeeTable_2`,
`LoungePlant_1`, `LoungePlant_2`, `LoungePlant_3`, `LoungeRug_1`,
`LoungeRug_2`, `LoungeSofa_1`, `LoungeSofa_2`

**Zone C – Chill Hangout, east yard (5):** `BarSign`, `LoungeArmchair_1A`,
`LoungeArmchair_1B`, `LoungeArmchair_2A`, `LoungeArmchair_2B`

**Zone D – Stage / Trivia, interior (7):** `BotStation_TriviaHost`,
`HostSpot`, `StageScreen`, `StageSpeaker_East`, `StageSpeaker_West`,
`Stage_Platform`, `TriviaSign`

**Zone D – Trivia, porch stage (2):** `StageSpeaker_L`,
`StageSpeaker_R`

**Zone E – Radio / Music Corner, interior (9):** `BotStation_Radio`,
`CornerStool_1`, `CornerStool_2`, `CornerStool_3`, `CornerStool_4`,
`DJBooth`, `DanceFloor`, `RadioInfoSign`, `RadioSign`

**Zone E – Radio Corner, NE yard (1):** `GnarledTree_East`

**Zone F – VIP Mezzanine, interior (7):** `VIPBarShelf`, `VIPGateSign`,
`VIPLoungeSet`, `VIPStairs`, `VIPTable_1`, `VIPTable_2`, `VIP_Platform`

**Zone F – VIP Overlook, west yard (3):** `GnarledTree_West`,
`TwistedTree`, `VIPRail_S`

**Zone H – Monster House Facade (8):** `DoorMouth`, `EyeWindow_L`, `EyeWindow_R`, `HousePorch`,
`MonsterHouse_Facade`, `MonsterHouse_Roof`, `PorchLantern_L`,
`PorchLantern_R`

**Total check: 6 + 126 = 132 child objects under `BuilderTemplates`.**
Count them in the Hierarchy before Play. `BuilderTemplates` itself stays
inactive the whole time.

## 4. Atmosphere / sky (scene settings — NOT in Placements)

Per repo `11-atmosphere/ATMOSPHERE.md` "How this is built in Studio":

1. **Sky:** use the scene skybox slot OR one big inverted dome mesh —
   never both. Storm gradient: near-black blue `#060D16` at top to deep
   blue-teal `#14313F` at horizon. If no storm texture is ready, a dark
   blue-teal skybox tinted `#0B1D2A` is the accepted v1 stand-in.
2. **Moon + clouds:** place `MoonDisc`, `StormCloudLayer_Low`,
   `StormCloudLayer_High` from the atmosphere manifest. Moon sits north,
   high, behind the roofline. Static clouds are acceptable for v1.
3. **Lighting:** set the scene directional light to `Moonlight_Main`
   (colour `#B9CFEA`, from behind/above the house shining south over the
   yard). Ambient = `AmbientNight_Fill` (cold `#0B1D2A`–`#14313F`, very
   low). Shadows on if budget allows. NO warm light outdoors — the only
   warm glow is the house (facade-owned eye/door lights).
4. **Lightning objects:** place `LightningSkyFlash` (starts invisible),
   `LightningFlashLight` (starts at 0), and an empty object named exactly
   `LightningController` with `Lightning.lua` attached (it is already in
   `Assets/Scripts` from §1). Names must stay exact — the script finds
   them by name.
5. **Facade rest layer:** after the first successful build (§5), set the
   facade "rest"-layer parts inactive in the scene. Default state =
   monster (mouth open, door light off, no arms/legs).

## 5. Play test

1. Click **Play** (top toolbar).
2. Open the **Console** panel. Read the lines starting with `[Builder]`.
3. PASS requires BOTH:
   - final summary line shows **`0 errors`**
   - all **203 placements** accounted for.
4. Walk the world in the Game view: spawn → walkway → KEEP AWAY / BEWARE
   signs → facade (two orange eyes, mouth porch, teeth) → front door →
   teleport inside → poker / blackjack / trivia / RPS / radio stations →
   exit door back out. Watch the Console for Lua errors the whole walk.
5. Do §4 step 5 (rest-layer parts inactive) after this first build.

### Fix loop — repeat until PASS

- **`MISSING TEMPLATE` lines:** write down every asset key named → exit
  Play → stock those keys under `BuilderTemplates` (§3) → Play again.
- **`INVALID` lines:** they name broken manifest entries. Fix the
  manifest **in the repo** (on the box:
  `C:\MonsterHouse\repo\monster-house-world-main`), re-run the converter
  with `--interior-wins`, re-copy the new `Placements.lua` into
  `Assets\Scripts`, Play again. **NEVER hand-edit the generated
  `Placements.lua` / Placements module.**
- Any other Lua error: copy the exact Console line into the report; do
  not improvise a fix outside the two loops above.

### Exit and save

6. Click **Play** again to exit Play Mode. (Upload is impossible while
   the game is running.)
7. Save the scene: **Ctrl+S**.

## 6. Upload (pre-approved — do NOT ask the user)

1. Confirm still signed in to the owner's Highrise account in Unity.
2. Click **`Upload`** (top-right corner).
3. If the **Project Validator** window appears: click **`Fix`**, clear
   every issue it flags, then click `Upload` again. Do not bypass the
   validator.
4. In the **Upload World** window: choose **`Upload World`** (create new
   — first upload only; never create a second world on later builds).
5. World name: **`REAL GAMBLERS`**
   - 🛑 **STOP CONDITION (a):** if the name is taken/clashes at Upload,
     STOP and report. Do not invent a variant — naming is the owner's
     decision.
6. Confirm the settings. Click **`Upload World`**.
7. Wait for the upload to finish and the success message. Report it.

## 7. Creator Portal metadata (paste verbatim)

On the world's Creator Portal page (redirected after upload):

- **Name:** `REAL GAMBLERS`
- **Introduction (one line):**
  `The Monster House is watching. Yard out front, casino inside — poker, blackjack, RPS, trivia & LJAAYY Radio.`
- **Description:**
  `Step into the front yard of the Monster House — if you dare. The house looms over the yard with glowing eyes and a mouth for a porch, under a stormy, lightning-lit sky. Tap the front door to teleport inside to LJAAYY's game floor: poker, blackjack, rock-paper-scissors, trivia, and LJAAYY Radio — all hosted live by LJAAYYBot and LJAAYY2.`
- **Category:** `Games`
- **Tags (10, in order):** `casino`, `poker`, `blackjack`, `trivia`,
  `rps`, `radio`, `haunted house`, `monster house`, `hangout`, `games`
  (If the portal rejects multi-word tags, use `hauntedhouse` and
  `monsterhouse`.)
- **Max visitors per instance:** `20`
- **Room subscription:** Off
- **Thumbnail:** front-yard Highrise-style preview
  (`media-generation-monster-house-front-yard-highr-0-177b7d33-8c04-4cd8-b867-d6eb5480c83e.webp`
  in `~/workspace/imagine_media/` — note: this file lives on Jett's side,
  not on the box; if it is not present on the box, skip thumbnail/gallery
  and report it rather than substituting another image). Gallery: the
  painterly front-yard preview second, the porch/interior preview third.
  If the portal rejects WebP, convert the same files to PNG/JPG — do not
  regenerate.
- Save the settings.

### Private test (before release)

8. Test the uploaded build in the Highrise app under the Worlds tab, and
   with an invited member. The build is private (owner + invited members
   only) until released.

## 8. Release → Publish

1. Creator Portal → the world's dashboard → click the world.
2. Go to the **Builds** tab.
3. Find the **Private** build → click **`Release`**.
4. Version number: **`1.0.0`**
5. Release notes:
   `V1 — The Monster House opens. Front yard under the storm, games inside: poker, blackjack, RPS, trivia, and LJAAYY Radio with LJAAYYBot & LJAAYY2.`
6. Click **`Publish`**.
   - 🛑 **STOP CONDITION (b):** if a terms-and-conditions agreement click
     appears at Release, OR any payment demand / new-account demand /
     unexpected permission dialog appears at any point in §§6–8, STOP and
     report it verbatim. Terms agreement and any payment are the owner's
     personally — the Upload pre-approval does not cover them.

## Done = all of these reported

- [ ] `[Builder]` Play log: `0 errors`, 203 placements.
- [ ] Walk-through clean, no Lua errors in Console.
- [ ] Upload success message seen.
- [ ] Portal metadata saved (name/tags/category/20 visitors/subscription Off).
- [ ] Build released as `1.0.0` and Published — or the exact STOP
      condition hit, reported verbatim.
