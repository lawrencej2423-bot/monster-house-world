# Monster House — Placements / Templates Coverage (Crew 2, LOCAL ONLY)

Date: 2026-12-05 (local check only — no downloads, no EC2/AWS access)
Sources checked:
- `ec2-setup/editor-build/placements.json` — the placements data actually used by the editor build
- `ec2-setup/editor-build/make_placements_json.py`, `WorldBuilderEditor.cs`, `editor-build/README.md`
- `ec2-setup/TEMPLATE_STOCKING_LIST.md` — the stocking/template list
- `repo/12-finisher/convert_placements.py` — converter that generated the placements (interior-wins)
- Repo manifests: `repo/01-layout/layout_manifest.json`, `repo/02-house-facade/facade_manifest.json`,
  `repo/06-assets/assets_manifest.json`, `repo/10-interior/interior_manifest.json`,
  `repo/11-atmosphere/atmosphere_manifest.json`
- Full local file tree under `~/workspace/highrise-bot/world-building/` (and a prefab/unity search under `~/workspace/highrise-bot/`)

## Headline numbers

| Measure | Count |
|---|---|
| Total placements in `placements.json` | **203** |
| Distinct placement `name`s | 203 (every placement name is unique) |
| Distinct template keys referenced (the `asset` field) | **132** |
| Template keys in `TEMPLATE_STOCKING_LIST.md` | **132** (6 primitive + 126 named) |
| Referenced template keys with NO stocking entry | **0 — none** |
| Referenced template keys with a matching local template *file* | **0 — none exist locally for any key (see caveat)** |

Breakdown of the 203 placements by source part (from the converter, interior-wins):
interior 79, layout 47, facade 77. 50 duplicate names across layout/interior were
resolved interior-wins by the converter.

## How the 132 keys break down

### Primitive keys — 6 keys, covering 77 facade placements

Facade placement names (e.g. `HouseFoundation`, `LowerWall`, `SidingWrinkle_L1`,
`RoofFrontSlab`) are all distinct, but they clone one of 6 unit primitives via `asset`:

| Template key (`asset`) | Placements using it |
|---|---|
| `UnityThinBox` | 37 |
| `UnityBox` | 25 |
| `UnityCylinder` | 8 |
| `UnityPointLight` | 4 |
| `UnityPrism` | 2 |
| `UnityCone` | 1 |
| **Total** | **77** |

