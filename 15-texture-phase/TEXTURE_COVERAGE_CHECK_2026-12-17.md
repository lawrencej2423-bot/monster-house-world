# Monster House — Texture Coverage Check 2026-12-17

LJ order 2026-12-17: everything textured, trees included, ready to drag and drop. Verification crew cross-check, read-only except this file. No sign-ins.

## Sources & method
- Piece list: `ec2-setup/shell-extension/sections/cum6_after_section_6.json` — **231 entries (224 active, 7 inactive)**. BuiltWorld count on record is unreconciled (230/231/234); this table covers all 231 cum6 entries so nothing in the build file is skipped. Any extra live-scene pieces (lights added Dec 6: mouth/sign lights; ExitDoor_Trigger) are not in cum6 — see §Missing from cum6.
- Done-state from S1–S4 records in `TEXTURE_S3_PORCH_SPEC.md`, `TEXTURE_S4_TRIM_SPEC.md`, PHOTO_GATE_VERDICT, and S5 gaps run sheet `TEXTURE_S5_GAPS_RUNSHEET.md` (written today by parallel crew).
- Materials existing on box: MH_Siding, MH_SidingDark, MH_Shingles, MH_PorchWood, MH_TrimWood, eyeorange, toothgrey. New needed: MH_BrickChimney, MH_Bark, MH_DoorWood, MH_SignWood.
- Method on box: GUI/Object Picker only, read back Element 0 every piece (hand-written .mat = proven failure).

## Summary counts (231 cum6 entries)

- VERIFY in scene: **113**
- GAP - assign: **48**
- DONE (S1-S4 / verified): **38**
- GAP - new material: **19**
- LEAVE (intentional): **8**
- INACTIVE/template: **5**

## GAPS LIST — assign these (drag-and-drop ready)

### MH_SidingDark (8)
`HouseFoundation`, `FoundationReturn_West`, `FoundationReturn_East`, `BackWall_Lower`, `BackWall_Upper`, `SideSidingWrinkle_W1`, `SideSidingWrinkle_E1`, `BackSidingWrinkle_R`

### MH_Siding (12)
`LowerWall`, `UpperWall`, `SideWall_West_Lower`, `SideWall_West_Upper`, `SideWall_East_Lower`, `SideWall_East_Upper`, `SideSidingWrinkle_W2`, `SideSidingWrinkle_E2`, `BackSidingWrinkle_L`, `EyeDormerBox_Right`, `GableEnd_West`, `GableEnd_East`

### MH_PorchWood (8)
`HouseFloor_Main`, `SecondStoreySlab`, `Fence_South_W`, `Fence_South_E`, `Fence_West`, `Fence_East`, `Fence_North_W`, `Fence_North_E`

### MH_TrimWood (3)
`CeilingBeam_1`, `CeilingBeam_2`, `CeilingBeam_3`

### MH_Shingles (15)
`PorchRoof_WestHalf`, `PorchRoof_EastHalf`, `PorchRoofPeak`, `DormerRoof_Right`, `ShingleSkirtBand`, `SkirtShard_1`, `SkirtShard_2`, `SkirtShard_3`, `SkirtShard_5`, `SkirtShard_6`, `RidgeCap`, `ShingleScatter_1`, `ShingleScatter_2`, `ShingleScatter_3`, `ShingleScatter_4`

### MH_DoorWood (MH_TrimWood dark red-brown tint duplicate) (1)
`FrontDoor_Open`

### MH_ShinglesDark / flat near-black (2)
`RoofHole_1`, `RoofHole_2`

### MH_BrickChimney (ambientCG Bricks073C CC0 1K) (5)
`ChimneyCrook_Base`, `ChimneyCrook_Band`, `ChimneyCrook_Elbow`, `ChimneyCrook_Top`, `ChimneyCrook_Cap`

### MH_Bark (Poly Haven tree_bark_03 CC0, ~0.5x dark tint) (11)
`GnarledTree_Left_Trunk`, `GnarledBranch_L1`, `GnarledBranch_L2`, `GnarledTree_Right_Trunk`, `GnarledBranch_R1`, `GnarledBranch_R2`, `GroveSilhouette_West`, `GroveSilhouette_East`, `TwistedTree`, `GnarledTree_West`, `GnarledTree_East`

