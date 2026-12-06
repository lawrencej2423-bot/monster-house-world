# WIRING RUN SHEET — Monster House World, Remaining Stations

*Companion to `WIRING_PLAN.md` (same folder). The plan says WHAT and WHY; this sheet is the
click-level HOW, ordered to minimize Play sessions and saves. Execute top to bottom; do not
reorder phases. Anything the plan left UNKNOWN is flagged in the Ambiguities section at the
end — where a step depends on one, the step says so. Do not improvise past a flag.*

**Already done and verified — NOT in this sheet:** TeleportDoor_Yard wiring; the exit door
(separate crew — this sheet only *tests* it in the final loop, S59); PokerTable_Main wiring
(PokerStation + TapHandler + trigger ring, saved and verified); CardStationShared +
PartyGameCommon modules attached to WorldBuilder.

**Scope of this sheet:** 3 card tables, all party-game wiring, 3 UI documents, the Lightning
attach + verification, one fair tap test, and the final full-loop verification.
Totals: 17 Lua component adds, 6 TapHandlers, 8 collider adds/edits, 2 new empty objects,
3 UI Documents, 2 scene saves (3 only if the tap-test fallback branch triggers).

---

## Ground rules (read once, apply everywhere)

- **BuiltWorld clones only.** Every placed name exists TWICE: an inactive template under
  `BuilderTemplates` and the real clone under `BuiltWorld`. Always select the object under
  **BuiltWorld**. Never attach anything to a template.
- **RDP password: TYPE it, never paste.** Pasting into the Fleet Manager form corrupts it.
  Sessions last ~60 minutes and a second driver evicts the first; if evicted, reconnect and
  type the password again.
- **The "6" key types "2" in Unity Transform fields.** Read back EVERY numeric field after
  typing it (click another object, click back, compare). Same for object names after a rename.
- **Save method — the only one that works through this RDP client:** exit Play first, close
  Unity with its window X, click **Save** on the "Scene(s) Have Been Modified" dialog, then
  verify the save from outside (scene-file mtime + GUID counts via SSM Run Command). File >
  Save does NOT persist here.
- **Never save while SpawnPoint is displaced.** Test spawn positions are in-memory only;
  SpawnPoint is restored to (20, 0, 3) and read back before every save in this sheet.
- **No SerializeFields exist in any of these scripts.** Every script self-configures from its
  GameObject's exact name. If the Inspector seems to demand a value, STOP — that is never
  expected in this sheet.
- **Judge results by what you can see** (character location, on-screen prompt, sign text,
  Console line). TeleportDoor Lua prints do not reach the Console; station results are judged
  by any observable response, exactly as each test step defines.

## Legend — the five micro-procedures every step uses

- **L1 — Select the BuiltWorld object:** Hierarchy search box → type the exact name → expand
  `BuiltWorld` in the results → click the clone under it → confirm the Inspector title shows
  the exact name and the object is active.
- **L2 — Add a Lua component:** With the object selected: Inspector → **Add Component** →
  type the script name without `.lua` (e.g. `PokerStation`) → click the result → confirm the
  Inspector now shows the component with the type this sheet states (e.g.
  "PokerStation (ClientAndServer)").
- **L3 — Add a TapHandler:** Add Component → type `TapHandler` → click it → verify defaults:
  Check Distance ✓, Distance **1**, Move To ✓, Move Target None. Change nothing.
- **L4 — Add a Box Collider:** Add Component → type `Box Collider` → click it → set the
  fields the step specifies → read back every field.
- **L5 — Create an empty object at scene root:** Hierarchy → right-click empty space →
  Create Empty → with it selected, right-click → Rename → type the exact name → Enter →
  read the name back in the Hierarchy → confirm Transform Position (0, 0, 0).
- **L6 — Add a UI Document:** Add Component → type `UI Document` → click it → in the
  **Source Asset** field, click the picker circle → select the UXML the step names → if the
  editor offers a panel/output mode choice, choose **world-space** → confirm the Source
  Asset field now shows the UXML name.