Local source for these 6 keys: they do **not** appear verbatim in any of the 5 repo
manifests. They are defined locally in `repo/12-finisher/convert_placements.py`
(the `PRIMITIVE_ASSETS` mapping, ~lines 86–99), which translates each facade part's
`buildFrom` string (e.g. "Unity thin box", "Unity point light", "Unity cone or
particle system") into the template key. They also have explicit entries in
`TEMPLATE_STOCKING_LIST.md` §1.

### Named keys — 126 keys, covering 126 placements

For every layout/interior placement, `asset` == the placement's own `name`
(the builder's defaulting rule), so each is used exactly once. All 126 are listed
in `TEMPLATE_STOCKING_LIST.md` §2, grouped by zone:

Interior Dressing (8), Interior Shell (6), Perimeter (6), Zone A Entry/Street (14),
Zone A Interior Entry (6), Zone B Casino Floor yard pits (8), Zone B1 Poker (6),
Zone B2 Blackjack (5), Zone B3 RPS (9), Zone C Chill Hangout interior (16),
Zone C east yard (5), Zone D Stage/Trivia interior (7), Zone D porch stage (2),
Zone E Radio interior (9), Zone E NE yard (1), Zone F VIP interior (7),
Zone F west yard (3), Zone H Facade background (8) = 126.

Full named-key list (each used once):
AisleWalkway, BarCounter, BarSign, BarStool_1, BarStool_2, BarStool_3, BarStool_4,
BarStool_5, BlackjackPitRail_E, BlackjackSign, BlackjackTable_Main,
BotGreeterAnchor_A, BotStation_Blackjack, BotStation_Poker, BotStation_RPS,
BotStation_Radio, BotStation_TriviaHost, ChipDecor_Poker,
ChipDecor_Poker_Overflow, CornerStool_1, CornerStool_2, CornerStool_3,
CornerStool_4, DJBooth, DanceFloor, DoorMouth, EntryArch, EntryBench_A,
EntryBench_B, EntryPlanter_A, EntryPlanter_B, EyeWindow_L, EyeWindow_R,
Fence_East, Fence_North_E, Fence_North_W, Fence_South_E, Fence_South_W, Fence_West,
FrontWalkway_NorthLink, GnarledTree_East, GnarledTree_West, HostSpot, HousePorch,
InteriorBarSign, InteriorCeiling_Main, InteriorChandelier,
InteriorEntryBench_East, InteriorEntryBench_West, InteriorEntryPoint,
InteriorFloor_Main, InteriorFurnace, InteriorMarqueeSign, InteriorPortrait_East,
InteriorPortrait_West, InteriorRibBeam_1, InteriorRibBeam_2, InteriorRibBeam_3,
InteriorTongueCarpet, InteriorWall_East, InteriorWall_North, InteriorWall_South,
InteriorWall_West, InteriorWelcomeSign, LawnSign_Beware, LawnSign_KeepAway,
LoungeArmchair_1A, LoungeArmchair_1B, LoungeArmchair_2A, LoungeArmchair_2B,
LoungeCoffeeTable_1, LoungeCoffeeTable_2, LoungePlant_1, LoungePlant_2,
LoungePlant_3, LoungeRail_W, LoungeRug_1, LoungeRug_2, LoungeSofa_1, LoungeSofa_2,
MarqueeSign, MonsterHouse_Facade, MonsterHouse_Roof, PokerPitRail_W, PokerSign,
PokerTable_Main, PokerTable_Overflow, PorchLantern_L, PorchLantern_R,
PvPBlackjackSign, PvPBlackjackTable, PvPSign, RPSCircle, RPSPodium_A,
RPSPodium_B, RPSSign, RPSStool_1, RPSStool_2, RPSStool_3, RPSStool_4,
RadioInfoSign, RadioSign, SpawnPoint, SpectatorStool_NE, SpectatorStool_NW,
SpectatorStool_SE, SpectatorStool_SW, StageScreen, StageSpeaker_East,
StageSpeaker_L, StageSpeaker_R, StageSpeaker_West, Stage_Platform,
StreetSidewalk, TeleportDoor_InteriorExit, TriviaSign, TwistedTree, VIPBarShelf,
VIPGateSign, VIPLoungeSet, VIPRail_S, VIPStairs, VIPTable_1, VIPTable_2,
VIP_Platform, WelcomeSign.

## Coverage verdict (stocking-entry criterion)

**Every referenced template name has a matching stocking entry.**
Programmatic comparison of the distinct `asset` set in `placements.json` (132)
against the keys listed in `TEMPLATE_STOCKING_LIST.md` (132, after ignoring
non-key backticked tokens in that file such as `BuilderTemplates`, `Placements`,
`entry.asset`) gives:

- Referenced keys missing from the stocking list: **NONE**
- List of referenced names with NO matching local stocking source: **(empty)**

## Caveat — stocking entry ≠ local file (important)

No referenced template has a matching local *file*, for any of the 132 keys:

- No file in `~/workspace/highrise-bot/world-building/` is named after any
  template key (checked all file names, any extension).
- There are **zero** `.prefab`, `.unity`, `.asset`, `.fbx`, or `.obj` files
  anywhere under `~/workspace/highrise-bot/`. The local tree is docs, Lua,
  JSON manifests, UXML, one C# editor script, and Python converters only.

That is by design in the project's own docs, not a gap in the list: templates are
**scene objects that must be created/stocked inside Unity** under the inactive
`BuilderTemplates` root (one child per key, named exactly as listed) — see
`ec2-setup/editor-build/README.md`, `repo/05-builder/BUILDER.md`, and
`repo/12-finisher/FINISHER_RUNBOOK.md` §4. So local coverage proves the build
*would* find every template **if** the 132 objects were stocked in the scene on
the build machine; this local check cannot verify that stocking actually exists
in the Unity scene (that lives on the EC2 project, which was out of scope).

## Special case

- `SpawnPoint`: referenced once (`asset` = `SpawnPoint`, at 20, 0, 3) and present
  in the stocking list, but `WorldBuilderEditor.cs` deliberately skips it
  (`SkipName`) because it already exists in the scene. Hence the editor build's
  expected result in the README: `placed=202 skipped=1 missing=0`.