### MH_SignWood (Planks039 lighter tint) (2)
`LawnSign_KeepAway`, `LawnSign_Beware`

**Total gap pieces: 67**

### Gaps the S5 run sheet MISSED (add to session)
- Side/back wrinkles: SideSidingWrinkle_W1/W2/E1/E2, BackSidingWrinkle_L/R (6) — alternate MH_Siding/MH_SidingDark.
- Foundation: HouseFoundation, FoundationReturn_West/East (3) — MH_SidingDark.
- HouseFloor_Main, SecondStoreySlab (2) — MH_PorchWood.
- CeilingBeam_1..3 (3) — MH_TrimWood.
- PorchRoof_WestHalf/EastHalf/PorchRoofPeak (3) — MH_Shingles (was undecided in every doc).
- RoofHole_1/2 (2) — dark void material, ambiguous, see table.
- Yard ground: **no yard-ground piece exists in cum6** — MH_DeadGrass from runsheet has nothing to assign in BuiltWorld; ground is presumably template terrain outside BuiltWorld. Verify in scene; if a ground mesh exists there, assign MH_DeadGrass (new, tiling 4,4+) or MH_PorchWood-dark fallback. Flagged, not counted above.

## Ambiguous / verify-in-scene (do not guess-assign)
- MonsterHouse_Facade & MonsterHouse_Roof: cum6 active=false yet S1/S2 assigned them (x2 / BuiltWorld instance) — confirm live instances before re-assigning; risk of texturing a template instead of the visible clone.
- Chimney_Small inactive — brick assignment invisible unless activated.
- PorchLantern_L/R, SmokeWisp, MistBand_Base — template/translucent; verify current material, never opaque-texture mist/smoke.
- All interior/entry/game template pieces (asset = own name): presumed stocked-template materials, never audited in S1–S5. Spot-check Element 0 for None/pink, especially signs/screens (PokerSign, RPSSign, StageScreen, RadioSign etc. carry UI/text — do not overwrite with wood). Anchors (SpawnPoint, BotStation_*, HostSpot, InteriorEntryPoint, BotGreeterAnchor_A) must be invisible.
- Sign text readability from spawn still unverified; MH_SignWood textures the board, does not fix text size.

## Missing from cum6 (live-scene only, from Dec 6 fix records)
- Mouth light + 2 sign lights (point lights, no material), EyeHalo already in cum6.
- ExitDoor_Trigger (invisible trigger, no texture), TeleportDoor visuals already listed.
- BuilderTemplates stock (132 templates) — inactive, do not assign.

## Full piece -> material table (all 231 cum6 entries)

### Interior shell/furniture (20)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| InteriorFloor_Main | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorCeiling_Main | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorWall_North | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorWall_South | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorWall_West | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorWall_East | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorRibBeam_1 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorRibBeam_2 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorRibBeam_3 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorChandelier | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| TeleportDoor_InteriorExit | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorMarqueeSign | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorWelcomeSign | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorEntryBench_West | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorEntryBench_East | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorTongueCarpet | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorPortrait_West | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorPortrait_East | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorFurnace | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |
| InteriorBarSign | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink in scene; only fix if broken |

### Anchors/stations (9)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| InteriorEntryPoint | True | VERIFY in scene | none - invisible anchor (verify) | must be invisible/no visible mesh; if visible box, hide or MH_TrimWood |
| BotStation_Poker | True | VERIFY in scene | none - invisible anchor (verify) | must be invisible/no visible mesh; if visible box, hide or MH_TrimWood |
| BotStation_Blackjack | True | VERIFY in scene | none - invisible anchor (verify) | must be invisible/no visible mesh; if visible box, hide or MH_TrimWood |
| BotStation_RPS | True | VERIFY in scene | none - invisible anchor (verify) | must be invisible/no visible mesh; if visible box, hide or MH_TrimWood |
| HostSpot | True | VERIFY in scene | none - invisible anchor (verify) | must be invisible/no visible mesh; if visible box, hide or MH_TrimWood |
| BotStation_TriviaHost | True | VERIFY in scene | none - invisible anchor (verify) | must be invisible/no visible mesh; if visible box, hide or MH_TrimWood |
| BotStation_Radio | True | VERIFY in scene | none - invisible anchor (verify) | must be invisible/no visible mesh; if visible box, hide or MH_TrimWood |
| SpawnPoint | True | VERIFY in scene | none - invisible anchor (verify) | must be invisible/no visible mesh; if visible box, hide or MH_TrimWood |
| BotGreeterAnchor_A | True | VERIFY in scene | none - invisible anchor (verify) | must be invisible/no visible mesh; if visible box, hide or MH_TrimWood |