- **L7 — Save + verify (the close-Unity method):** Exit Play if in Play → close Unity via
  its window X → "Scene(s) Have Been Modified" dialog → **Save** → wait for Unity to fully
  close → verify via SSM Run Command: `Room.unity` LastWriteTime is fresh AND the GUID
  counts match the table for that save (see S43). Do not reopen Unity until verification
  passes.

---

## Session A — attach everything, then Save #1

### Pre-flight (no edits yet)

- **S1.** Connect to the desktop (Fleet Manager; TYPE the Administrator password). Open the
  MonsterHouse project in Unity 6000.0.67f1, scene `Room.unity`. Confirm the Console shows
  0 errors before touching anything. If it doesn't, STOP and record what it shows.
- **S2.** Pre-flight the PartyGameCommon fix: in the Project window, search
  `PartyGameCommon` → open the script → confirm `ANCHOR_POS` holds the INTERIOR coordinates
  — BotStation_TriviaHost (220.5, 0.6, 26.5), BotStation_RPS (207.5, 0, 13.5),
  BotStation_Radio (234, 0, 27.8) — and `PODIUM_POS` holds RPSPodium_A (205.5, 0, 10),
  RPSPodium_B (209.5, 0, 10). If YARD coordinates are there instead (e.g. Radio at
  (34, 0, 27.8), podiums at (5.5/9.5, 0, 10)), STOP: that is a code fix, not a wiring step.
- **S3.** Pre-flight the partners: Hierarchy search `BotStation_Poker` → the BuiltWorld
  clone exists (nothing to attach to it — existence is its whole job). Repeat for
  `BotStation_Blackjack`, `LightningSkyFlash`, `LightningFlashLight`. If any is missing,
  STOP and record which.
- **S4.** Pre-flight the assets: Project-window search confirms each of these exists —
  PokerStation.lua, BlackjackStation.lua, PartyGameChatHook.lua, StationPresence.lua,
  StationSpotTrigger.lua, RPSPodiumTrigger.lua, RPSArena.lua, TriviaStage.lua,
  RadioBooth.lua, RPSArenaUI.lua, TriviaScreenUI.lua, RadioBoothUI.lua, Lightning.lua, and
  the UXML files RPSArena.uxml, TriviaScreen.uxml, RadioBooth.uxml. If any is missing,
  STOP: that is a staging gap, not a wiring step.

### Phase 1 — the three remaining card tables (mirror the proven PokerTable_Main recipe exactly)

- **S5.** L1-select `PokerTable_Overflow` (BuiltWorld clone at (207.5, 0, 11)).
- **S6.** L2-add `PokerStation` — confirm it shows as ClientAndServer.
- **S7.** L3-add a TapHandler; verify the defaults listed in L3.
- **S8.** L4-add a Box Collider: tick **Is Trigger** ON, Center (0, 0, 0), Size (1, 1, 1)
  local — this is the presence ring, identical to PokerTable_Main's. Read back all fields.
  Then confirm the table's PRE-EXISTING solid Box Collider is still present with Is Trigger
  OFF — do not touch it. (Ring size: see Ambiguity A1 — mirror Main, do not enlarge.)
- **S9.** L1-select `BlackjackTable_Main` (219, 0, 18). L2-add `BlackjackStation`
  (ClientAndServer).
- **S10.** L3-add a TapHandler; verify defaults.
- **S11.** L4-add the ring Box Collider exactly as S8 (Is Trigger ON, Center (0, 0, 0),
  Size (1, 1, 1)); read back; confirm the existing solid collider is untouched.
- **S12.** L1-select `PvPBlackjackTable` (219, 0, 11). L2-add `BlackjackStation` — the SAME
  script; there is no separate PvP script. Confirm ClientAndServer.
- **S13.** L3-add a TapHandler; verify defaults.
- **S14.** L4-add the ring Box Collider exactly as S8; read back; confirm the existing solid
  collider is untouched.

### Phase 2 — party-game bridge objects (two new empties)

