# BuilderTemplates Stocking List — Monster House World

Generated from the `Placements` module produced by
`12-finisher/convert_placements.py . --interior-wins` (203 placements:
79 interior, 47 layout, 77 facade — duplicates resolved interior-wins).

How the builder resolves a template key (`05-builder/builder.lua`):
`entry.asset` if the entry carries one, otherwise the entry's own
`name`. In this module only facade entries carry `asset` (mapped from
their `buildFrom` by the converter); every layout/interior entry keys
on its own name. Stock one child object per key below under the
inactive `BuilderTemplates` scene object, named exactly as listed.

## 1. Primitive templates (facade — stock ONE unit primitive per key)

Each facade placement clones the unit primitive and applies its own
per-entry `scale`, so one template per key covers every use.

| Template key | Placements using it | Facade zones |
|---|---|---|
| `UnityThinBox` | 37 | Facade |
| `UnityBox` | 25 | Facade |
| `UnityCylinder` | 8 | Facade |
| `UnityPointLight` | 4 | Facade |
| `UnityPrism` | 2 | Facade |
| `UnityCone` | 1 | Facade |

Primitive keys: **6**, covering **77** facade placements.

## 2. Named templates (layout + interior — key = the placement's own name)

One template per key. Grouped by the zone of the placement that uses it.

### Interior Dressing (8 keys)

- `InteriorChandelier`
- `InteriorFurnace`
- `InteriorPortrait_East`
- `InteriorPortrait_West`
- `InteriorRibBeam_1`
- `InteriorRibBeam_2`
- `InteriorRibBeam_3`
- `InteriorTongueCarpet`

### Interior Shell (6 keys)

- `InteriorCeiling_Main`
- `InteriorFloor_Main`
- `InteriorWall_East`
- `InteriorWall_North`
- `InteriorWall_South`
- `InteriorWall_West`

### Perimeter (6 keys)

- `Fence_East`
- `Fence_North_E`
- `Fence_North_W`
- `Fence_South_E`
- `Fence_South_W`
- `Fence_West`

### Zone A - Entry / Street (14 keys)

- `AisleWalkway`
- `BotGreeterAnchor_A`
- `EntryArch`
- `EntryBench_A`
- `EntryBench_B`
- `EntryPlanter_A`
- `EntryPlanter_B`
- `FrontWalkway_NorthLink`
- `LawnSign_Beware`
- `LawnSign_KeepAway`
- `MarqueeSign`
- `SpawnPoint`
- `StreetSidewalk`
- `WelcomeSign`

### Zone A - Interior Entry (6 keys)

- `InteriorEntryBench_East`
- `InteriorEntryBench_West`
- `InteriorEntryPoint`
- `InteriorMarqueeSign`
- `InteriorWelcomeSign`
- `TeleportDoor_InteriorExit`

### Zone B - Casino Floor (yard pits) (8 keys)

- `BlackjackPitRail_E`
- `LoungeRail_W`
- `PokerPitRail_W`
- `PvPSign`
- `SpectatorStool_NE`
- `SpectatorStool_NW`
- `SpectatorStool_SE`
- `SpectatorStool_SW`

### Zone B1 - Poker Pit (Interior) (6 keys)

- `BotStation_Poker`
- `ChipDecor_Poker`
- `ChipDecor_Poker_Overflow`
- `PokerSign`
- `PokerTable_Main`
- `PokerTable_Overflow`

### Zone B2 - Blackjack Pit (Interior) (5 keys)

- `BlackjackSign`
- `BlackjackTable_Main`
- `BotStation_Blackjack`
- `PvPBlackjackSign`
- `PvPBlackjackTable`

### Zone B3 - RPS Pit (Interior) (9 keys)

- `BotStation_RPS`
- `RPSCircle`
- `RPSPodium_A`
- `RPSPodium_B`
- `RPSSign`
- `RPSStool_1`
- `RPSStool_2`
- `RPSStool_3`
- `RPSStool_4`

### Zone C - Chill Hangout (Interior) (16 keys)

- `BarCounter`
- `BarStool_1`
- `BarStool_2`
- `BarStool_3`
- `BarStool_4`
- `BarStool_5`
- `InteriorBarSign`
- `LoungeCoffeeTable_1`
- `LoungeCoffeeTable_2`
- `LoungePlant_1`
- `LoungePlant_2`
- `LoungePlant_3`
- `LoungeRug_1`
- `LoungeRug_2`
- `LoungeSofa_1`
- `LoungeSofa_2`

### Zone C - Chill Hangout (east yard) (5 keys)

- `BarSign`
- `LoungeArmchair_1A`
- `LoungeArmchair_1B`
- `LoungeArmchair_2A`
- `LoungeArmchair_2B`

### Zone D - Stage / Trivia (Interior) (7 keys)

- `BotStation_TriviaHost`
- `HostSpot`
- `StageScreen`
- `StageSpeaker_East`
- `StageSpeaker_West`
- `Stage_Platform`
- `TriviaSign`

### Zone D - Trivia (porch stage) (2 keys)

- `StageSpeaker_L`
- `StageSpeaker_R`

### Zone E - Radio / Music Corner (Interior) (9 keys)

- `BotStation_Radio`
- `CornerStool_1`
- `CornerStool_2`
- `CornerStool_3`
- `CornerStool_4`
- `DJBooth`
- `DanceFloor`
- `RadioInfoSign`
- `RadioSign`

### Zone E - Radio Corner (NE yard) (1 keys)

- `GnarledTree_East`

### Zone F - VIP Mezzanine (Interior) (7 keys)

- `VIPBarShelf`
- `VIPGateSign`
- `VIPLoungeSet`
- `VIPStairs`
- `VIPTable_1`
- `VIPTable_2`
- `VIP_Platform`

### Zone F - VIP Overlook (west yard) (3 keys)

- `GnarledTree_West`
- `TwistedTree`
- `VIPRail_S`

### Zone H - Monster House Facade (background, not enterable) (8 keys)

- `DoorMouth`
- `EyeWindow_L`
- `EyeWindow_R`
- `HousePorch`
- `MonsterHouse_Facade`
- `MonsterHouse_Roof`
- `PorchLantern_L`
- `PorchLantern_R`

Named keys: **126**, covering **126** layout/interior placements.

## Total

**132 unique template keys** must be stocked under `BuilderTemplates`
(6 primitive + 126 named) for all 203 placements to build with no
`MISSING TEMPLATE` log lines.