### Entry/yard/interior game pieces (78)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| PokerTable_Main | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| PokerTable_Overflow | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| PokerSign | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| ChipDecor_Poker | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| ChipDecor_Poker_Overflow | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| BlackjackTable_Main | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| PvPBlackjackTable | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| BlackjackSign | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| PvPBlackjackSign | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| RPSCircle | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| RPSPodium_A | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| RPSPodium_B | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| RPSSign | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| RPSStool_1 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| RPSStool_2 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| RPSStool_3 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| RPSStool_4 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| LoungeSofa_1 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| LoungeSofa_2 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| LoungeRug_1 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| LoungeRug_2 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| LoungeCoffeeTable_1 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| LoungeCoffeeTable_2 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| BarCounter | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| BarStool_1 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| BarStool_2 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| BarStool_3 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| BarStool_4 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| BarStool_5 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| LoungePlant_1 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| LoungePlant_2 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| LoungePlant_3 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| Stage_Platform | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| StageScreen | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| StageSpeaker_West | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| StageSpeaker_East | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| TriviaSign | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| DJBooth | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| RadioSign | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| RadioInfoSign | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| DanceFloor | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| CornerStool_1 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| CornerStool_2 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| CornerStool_3 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| CornerStool_4 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| VIP_Platform | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| VIPStairs | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| VIPGateSign | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| VIPTable_1 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| VIPTable_2 | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| VIPLoungeSet | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| VIPBarShelf | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| EntryArch | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| MarqueeSign | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| WelcomeSign | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| EntryPlanter_A | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| EntryPlanter_B | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| EntryBench_A | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| EntryBench_B | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| AisleWalkway | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| StreetSidewalk | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| FrontWalkway_NorthLink | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| PvPSign | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| SpectatorStool_NE | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| SpectatorStool_NW | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| SpectatorStool_SE | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| SpectatorStool_SW | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| PokerPitRail_W | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| BlackjackPitRail_E | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| LoungeRail_W | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| LoungeArmchair_1A | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| LoungeArmchair_1B | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| LoungeArmchair_2A | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| LoungeArmchair_2B | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| BarSign | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| StageSpeaker_L | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| StageSpeaker_R | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |
| VIPRail_S | True | VERIFY in scene | template material (own asset) - keep | not covered by S1-S5; check Element 0 not None/pink; signs/screens keep their UI/text materials |

### Facade (1)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| MonsterHouse_Facade | False | VERIFY in scene | MH_Siding | S1 assigned x2 in scene (template+clone) but cum6 entry active=false; confirm which instances exist, do not duplicate |

### Foundation (3)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| HouseFoundation | True | GAP - assign | MH_SidingDark | runsheet lowest course; NOT in S5 - missed |
| FoundationReturn_West | True | GAP - assign | MH_SidingDark | runsheet lowest course; NOT in S5 - missed |
| FoundationReturn_East | True | GAP - assign | MH_SidingDark | runsheet lowest course; NOT in S5 - missed |