- **S15.** L5-create an empty object at scene root; rename it exactly `PartyGameBridge`;
  read the name back. (Placement is a plan UNKNOWN — scene root (0, 0, 0) is the sheet's
  choice; see Ambiguity A4.)
- **S16.** With PartyGameBridge selected, L2-add `PartyGameChatHook` (ClientAndServer).
  No collider, no TapHandler.
- **S17.** L5-create a second empty object at scene root; rename it exactly
  `PartyGameStations`; read the name back.
- **S18.** With PartyGameStations selected, L2-add `StationPresence` (ClientAndServer).
  No collider, no TapHandler.

### Phase 3 — party anchors and RPS podiums (spot triggers)

- **S19.** L1-select `BotStation_TriviaHost` (220.5, 0.6, 26.5). L2-add
  `StationSpotTrigger` — confirm it shows as **Client** type.
- **S20.** Give TriviaHost its trigger: if it already has a Box Collider, tick **Is Trigger**
  ON on it and leave its size as-is; if it has none, L4-add a Box Collider with Is Trigger
  ON, Center (0, 0.5, 0), Size (2, 2, 2). Read back. (Starting size is a judgment call —
  Ambiguity A3; Session C presence legs validate it.)
- **S21.** L1-select `BotStation_RPS` (207.5, 0, 13.5). L2-add `StationSpotTrigger` (Client).
- **S22.** Trigger for BotStation_RPS: repeat S20 exactly.
- **S23.** L1-select `BotStation_Radio` (234, 0, 27.8). L2-add `StationSpotTrigger` (Client).
- **S24.** Trigger for BotStation_Radio: repeat S20 exactly.
- **S25.** L1-select `RPSPodium_A` (205.5, 0, 10). L2-add `RPSPodiumTrigger` (Client).
- **S26.** Trigger for RPSPodium_A: repeat S20 exactly.
- **S27.** L1-select `RPSPodium_B` (209.5, 0, 10). L2-add `RPSPodiumTrigger` (Client).
- **S28.** Trigger for RPSPodium_B: repeat S20 exactly.

### Phase 4 — RPS circle, trivia screen, DJ booth

- **S29.** L1-select `RPSCircle` (207.5, 0, 10). L2-add `RPSArena` (ClientAndServer).
- **S30.** L3-add a TapHandler to RPSCircle; verify defaults. Add NO collider — the plan
  specifies none for the circle; leave any collider it already has exactly as-is
  (Ambiguity A6).
- **S31.** L1-select `StageScreen` (220.5, 3.2, 29.5). L2-add `TriviaStage`
  (ClientAndServer). (The script's internal hook name is "TriviaScreen" — the OBJECT stays
  named `StageScreen`. Do not rename it.)
- **S32.** L3-add a TapHandler to StageScreen; verify defaults.
- **S33.** L1-select `DJBooth` (234, 0, 27). L2-add `RadioBooth` (ClientAndServer).
- **S34.** L3-add a TapHandler to DJBooth; verify defaults.

### Phase 5 — the three world-space UI documents

- **S35.** L1-select `RPSSign` (207.5, 1.8, 7.8). L2-add `RPSArenaUI` (UI type).
- **S36.** L6-add a UI Document to RPSSign; Source Asset = **RPSArena.uxml**. Then open
  RPSArena.uxml from the Project window (read-only) and confirm it contains the label name
  `rpsBannerLabel` — it must match the script's Bind exactly. (Host-object detail:
  Ambiguity A5 — both script and document go on RPSSign per the plan; record any deviation
  the editor forces, do not silently accept a different host.)
- **S37.** L1-select `StageScreen` again. L2-add `TriviaScreenUI` (UI type) — this is the
  SECOND Lua component on StageScreen. If the editor refuses a second Lua component,
  STOP and record it (Ambiguity A7); do not improvise a workaround.
- **S38.** L6-add a UI Document to StageScreen; Source Asset = **TriviaScreen.uxml**;
  confirm the UXML contains the label name `triviaScreenLabel`.