### Walls/gables/dormer box (9)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| LowerWall | True | GAP - assign | MH_Siding | runsheet: big walls ideally MH_Siding_Tiled2 (2,1) variant - optional |
| UpperWall | True | GAP - assign | MH_Siding | runsheet: big walls ideally MH_Siding_Tiled2 (2,1) variant - optional |
| SideWall_West_Lower | True | GAP - assign | MH_Siding | runsheet: big walls ideally MH_Siding_Tiled2 (2,1) variant - optional |
| SideWall_West_Upper | True | GAP - assign | MH_Siding | runsheet: big walls ideally MH_Siding_Tiled2 (2,1) variant - optional |
| SideWall_East_Lower | True | GAP - assign | MH_Siding | runsheet: big walls ideally MH_Siding_Tiled2 (2,1) variant - optional |
| SideWall_East_Upper | True | GAP - assign | MH_Siding | runsheet: big walls ideally MH_Siding_Tiled2 (2,1) variant - optional |
| EyeDormerBox_Right | True | GAP - assign | MH_Siding | runsheet: big walls ideally MH_Siding_Tiled2 (2,1) variant - optional |
| GableEnd_West | True | GAP - assign | MH_Siding | runsheet: big walls ideally MH_Siding_Tiled2 (2,1) variant - optional |
| GableEnd_East | True | GAP - assign | MH_Siding | runsheet: big walls ideally MH_Siding_Tiled2 (2,1) variant - optional |

### Corner boards (2)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| CornerBoard_West | True | DONE (S1-S4 / verified) | MH_TrimWood |  |
| CornerBoard_East | True | DONE (S1-S4 / verified) | MH_TrimWood |  |

### Back wall (2)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| BackWall_Lower | True | GAP - assign | MH_SidingDark | S5 says dark; runsheet says MH_Siding tiled - either, pick dark per S5 |
| BackWall_Upper | True | GAP - assign | MH_SidingDark | S5 says dark; runsheet says MH_Siding tiled - either, pick dark per S5 |

### Floor/ceiling slab (2)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| HouseFloor_Main | True | GAP - assign | MH_PorchWood | runsheet house floor/2nd-storey ceiling = porch planks; NOT in S5 - missed |
| SecondStoreySlab | True | GAP - assign | MH_PorchWood | runsheet house floor/2nd-storey ceiling = porch planks; NOT in S5 - missed |

### Ceiling beams (3)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| CeilingBeam_1 | True | GAP - assign | MH_TrimWood | flagged undecided S4; recommend trim; NOT in S5 |
| CeilingBeam_2 | True | GAP - assign | MH_TrimWood | flagged undecided S4; recommend trim; NOT in S5 |
| CeilingBeam_3 | True | GAP - assign | MH_TrimWood | flagged undecided S4; recommend trim; NOT in S5 |

### Wrinkles/nose (3)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| SidingWrinkle_L1 | True | DONE (S1-S4 / verified) | MH_SidingDark |  |
| SidingWrinkle_R1 | True | DONE (S1-S4 / verified) | MH_SidingDark |  |
| NosePoint_Hub | True | DONE (S1-S4 / verified) | MH_SidingDark |  |

### Wrinkles (front) (3)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| SidingWrinkle_L2 | True | DONE (S1-S4 / verified) | MH_Siding |  |
| SidingWrinkle_R2 | True | DONE (S1-S4 / verified) | MH_Siding |  |
| SidingWrinkle_Centre | True | DONE (S1-S4 / verified) | MH_Siding |  |

### Wrinkles (side/back) (6)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| SideSidingWrinkle_W1 | True | GAP - assign | MH_SidingDark | alternate like front; NOT in S1/S5 - missed |
| SideSidingWrinkle_W2 | True | GAP - assign | MH_Siding | NOT in S1/S5 lists - missed |
| SideSidingWrinkle_E1 | True | GAP - assign | MH_SidingDark | alternate like front; NOT in S1/S5 - missed |
| SideSidingWrinkle_E2 | True | GAP - assign | MH_Siding | NOT in S1/S5 lists - missed |
| BackSidingWrinkle_L | True | GAP - assign | MH_Siding | NOT in S1/S5 lists - missed |
| BackSidingWrinkle_R | True | GAP - assign | MH_SidingDark | alternate like front; NOT in S1/S5 - missed |

### Legacy templates (2)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| HousePorch | False | INACTIVE/template | - | active=false, do not assign |
| DoorMouth | False | INACTIVE/template | - | active=false, do not assign |

### Porch (5)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| PorchFloor | True | DONE (S1-S4 / verified) | MH_PorchWood |  |
| PorchSteps | True | DONE (S1-S4 / verified) | MH_PorchWood |  |
| PorchPostSet | True | DONE (S1-S4 / verified) | MH_PorchWood |  |
| PorchRail_Low | True | DONE (S1-S4 / verified) | MH_PorchWood |  |
| PorchFloor_LowerJaw | True | DONE (S1-S4 / verified) | MH_PorchWood |  |

### Mouth shadow (1)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| PorchInteriorShadow | True | LEAVE (intentional) | as-is shadow slab |  |

### Porch roof (3)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| PorchRoof_WestHalf | True | GAP - assign | MH_Shingles | undecided in all prior docs; recommend shingles to match roof; NOT in S5 - missed |
| PorchRoof_EastHalf | True | GAP - assign | MH_Shingles | undecided in all prior docs; recommend shingles to match roof; NOT in S5 - missed |
| PorchRoofPeak | True | GAP - assign | MH_Shingles | undecided in all prior docs; recommend shingles to match roof; NOT in S5 - missed |

### Lanterns (2)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| PorchLantern_L | True | VERIFY in scene | template material (own asset) | check Element 0 not None/pink; if flat, MH_TrimWood frame |
| PorchLantern_R | True | VERIFY in scene | template material (own asset) | check Element 0 not None/pink; if flat, MH_TrimWood frame |

### Front door (1)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| FrontDoor_Open | True | GAP - new material | MH_DoorWood (MH_TrimWood dark red-brown tint duplicate) | S5 default |

### Door glow (2)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| DoorGlow_Plane | True | LEAVE (intentional) | glow material as-is |  |
| DoorLightSpill | True | LEAVE (intentional) | glow material as-is |  |

### Lights (4)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| DoorLight_Pool | True | LEAVE (intentional) | no material - point lights |  |
| EyeHalo_Left | True | LEAVE (intentional) | no material - point lights |  |
| EyeHalo_Right | True | LEAVE (intentional) | no material - point lights |  |
| MoonRimLight | True | LEAVE (intentional) | no material - point lights |  |

### Mouth (1)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| MouthInterior_Black | True | LEAVE (intentional) | flat black void (MH_MouthBlack) | never texture |

### Teeth (16)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| UpperTooth_1 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |
| UpperTooth_2 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |
| UpperTooth_3 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |
| UpperTooth_4 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |
| UpperTooth_5 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |
| UpperTooth_6 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |
| UpperTooth_7 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |
| UpperTooth_8 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |
| UpperTooth_9 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |
| LowerTooth_1 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |
| LowerTooth_2 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |
| LowerTooth_3 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |
| LowerTooth_4 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |
| LowerTooth_5 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |
| LowerTooth_6 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |
| LowerTooth_7 | True | DONE (S1-S4 / verified) | toothgrey #54646E | never white/even, do not touch |

### Eye templates (2)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| EyeWindow_L | False | INACTIVE/template | - | active=false |
| EyeWindow_R | False | INACTIVE/template | - | active=false |

### Eyes (2)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| EyeWindow_Left_Flat | True | DONE (S1-S4 / verified) | eyeorange #FFA63D emissive | do not touch |
| EyeWindow_Right_4Pane | True | DONE (S1-S4 / verified) | eyeorange #FFA63D emissive | do not touch |

### Dormer/ridge/skirt/scatter (12)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| DormerRoof_Right | True | GAP - assign | MH_Shingles | ridge ideally dark tint variant, plain ok |
| ShingleSkirtBand | True | GAP - assign | MH_Shingles | ridge ideally dark tint variant, plain ok |
| SkirtShard_1 | True | GAP - assign | MH_Shingles | ridge ideally dark tint variant, plain ok |
| SkirtShard_2 | True | GAP - assign | MH_Shingles | ridge ideally dark tint variant, plain ok |
| SkirtShard_3 | True | GAP - assign | MH_Shingles | ridge ideally dark tint variant, plain ok |
| SkirtShard_5 | True | GAP - assign | MH_Shingles | ridge ideally dark tint variant, plain ok |
| SkirtShard_6 | True | GAP - assign | MH_Shingles | ridge ideally dark tint variant, plain ok |
| RidgeCap | True | GAP - assign | MH_Shingles | ridge ideally dark tint variant, plain ok |
| ShingleScatter_1 | True | GAP - assign | MH_Shingles | ridge ideally dark tint variant, plain ok |
| ShingleScatter_2 | True | GAP - assign | MH_Shingles | ridge ideally dark tint variant, plain ok |
| ShingleScatter_3 | True | GAP - assign | MH_Shingles | ridge ideally dark tint variant, plain ok |
| ShingleScatter_4 | True | GAP - assign | MH_Shingles | ridge ideally dark tint variant, plain ok |