- **S39.** L1-select `RadioSign` (234, 4.5, 27). L2-add `RadioBoothUI` (UI type).
- **S40.** L6-add a UI Document to RadioSign; Source Asset = **RadioBooth.uxml**; confirm
  the UXML contains the label name `radioSignLabel`.

### Phase 6 — Lightning

- **S41.** L1-select `LightningController` (20, 0, 15). L2-add `Lightning`
  (ClientAndServer). No collider, no TapHandler — the object stays invisible. Attach
  NOTHING to `LightningSkyFlash` or `LightningFlashLight`; the script finds them by name.
  (This attach is in scope because the Session C lightning verification is impossible
  without it — the plan calls this attach the only pending atmosphere wiring. See
  Ambiguity A8.)

### Save #1

- **S42.** L7-save: close Unity via its X → Save on the dialog. All Phase 1–6 work is now
  either persisted or lost — do not proceed until S43 passes.
- **S43.** Verify the save via SSM Run Command before reopening Unity:
  (a) `Room.unity` LastWriteTime is fresh (after this session's start);
  (b) GUID counts in `Room.unity` match this table — get each script's GUID from the
  `guid:` line of its `.lua.meta` file in Assets and count occurrences of that GUID in the
  scene file (PokerStation's GUID is already known: `343290addebc3af47838fbb62d2ad525`):

  | Lua script | Instances in saved scene after this sheet |
  |---|---|
  | PokerStation.lua | **2** (PokerTable_Main pre-existing + Overflow) |
  | BlackjackStation.lua | **2** |
  | PartyGameChatHook.lua | **1** |
  | StationPresence.lua | **1** |
  | StationSpotTrigger.lua | **3** |
  | RPSPodiumTrigger.lua | **2** |
  | RPSArena.lua | **1** |
  | TriviaStage.lua | **1** |
  | RadioBooth.lua | **1** |
  | RPSArenaUI.lua | **1** |
  | TriviaScreenUI.lua | **1** |
  | RadioBoothUI.lua | **1** |
  | Lightning.lua | **1** |

  (c) Name counts in the scene file: `PartyGameBridge` = 1, `PartyGameStations` = 1.
  Any mismatch → STOP, reopen Unity, find the missing attach, redo from S42. Do not start
  Session B on an unverified save.

---

## Session B — the FAIR tap test (PokerTable_Main)

*Why this design: the earlier click test was inconclusive because the clicks landed on the
interior floor ~21 units from the table (TapHandler range is 1) and the preview character
cannot be driven. This test puts the character next to the table by spawn, the same
spawn-overlap method that proved the doors.*

- **S44.** Reopen the project. Select the ACTIVE `SpawnPoint` (the scene-root prefab
  instance, NOT the template). Set its Position to **(207.5, 0, 16.6)** — right against
  PokerTable_Main's south edge. ⚠️ Two of these digits are 6s and the RDP client types "6"
  as "2": type each field, press Enter, then click another object, click back, and READ
  BACK all three fields — they must show exactly X 207.5, Y 0, Z 16.6. Do NOT save.
- **S45.** Press Play. Wait for the scene to settle (ignore the transient "Untitled / No
  cameras rendering" glitch if it appears; it clears in ~20 s). Pan the RTS camera to the
  interior poker table (WASD pans, mouse wheel zooms). Click DIRECTLY on PokerTable_Main —
  up to 3 clicks, pausing a few seconds between them.
- **S46.** Judge and record. **PASS** = ANY observable response: an on-screen prompt or UI
  change, chat text, a Console line about the tap/seat/station, or the character visibly
  moving toward the table (TapHandler Move To). **FAIL** = none of those after 3 clicks.
  Either way, ALSO record verbatim any Console errors from station ServerAwake (a missing
  `BotStation_Poker` or an unreachable CardStationShared complaint would surface here).
  Exit Play. If PASS → go to S49. If FAIL → Branch B, S47.
- **S47.** *(Branch B only — taps on clones do not reach station scripts.)* Exit Play if
  still in it. Apply the door pattern per the Fallback Table below: for each affected
  station, create a FRESH scene-root object carrying the station's exact name, script,
  TapHandler and trigger(s) at the station's position, and rename the BuiltWorld clone to
  `<Name>_Visual` (it keeps visuals + its solid collider, nothing else). Do PokerTable_Main
  first (it is the test case), then the three tables wired in Phase 1 the same way.
- **S48.** *(Branch B only.)* Retest: SpawnPoint is still at (207.5, 0, 16.6) in memory —
  confirm by read-back — then Play and click the fresh PokerTable_Main object up to
  3 times. Judge exactly as S46 and record the result. Exit Play. (Party-game and surface
  objects wired on clones in Phases 3–5 get the same fallback treatment in a later session
  if this retest passes; record that as pending rather than extending this session.)
- **S49.** Restore SpawnPoint: select it, set Position to **(20, 0, 3)**, read back all
  three fields. Then L7-save (close Unity → Save dialog). Verify via Run Command: scene
  mtime is fresh. (Session B changes nothing else that needs a GUID recount — unless
  Branch B ran, in which case recount the four card-station scripts against the S43 table
  before continuing.)

---

## Session C — lightning + the full player loop

*Method note: the editor preview character cannot be driven, so every loop leg uses the
spawn-overlap method — set SpawnPoint (read back), Play, observe, exit Play. Teleports are
judged by where the character ends up, never by logs. SpawnPoint edits in this session are
in-memory only until the final restore + save (S60–S62).*

- **S50.** Yard + lightning leg. Reopen the project if needed; SpawnPoint should already be
  (20, 0, 3) — verify by read-back. Play. Confirm the character stands in the yard on the
  spawn platform. Then watch for up to ~25 seconds: a lightning strike = `LightningSkyFlash`
  sky pulse and `LightningFlashLight` peak TOGETHER (cycle is every ~7–18 s). PASS = at
  least one full strike seen and the scene returns to its rest state. Exit Play.
- **S51.** Door-in leg. Set SpawnPoint to **(20, 0, 22.6)** (inside the yard-door trigger;
  mind the 6 → read back). Play. PASS = character is INSIDE at (220, 0, 3). If FAIL, record
  it — the door belongs to the door crew; do not touch door objects in this session — and
  continue with the interior legs anyway. Exit Play.
- **S52.** Presence leg — trivia. Set SpawnPoint to **(220.5, 0.6, 26.5)** (exactly on
  BotStation_TriviaHost). Play. PASS = the presence claim is accepted: no rejection error
  in the Console (a rejection at this exact spot means the PartyGameCommon tables or the
  S20 trigger size are wrong — record the Console line verbatim). Exit Play.
- **S53.** Presence leg — RPS anchor. SpawnPoint **(207.5, 0, 13.5)**. Play. Judge as S52.
  Exit Play.
- **S54.** Presence leg — radio anchor. SpawnPoint **(234, 0, 27.8)**. Play. Judge as S52.
  Exit Play.
- **S55.** Podium legs. SpawnPoint **(205.5, 0, 10)** → Play → PASS = RPSPodium_A occupancy
  registers under that exact name. Exit Play. Then SpawnPoint **(209.5, 0, 10)** → Play →
  PASS = RPSPodium_B registers. Exit Play.
- **S56.** RPS circle tap leg. SpawnPoint **(207.5, 0, 11.5)** (just south of RPSCircle).
  Play. Click directly on RPSCircle (up to 3 clicks). PASS = the RPSSign banner re-displays
  (the `rpsBannerLabel` text renders/updates). Exit Play.
- **S57.** Trivia screen tap leg. SpawnPoint **(220.5, 0, 28.8)** (below the screen). Play.
  Click directly on StageScreen (up to 3 clicks). PASS = the trivia label re-renders
  (`triviaScreenLabel`). If the only response is a distance refusal, record it verbatim —
  that still proves the tap path reaches the script, and the screen's height is a design
  fact, not a wiring failure. Exit Play.
- **S58.** Radio booth tap leg. SpawnPoint **(234, 0, 25.5)**. Play. Click directly on
  DJBooth (up to 3 clicks). PASS = the radio sign re-renders (`radioSignLabel`) or an
  equivalent observable response. Exit Play.
- **S59.** Exit-door leg. SpawnPoint **(220, 0, 0.9)** (inside the exit trigger). Play.
  PASS = character is back in the YARD at (20, 0, 21.5). If FAIL, record it for the door
  crew — do not modify door objects in this session. Exit Play.
- **S60.** Restore SpawnPoint to **(20, 0, 3)**; read back all three fields. (The scene
  file's SpawnPoint position cannot be reliably parsed — it is a prefab instance — so this
  read-back IS the verification. Do not skip it.)
- **S61.** Name audit: Hierarchy-search each of these names and confirm exactly ONE active
  BuiltWorld hit each: PokerTable_Overflow, BlackjackTable_Main, PvPBlackjackTable,
  PartyGameBridge, PartyGameStations, BotStation_TriviaHost, BotStation_RPS,
  BotStation_Radio, RPSPodium_A, RPSPodium_B, RPSCircle, RPSSign, StageScreen, DJBooth,
  RadioSign, LightningController. Record any name with 0 or 2+ active hits.
- **S62.** Final save: L7-save (close Unity → Save dialog). Verify via Run Command: scene
  mtime fresh AND the full S43 GUID count table still matches. Wiring is done only when
  S50–S59 results are recorded and this save verifies. (Upload/publish is a separate,
  later step — not part of this sheet.)

---

## Fallback Table — if Session B proves taps on BuiltWorld clones do not fire (Branch B)

*The door pattern, per station, one line each. In every case: the FRESH scene-root object
takes the station's EXACT name (scripts key their identity off `self.gameObject.name`) plus
the script, TapHandler and trigger(s) at the station's coordinates; the BuiltWorld clone is
renamed `<Name>_Visual` and keeps visuals + its solid collider only. Fresh objects are
created and wired with the same legend procedures (L1–L5).*

| Station | Fallback in one line |
|---|---|
| `PokerTable_Main` | Fresh root `PokerTable_Main` + PokerStation + TapHandler + trigger ring at (207.5, 0, 18); clone → `PokerTable_Main_Visual`. (Retrofit — Main was wired on the clone in the earlier session.) |
| `PokerTable_Overflow` | Fresh root `PokerTable_Overflow` + PokerStation + TapHandler + trigger ring at (207.5, 0, 11); clone → `PokerTable_Overflow_Visual`. |
| `BlackjackTable_Main` | Fresh root `BlackjackTable_Main` + BlackjackStation + TapHandler + trigger ring at (219, 0, 18); clone → `BlackjackTable_Main_Visual`. |
| `PvPBlackjackTable` | Fresh root `PvPBlackjackTable` + BlackjackStation + TapHandler + trigger ring at (219, 0, 11); clone → `PvPBlackjackTable_Visual`. |
| `BotStation_TriviaHost` | Fresh root `BotStation_TriviaHost` + StationSpotTrigger + trigger collider at (220.5, 0.6, 26.5); clone → `BotStation_TriviaHost_Visual` (visual marker only). |
| `BotStation_RPS` | Fresh root `BotStation_RPS` + StationSpotTrigger + trigger collider at (207.5, 0, 13.5); clone → `BotStation_RPS_Visual`. |
| `BotStation_Radio` | Fresh root `BotStation_Radio` + StationSpotTrigger + trigger collider at (234, 0, 27.8); clone → `BotStation_Radio_Visual`. |
| `RPSPodium_A` | Fresh root `RPSPodium_A` + RPSPodiumTrigger + trigger collider at (205.5, 0, 10); clone → `RPSPodium_A_Visual`. |
| `RPSPodium_B` | Fresh root `RPSPodium_B` + RPSPodiumTrigger + trigger collider at (209.5, 0, 10); clone → `RPSPodium_B_Visual`. |
| `RPSCircle` | Fresh root `RPSCircle` + RPSArena + TapHandler at (207.5, 0, 10); clone → `RPSCircle_Visual`. |
| `StageScreen` | Fresh root `StageScreen` + TriviaStage + TapHandler at the screen's transform; the UI document stays on the visible screen surface — if the editor requires TriviaScreenUI to sit with its document, move script + document to the fresh object too and record the deviation (Ambiguity A5). |
| `DJBooth` | Fresh root `DJBooth` + RadioBooth + TapHandler at (234, 0, 27); clone → `DJBooth_Visual`. |
| `RPSSign` / `RadioSign` | No tap is involved; only if the UI script does not run on the clone — fresh root object with the exact name at the sign's transform carrying the UI script + its document; clone → `<Name>_Visual`. |
| `PartyGameBridge` / `PartyGameStations` | Already fresh scene-root objects by construction (Phase 2) — no fallback needed. |

---

## Ambiguities flagged, NOT resolved (from WIRING_PLAN.md's UNKNOWN register + as-built facts)

- **A1 — Ring trigger size.** The plan (§1b) suggests the seat ring should extend ≈ the
  table + ~4 units (`SEAT_MAX_DISTANCE = 4`, CardStationShared.lua:23), but the ring
  actually wired onto PokerTable_Main — the proven recipe this sheet mirrors — is
  footprint-only: local Size (1, 1, 1). The sheet mirrors Main for consistency across all
  four tables. Which size is *correct* can only be settled by a walk-in prompt test, which
  the undriveable preview character cannot perform; flagged for a future in-game check.
- **A2 — Table TapHandler collider, solid or trigger?** Plan UNKNOWN #1: only the ring is
  specified as a trigger. Precedent from PokerTable_Main: the pre-existing solid collider
  was left untouched and a second collider was added as the ring. The sheet follows that
  precedent on all three tables; the underlying question stays open in the plan.
- **A3 — Anchor/podium trigger sizes.** Plan UNKNOWN #2: no sizes in any source. S20's
  (2, 2, 2) at Center (0, 0.5, 0) — or reusing an existing collider as-is — is a stated
  starting point, validated by the Session C presence legs (S52–S55). If a claim does not
  fire at the exact anchor point, enlarging the trigger is the recorded follow-up, not a
  mid-session guess.
- **A4 — PartyGameBridge / PartyGameStations placement.** Plan UNKNOWN #3: no manifest
  entry exists. The sheet places both at scene root (0, 0, 0); both scripts are
  position-independent (chat hook / claim validator), so any active root placement works.
- **A5 — UI script host vs UXML surface.** Plan UNKNOWN #6: sources say only "world-space
  UI on [the surface]". The sheet attaches each UI script AND its document to the named
  surface object (RPSSign / StageScreen / RadioSign). If the editor forces a different
  host, record the deviation in the session report — do not silently accept it.
- **A6 — RPSCircle collider.** The plan states no collider for the circle itself, yet a
  TapHandler normally needs a collider to receive taps. The sheet adds none and leaves any
  existing collider untouched (S30). If S56 shows the circle untappable, that is a recorded
  follow-up, not an improvisation.
- **A7 — Two Lua components on StageScreen.** StageScreen carries TriviaStage
  (ClientAndServer) + TriviaScreenUI (UI) per the plan (§1c) — but multi-Lua-component
  objects were an UNKNOWN on the module carrier (plan §3). If the editor refuses the
  second component at S37, stop and record; the workaround belongs to a plan revision.
- **A8 — Lightning attach scope.** The commissioning task named only lightning
  *verification*; the attach (S41) is included because verification is impossible without
  it, and the plan (§1d) identifies this attach as the only pending atmosphere wiring.
- **A9 — Loop method substitution.** The plan's Step 8 says "walking the player loop"; the
  preview character cannot be driven (proven repeatedly on this project), so Session C
  executes the same loop as per-leg spawn-overlap checks. Tap legs are judged by
  response-or-refusal, presence legs by claim acceptance — the strongest verdicts this
  editor can produce.
- **A10 — Exit-door dependency.** The exit door's restoration belongs to a separate crew.
  S51/S59 test it as part of the loop; failures are recorded for that crew and never
  repaired inside this sheet's sessions.