### Brow/rear fascia (4)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| EaveBeam_West | True | DONE (S1-S4 / verified) | MH_TrimWood |  |
| EaveBeam_CentreDip | True | DONE (S1-S4 / verified) | MH_TrimWood |  |
| EaveBeam_East | True | DONE (S1-S4 / verified) | MH_TrimWood |  |
| RearEaveBeam | True | DONE (S1-S4 / verified) | MH_TrimWood |  |

### Roof (3)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| SkirtShard_4 | True | DONE (S1-S4 / verified) | MH_Shingles |  |
| RoofFrontSlab | True | DONE (S1-S4 / verified) | MH_Shingles |  |
| RoofRearSlab | True | DONE (S1-S4 / verified) | MH_Shingles |  |

### Roof legacy (1)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| MonsterHouse_Roof | False | VERIFY in scene | MH_Shingles | S2 assigned BuiltWorld instance; cum6 active=false - confirm instance |

### Chimney legacy (1)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| Chimney_Small | False | INACTIVE/template | MH_BrickChimney if ever activated | active=false; S5 lists it - assigning inactive is harmless but not visible |

### Roof holes (2)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| RoofHole_1 | True | GAP - assign | MH_ShinglesDark / flat near-black | AMBIGUOUS: no doc; holes should read dark void, not bright shingles; NOT in S5 - missed |
| RoofHole_2 | True | GAP - assign | MH_ShinglesDark / flat near-black | AMBIGUOUS: no doc; holes should read dark void, not bright shingles; NOT in S5 - missed |

### Chimney (5)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| ChimneyCrook_Base | True | GAP - new material | MH_BrickChimney (ambientCG Bricks073C CC0 1K) |  |
| ChimneyCrook_Band | True | GAP - new material | MH_BrickChimney (ambientCG Bricks073C CC0 1K) |  |
| ChimneyCrook_Elbow | True | GAP - new material | MH_BrickChimney (ambientCG Bricks073C CC0 1K) |  |
| ChimneyCrook_Top | True | GAP - new material | MH_BrickChimney (ambientCG Bricks073C CC0 1K) |  |
| ChimneyCrook_Cap | True | GAP - new material | MH_BrickChimney (ambientCG Bricks073C CC0 1K) |  |

### Smoke (1)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| SmokeWisp | True | VERIFY in scene | SmokeWispMat (existing in project per S1 inventory) | confirm still assigned; translucent, do not texture opaque |

### Trees/branches (11)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| GnarledTree_Left_Trunk | True | GAP - new material | MH_Bark (Poly Haven tree_bark_03 CC0, ~0.5x dark tint) | TwistedTree/GnarledTree_* are own-asset templates - check if template material already bark-like; assign MH_Bark for consistency per LJ everything-textured order |
| GnarledBranch_L1 | True | GAP - new material | MH_Bark (Poly Haven tree_bark_03 CC0, ~0.5x dark tint) | TwistedTree/GnarledTree_* are own-asset templates - check if template material already bark-like; assign MH_Bark for consistency per LJ everything-textured order |
| GnarledBranch_L2 | True | GAP - new material | MH_Bark (Poly Haven tree_bark_03 CC0, ~0.5x dark tint) | TwistedTree/GnarledTree_* are own-asset templates - check if template material already bark-like; assign MH_Bark for consistency per LJ everything-textured order |
| GnarledTree_Right_Trunk | True | GAP - new material | MH_Bark (Poly Haven tree_bark_03 CC0, ~0.5x dark tint) | TwistedTree/GnarledTree_* are own-asset templates - check if template material already bark-like; assign MH_Bark for consistency per LJ everything-textured order |
| GnarledBranch_R1 | True | GAP - new material | MH_Bark (Poly Haven tree_bark_03 CC0, ~0.5x dark tint) | TwistedTree/GnarledTree_* are own-asset templates - check if template material already bark-like; assign MH_Bark for consistency per LJ everything-textured order |
| GnarledBranch_R2 | True | GAP - new material | MH_Bark (Poly Haven tree_bark_03 CC0, ~0.5x dark tint) | TwistedTree/GnarledTree_* are own-asset templates - check if template material already bark-like; assign MH_Bark for consistency per LJ everything-textured order |
| GroveSilhouette_West | True | GAP - new material | MH_Bark (Poly Haven tree_bark_03 CC0, ~0.5x dark tint) | TwistedTree/GnarledTree_* are own-asset templates - check if template material already bark-like; assign MH_Bark for consistency per LJ everything-textured order |
| GroveSilhouette_East | True | GAP - new material | MH_Bark (Poly Haven tree_bark_03 CC0, ~0.5x dark tint) | TwistedTree/GnarledTree_* are own-asset templates - check if template material already bark-like; assign MH_Bark for consistency per LJ everything-textured order |
| TwistedTree | True | GAP - new material | MH_Bark (Poly Haven tree_bark_03 CC0, ~0.5x dark tint) | TwistedTree/GnarledTree_* are own-asset templates - check if template material already bark-like; assign MH_Bark for consistency per LJ everything-textured order |
| GnarledTree_West | True | GAP - new material | MH_Bark (Poly Haven tree_bark_03 CC0, ~0.5x dark tint) | TwistedTree/GnarledTree_* are own-asset templates - check if template material already bark-like; assign MH_Bark for consistency per LJ everything-textured order |
| GnarledTree_East | True | GAP - new material | MH_Bark (Poly Haven tree_bark_03 CC0, ~0.5x dark tint) | TwistedTree/GnarledTree_* are own-asset templates - check if template material already bark-like; assign MH_Bark for consistency per LJ everything-textured order |

### Signs (2)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| LawnSign_KeepAway | True | GAP - new material | MH_SignWood (Planks039 lighter tint) | whole board+post piece; do not enlarge text without LJ say-so; text readability still unverified |
| LawnSign_Beware | True | GAP - new material | MH_SignWood (Planks039 lighter tint) | whole board+post piece; do not enlarge text without LJ say-so; text readability still unverified |

### Fence (6)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| Fence_South_W | True | GAP - assign | MH_PorchWood | own-asset templates; assign for consistency |
| Fence_South_E | True | GAP - assign | MH_PorchWood | own-asset templates; assign for consistency |
| Fence_West | True | GAP - assign | MH_PorchWood | own-asset templates; assign for consistency |
| Fence_East | True | GAP - assign | MH_PorchWood | own-asset templates; assign for consistency |
| Fence_North_W | True | GAP - assign | MH_PorchWood | own-asset templates; assign for consistency |
| Fence_North_E | True | GAP - assign | MH_PorchWood | own-asset templates; assign for consistency |

### Mist (1)
| Piece | Active | Status | Material | Note |
|---|---|---|---|---|
| MistBand_Base | True | VERIFY in scene | as-is / translucent mist | AMBIGUOUS no doc; do NOT make opaque textured; leave if translucent |

## Drag-and-drop order for the session
1. Reuse-material gaps first (zero downloads): siding walls/gables/wrinkles/foundation, shingles dormer/ridge/skirt/scatter/porch-roof, porch-wood fence/floor/slab, trim ceiling beams.
2. New materials: MH_BrickChimney, MH_Bark, MH_DoorWood, MH_SignWood (GUI/Object Picker, URP Lit, Metallic 0, Smoothness 0.5).
3. Verify-only sweep: lanterns, smoke, mist, interior/entry Element 0 spot-check, anchors invisible.
4. Save, GUID-count diff vs backup, private re-upload to existing Monster House world, in-app screenshots. No Release/Publish.

