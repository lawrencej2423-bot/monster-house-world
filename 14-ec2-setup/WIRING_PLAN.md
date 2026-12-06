# WIRING PLAN — Monster House World Interactivity

*Produced 2026-11-23, after the static build (202 objects under BuiltWorld, saved, Play-verified).
Evidence-based: every requirement cites file:line in the repo (`~/workspace/highrise-bot/world-building/repo/`)
or the staged placements (`ec2-setup/fix-deploy/Placements.lua`). Anything the sources don't answer is
marked **UNKNOWN** — do not guess past those flags.*

---

## 0. Headline findings (read first)

1. **There are NO `--!SerializeField`s in any staged script.** Grep over `03-scripts-card-games/`,
   `04-scripts-party-games/`, `10-interior/TeleportDoor.lua`, and `11-atmosphere/Lightning.lua` returns
   zero SerializeFields. Every script self-configures from its **GameObject's exact name** plus hard-coded
   tables. Consequence: *no Inspector value entry is needed anywhere in this phase.* The per-object work is
   only: add the Lua component, add Collider(s), add TapHandler where listed, add UI documents where listed.
2. **`TeleportDoor_Yard` is NOT in the built scene.** The 203 placements contain only the interior exit
   door. The yard door exists solely as a spec in `10-interior/interior_manifest.json` → `door_linkage`
   ("status: TO BE PLACED"). It must be created before the teleport spine can work (§2, Step 0).
3. **`PartyGameCommon.lua`'s validation tables still hold YARD coordinates** (`ANCHOR_POS`
   `shared/PartyGameCommon.lua:30-34`, `PODIUM_POS` `:46-49` — e.g. `BotStation_Radio` (34,0,27.8),
   podiums (5.5/9.5,0,10)), while the built stations are at **interior coordinates (+200 X)**.
   `StationPresence.lua:43` validates claims against `ANCHOR_POS` and `RPSArena.lua:87` against
   `PODIUM_POS`, with `MAX_SPOT_DISTANCE = 1.5` (`PartyGameCommon.lua:54`). As shipped, every party-game
   presence claim would be rejected. **A code fix to those two tables is a pre-wiring blocker** (§5 Step 0).
   The card games do NOT have this problem: "live distance checks use the actual object transform, not
   this copy" (`CardStationShared.lua:32-34`).
4. **Module scripts and `require()` — the Placements lesson applies.** The 03/04 READMEs describe
   `CardStationShared` and `PartyGameCommon` as "present in the project" / "referenced by `require`,
   not attached" (`03-scripts-card-games/README.md:17,78`; `04-.../README.md:50-52`). But the verified
   Highrise behaviour is that `require()` finds a Module **behaviour attached to an active GameObject**
   in the scene — a bare file in Assets is not enough (`ec2-setup/HIGHRISE_API_RESEARCH.md:25,421-425`;
   that is exactly why the Placements module is attached to WorldBuilder). **Plan: attach both module
   scripts to an active carrier object** (WorldBuilder, alongside builder + Placements) in addition to
   their project presence. This contradicts the section READMEs, which predate the require() discovery;
   the Play test in Step 2 settles it (station ServerAwake logs a missing-anchor/config failure if the
   module isn't reachable).
5. **Sign text updates are unimplemented.** `PokerSign` / `BlackjackSign` are referenced in config only
   (`CardStationShared.lua:50,62,74`); forwarding the sign line to a UILabel is an explicit TODO in both
   station scripts (`PokerStation.lua:122-125`, `BlackjackStation.lua:130-132`). **No attach is needed
   for the hanging signs in v1** — the stations run, the signs just won't change text yet.
6. **Root SCRIPTS.md starters are out of scope.** `WelcomeGreeter`, `ScoreSystem`/`CoinCollector`,
   `LeaderboardBoard`, `WorldChatCommands` (`SCRIPTS.md:44-45,105-107,219-220,303`) have **no placements
   in the built scene** — there are no coin/board/greeter objects to wire. DESIGN.md §5/§6 confirms game
   logic lives in the bots and v1 scene scripting is only the station/door set below.

---

## 1. Attach matrix

Coordinates are the **built (interior)** positions from `fix-deploy/Placements.lua`. "Exists" = the object
is in the built scene under that exact name. All Lua components are added to the BuiltWorld object of that
name unless stated otherwise.

### 1a. Teleport doors — see §2 for the full spec

| Target object | Exists? | Script (type) | Extra components | Config |
|---|---|---|---|---|
| `TeleportDoor_Yard` (20, 0, 22.6) | **NO — create** | `TeleportDoor.lua` (ClientAndServer) ×1 copy | Trigger Collider (vol Z 22.0–23.2, ~3 × 2 × 1.2) + TapHandler | None — hard-coded `DOORS` table |
| `TeleportDoor_InteriorExit` (220, 0, 0.9) | Yes (`Placements.lua:23`) | `TeleportDoor.lua` (ClientAndServer) ×1 copy | Trigger Collider (vol Z 0.2–1.6) + TapHandler | None — hard-coded `DOORS` table |

### 1b. Card stations (03-scripts-card-games)

Per-table recipe, identical for all four tables (`README.md:72-80` "Studio setup checklist (per table object)";
script headers `PokerStation.lua:25-28`, `BlackjackStation.lua:32-35`):

- Station script attached (matching game).
- **Collider + TapHandler** on the table ("tap = sit/stand", `README.md:76`). ⚠️ Whether this Collider is
  solid or a trigger is **UNKNOWN** — only the ring is called a trigger in the sources. Default to solid
  (it is the table body) and let the Step-2 Play check judge.
- **Trigger Collider covering the seat ring** (walk-up prompt, `README.md:77`). Exact ring size is
  **UNKNOWN** in the sources; the server validates taps within `SEAT_MAX_DISTANCE = 4`
  (`CardStationShared.lua:23`), so size the ring ≈ the table + ~4 units and verify in Play.
- Object name must be **exact** — identity is `self.gameObject.name` (`PokerStation.lua:54`,
  `BlackjackStation.lua:61`) and config is keyed by it (`CardStationShared.lua:31`).
- No seat GameObjects exist or are needed — seats are logical counts (poker 8, blackjack 7;
  `CardStationShared.lua:45,57,69,81`). Dealer spot is never a seat (`CardStationShared.lua:37-38`).

| Target object | Coords | Script (type) | Extra components | Partner that must exist (Find-checked at ServerAwake) |
|---|---|---|---|---|
| `PokerTable_Main` | 207.5, 0, 18 (`Placements.lua:32`) | `PokerStation.lua` (ClientAndServer) | Collider + TapHandler + ring trigger Collider | `BotStation_Poker` (207.5, 0, 20.2) — `GameObject.Find` check `PokerStation.lua:134`; config `CardStationShared.lua:48` |
| `PokerTable_Overflow` | 207.5, 0, 11 (`Placements.lua:33`) | `PokerStation.lua` (ClientAndServer) | Same recipe | `BotStation_Poker` (same anchor serves both tables, `README.md:29`) |
| `BlackjackTable_Main` | 219, 0, 18 (`Placements.lua:38`) | `BlackjackStation.lua` (ClientAndServer) | Same recipe | `BotStation_Blackjack` (219, 0, 19.8) — `BlackjackStation.lua:143`; config `CardStationShared.lua:72` |
| `PvPBlackjackTable` | 219, 0, 11 (`Placements.lua:39`) | `BlackjackStation.lua` (ClientAndServer) — **same script; there is no separate PvP script** (`BlackjackStation.lua:5-7`, `README.md:19`) | Same recipe | `BotStation_Blackjack` (`CardStationShared.lua:84`) |

Partner anchors `BotStation_Poker` / `BotStation_Blackjack` themselves get **nothing attached and no
collider** — the station scripts only check they exist (`README.md:32-34`). Do **not** put
StationSpotTrigger on them; that script belongs only to the three party anchors (§1c).

Module dependency for all four: `require("CardStationShared")` (`PokerStation.lua:30`,
`BlackjackStation.lua:37`) → see §3.

### 1c. Party games (04-scripts-party-games)

Section checklist quoted: "1. Module script PartyGameCommon present … 2. Empty objects PartyGameBridge
(ChatHook) and PartyGameStations (StationPresence) … 3. Trigger Colliders on the three anchor objects +
both RPS podiums; TapHandlers on StageScreen, DJBooth, RPSCircle. 4. UI documents for the three .uxml
files, output set to world-space on their surfaces" (`04-scripts-party-games/README.md:87-94`).

| Target object | Coords | Script (type) | Extra components | Notes / evidence |
|---|---|---|---|---|
| `PartyGameBridge` | **Create — empty object, no placement/coords in any manifest (UNKNOWN placement; put it anywhere sensible, e.g. scene root near origin)** | `PartyGameChatHook.lua` (ClientAndServer) | None stated | "attach to ONE empty object in the scene (suggested name: PartyGameBridge). This is the ONLY chat hook in this section" (`shared/PartyGameChatHook.lua:2-5`); the bot↔world display bridge (`README.md:53-54`) |
| `PartyGameStations` | **Create — empty object (same UNKNOWN placement)** | `StationPresence.lua` (ClientAndServer) | None on its own object | "attach to ONE empty object … (suggested name: PartyGameStations)" (`shared/StationPresence.lua:2-3`); server-validates the trigger claims from StationSpotTrigger (`StationPresence.lua:7-9`) |
| `BotStation_TriviaHost` | 220.5, 0.6, 26.5 (`Placements.lua:71`) | `StationSpotTrigger.lua` (Client) | **Trigger Collider** | "attach to EACH station anchor object that has a Collider set as a trigger" (`shared/StationSpotTrigger.lua:2-4`); fires its own object name as the spot name (`:19,27`). Co-located with `HostSpot` by design |
| `BotStation_RPS` | 207.5, 0, 13.5 (`Placements.lua:47`) | `StationSpotTrigger.lua` (Client) | **Trigger Collider** | Same as above; anchor name constant `PartyGameCommon.lua:24` |
| `BotStation_Radio` | 234, 0, 27.8 (`Placements.lua:76`) | `StationSpotTrigger.lua` (Client) | **Trigger Collider** | Same as above; `PartyGameCommon.lua:25` |
| `RPSPodium_A` | 205.5, 0, 10 (`Placements.lua:44`) | `RPSPodiumTrigger.lua` (Client) | **Trigger Collider** | "attach to BOTH podium objects … each with a Collider set as a trigger" (`rps/RPSPodiumTrigger.lua:2-4`); object name IS the podium name (`:4-6`) |
| `RPSPodium_B` | 209.5, 0, 10 (`Placements.lua:45`) | `RPSPodiumTrigger.lua` (Client) | **Trigger Collider** | Same as above |
| `RPSCircle` | 207.5, 0, 10 (`Placements.lua:43`) | `RPSArena.lua` (ClientAndServer) | **TapHandler** (nil-guarded in code, `RPSArena.lua:66`; required per checklist `README.md:91-92`). No Collider stated for the circle itself | "attach to the RPSCircle object" (`rps/RPSArena.lua:2-3`); `require("PartyGameCommon")` (`:17`) |
| `RPSSign` | 207.5, 1.8, 7.8 (`Placements.lua:46`) | `RPSArenaUI.lua` (UI) | World-space UI document from `rps/RPSArena.uxml` on this post | `--!Bind` label `rpsBannerLabel` (`RPSArenaUI.lua:14-15`) matches UXML name (`RPSArena.uxml:5`) |
| `StageScreen` | 220.5, 3.2, 29.5 (`Placements.lua:69`) | `TriviaStage.lua` (ClientAndServer) | **TapHandler** — "Requires a TapHandler on the screen object" (`trivia/TriviaStage.lua:60-62`) | Scripting hook name is `TriviaScreen` (`TriviaStage.lua:2-3`); the object stays named `StageScreen` |
| `StageScreen` (same object, UI layer) | — | `TriviaScreenUI.lua` (UI) | World-space UI document from `trivia/TriviaScreen.uxml` on the screen surface | `--!Bind` label `triviaScreenLabel` (`TriviaScreenUI.lua:15-16`) matches UXML (`TriviaScreen.uxml:5`) |
| `DJBooth` | 234, 0, 27 (`Placements.lua:75`) | `RadioBooth.lua` (ClientAndServer) | **TapHandler** (nil-guarded `RadioBooth.lua:48`; required per checklist) | "attach to the DJBooth object" (`radio/RadioBooth.lua:2-3`) |
| `RadioSign` | 234, 4.5, 27 (`Placements.lua:77`) | `RadioBoothUI.lua` (UI) | World-space UI document from `radio/RadioBooth.uxml` on this sign | `--!Bind` label `radioSignLabel` (`RadioBoothUI.lua:14-15`) matches UXML (`RadioBooth.uxml:5`) |

Trigger Collider sizes for the anchors/podiums are **UNKNOWN** in the sources (the anchor objects are
small discs — BotStation_RPS is a "small gold disc", `Placements.lua:47` note) — size each trigger to
cover its disc/podium plus standing room, and validate with the Step-4 Play check (claim fires on enter,
release on exit). Which physical object hosts each UI *script component* (vs. its UXML document's surface)
is stated only as "world-space UI on [surface]" (`README.md:66-67,72-73,82-83`) — attach the UI script
with its document on the named surface object and flag any deviation the editor forces.

Module dependency: `require("PartyGameCommon")` in `RPSArena.lua:17`, `PartyGameChatHook.lua:24`,
`StationPresence.lua:14` → see §3. The UI scripts deliberately do **not** require gameplay scripts
(`TriviaScreenUI.lua:23-24`).

### 1d. Atmosphere (already-placed scene objects)

| Target object | Coords | Script (type) | Extra components | Notes |
|---|---|---|---|---|
| `LightningController` | 20, 0, 15 (`atmosphere_manifest.json:1`) | `Lightning.lua` (ClientAndServer) | None — "Invisible, no collider, never rendered" (manifest settings) | "Attach to the empty scene object named exactly "LightningController"" (`Lightning.lua:5-6`; `ATMOSPHERE.md:44`). The object was placed during the atmosphere step; the script attach is the only pending wiring |

Partners are found by exact name at `ClientStart` — `GameObject.Find("LightningSkyFlash")` and
`GameObject.Find("LightningFlashLight")` (`Lightning.lua:155-156`) — both already in the scene at rest
state (invisible / intensity 0). **Nothing attaches to them**, and `MoonDisc`, the cloud layers,
`Moonlight_Main`, `AmbientNight_Fill` need no script at all (`ATMOSPHERE.md:68-83`). Without the script
on LightningController the two lightning objects simply stay at rest.

### 1e. Explicitly NO wiring (do not touch)

- `PokerSign` (207.5, 4, 18), `BlackjackSign` (219, 4, 18) — config-referenced only; text updates are an
  unimplemented TODO (§0.5).
- `PvPBlackjackSign` (221.3, 1.8, 11) — the scripts give the PvP table `signName = nil`
  (`CardStationShared.lua:86-87`); the name appears in no script.
- `BotStation_Poker`, `BotStation_Blackjack`, `BotGreeterAnchor_A`, `HostSpot`, `InteriorEntryPoint`,
  `SpawnPoint` — anchors/landings only; existence is their whole job.
- All facade, shell, dressing, and furniture objects — static by design.

---

## 2. The teleport pair — full spec

Script: `10-interior/TeleportDoor.lua`, `--!Type(ClientAndServer)` (`TeleportDoor.lua:1`).
"attach ONE copy of this script to EACH door object. Each copy identifies its door by its own
GameObject name" (`TeleportDoor.lua:14-16`); identity is `myDoorName = self.gameObject.name`,
config `DOORS[myDoorName]` (`:106-107`). A copy on any other name warns and does nothing (`:110-112`).

**SerializeFields: NONE.** The destination is **not** an Inspector field and **not** a target-object
reference — it is a hard-coded coordinate table in the script, `DOORS` (`TeleportDoor.lua:70-83`):

| Door object | Trigger centre (in code) | Destination (in code) | Facing after move |
|---|---|---|---|
| `TeleportDoor_Yard` | (20, 0, 22.6) | **(220, 0, 3)** — the `InteriorEntryPoint` landing | 0° (north, down the tongue carpet) |
| `TeleportDoor_InteriorExit` | (220, 0, 0.9) | **(20, 0, 21.5)** — yard arrival in front of the porch | 180° (south, stepping out) |

These code values already match the placements and the `door_linkage` spec exactly, so **no values need
setting at wiring time** — just verify the object names are exact, because the name is the only config.

**Components per door** (`TeleportDoor.lua:17-19`):
- a **Collider set as a trigger**, sized to the volumes below;
- a **TapHandler** (tap path; if absent the script logs that tap is off and walk-in still works,
  `:137-138`).
A solid collider for the door panel is **UNKNOWN** — no source specifies one; only the trigger is required.

**Trigger volumes** (`interior_manifest.json:1` `door_linkage` + objects):
- Yard: centre (20, 0, 22.6), Z 22.0–23.2, box ≈ 3 wide × 2 high × 1.2 deep, "centred on the facade's
  front door, on the porch at the top of the walkway". Alternative allowed by the spec: parent the
  trigger to the facade door object itself — "the trigger centre above is the contract either way."
- Interior exit: centre (220, 0, 0.9), Z 0.2–1.6, footprint 3 × 1.4, rotation 180°, in the
  `InteriorWall_South` door gap at X 218.5–221.5 (`Placements.lua:23` note).

**How it fires** — both paths do the same thing: tap (`ClientAwake` connects `TapHandler.Tapped`,
`TeleportDoor.lua:131-135`) or walk-in (`OnTriggerEnter` + `Character` check, `:143-149`) →
`TeleportRequest:FireServer(myDoorName)` (`:124`). The client claims nothing else; the **server**
re-validates (player within `MAX_DOOR_DISTANCE = 3` of the trigger centre, x/z only, `:175-184`),
enforces a 4-second per-player cooldown (`TELEPORT_COOLDOWN_SECONDS`, `:98,189-191`), then moves the
avatar by writing `player.character.transform.position = Vector3(dest.x, dest.y, dest.z)` (`:198`) and
rotation `Quaternion.Euler(0, config.facingYawDeg, 0)` (`:211-212`). Landing clearances are designed so
an arrival doesn't instantly re-trigger the other door (landing Z=3 vs exit volume ending Z=1.6; yard
landing Z=21.5 vs yard volume starting Z=22.0).

⚠️ **#1 unverified risk in the whole phase:** "They do NOT show an example of SETTING a character's
position to move/teleport a player" (`TeleportDoor.lua:39-41`); "This is the #1 Play-test item"
(`INTERIOR.md:281-282`). The position-write is pcall-wrapped and unproven. If Play shows the request
firing but the avatar not moving, the fallback (a character Teleport API) is **UNKNOWN** in all local
sources — stop and research rather than improvising.

**Creating `TeleportDoor_Yard`:** it is the one interactive object the build never placed
(`door_linkage.yard_door.status`: "TO BE PLACED by the facade/layout integration pass"). Create an
invisible box object at (20, 0, 22.6) with the trigger volume above, TapHandler, and the script —
INTERIOR.md's own checklist item (`INTERIOR.md:187-192,243-246`). Note the visible facade door objects
(`DoorMouth`, `FrontDoor_Open`) are **not** the teleport object; do not rename or re-purpose them —
at most parent the new trigger to the facade door per the linkage spec's alternative.

---

## 3. Shared / module scripts — what must exist where

| Script | Type | Attach? | Required by | Evidence |
|---|---|---|---|---|
| `CardStationShared.lua` | Module (`CardStationShared.lua:1`) | README says **no** — "referenced by `require`, not attached" (`03-README.md:17`); checklist only requires it "present in the project" (`:78`). **This plan overrides to YES — attach to the active carrier (WorldBuilder)** per §0.4 | `PokerStation.lua:30`, `BlackjackStation.lua:37` | Module pattern header `CardStationShared.lua:5-6` |
| `PartyGameCommon.lua` | Module (`shared/PartyGameCommon.lua:1`) | README says require-only (`04-README.md:50-52`). **Same override: attach to the carrier** per §0.4 | `RPSArena.lua:17`, `PartyGameChatHook.lua:24`, `StationPresence.lua:14` | "Other scripts in this section load it with: local Common = require("PartyGameCommon")" (`PartyGameCommon.lua:3-4`) |
| `Placements.lua` | Module | Already attached to WorldBuilder (built state) | `builder.lua` `loadPlacements` | Working precedent for the carrier pattern |
| `PartyGameChatHook.lua` | ClientAndServer | **Yes — its own object** `PartyGameBridge` (§1c) | — (it is the single chat hook; nothing requires it) | `PartyGameChatHook.lua:2-5` |
| `StationPresence.lua` | ClientAndServer | **Yes — its own object** `PartyGameStations` (§1c) | Trigger claims from StationSpotTrigger arrive via events (`StationSpotTrigger.lua:12-13` ↔ `StationPresence.lua:16-17`) | `StationPresence.lua:2-3,7-9` |

Notes:
- The modules export differently: CardStationShared exposes **globals** (`CardStations`,
  `CardStations_GetConfig`, … `CardStationShared.lua:41-121`); PartyGameCommon returns a table `M`
  (`PartyGameCommon.lua:15,90`). Both shapes are already handled by their consumers — no code change
  needed for the exports, only for the PartyGameCommon coordinate tables (§0.3).
- Carrier choice: WorldBuilder already carries builder (Server) + Placements (Module) and is active —
  adding the two modules there keeps every require-target on one known-active object. If the editor
  refuses multiple Lua components of mixed types on one object (**UNKNOWN**), fall back to attaching
  CardStationShared to `PartyGameBridge`-style dedicated empties — any active object works per the
  require mechanism (`HIGHRISE_API_RESEARCH.md:25`).

---

## 4. Bulk editor-script attach vs manual Inspector work — assessment

**What the work actually consists of** (from §1): ~17 Lua component adds (2 doors, 4 tables, 2 bridge
objects, 3 anchor triggers, 2 podium triggers, RPSArena, TriviaStage, RadioBooth, Lightning, 3 UI
scripts), ~9 Collider adds/edits (2 door triggers, 4 table colliders + 4 ring triggers, 3 anchor
triggers, 2 podium triggers), 6 TapHandlers (2 doors, 4 tables — plus StageScreen/DJBooth/RPSCircle
TapHandlers = 9 total), 3 world-space UI documents, 3 new objects (TeleportDoor_Yard, PartyGameBridge,
PartyGameStations), and **zero** SerializeField value assignments (§0.1). That last fact is what makes
bulk attachment attractive: every attach is the same operation with no per-object data.

**Option A — C# editor script (bulk, unproven for Lua components).**
The existing C# (`ec2-setup/editor-build/WorldBuilderEditor.cs`) only clones templates —
`UnityEngine.Object.Instantiate(template)` then name/parent/transform/SetActive (`:175-191`); there is
**no `AddComponent` call anywhere in it**, and no local file documents whether a C# editor script *can*
add a Highrise LuaBehaviour component (by type name / reflection). **UNKNOWN — needs a spike:** try
adding ONE Lua component via editor C# to one object (e.g. PokerStation → PokerTable_Main), save,
reopen, Play. If it survives and runs, an editor script can do all ~17 Lua adds + native Collider/
TapHandler adds (native Unity components are ordinary `AddComponent` calls) in one pass.
*Reference for what a working attached Lua component looks like:* the builder (Server) and Placements
(Module) components on WorldBuilder in the live scene — attached by Inspector drag per
`STAGE2_SCRIPT.md:76-80` — and, in the scene file itself, their MonoBehaviour blocks (script GUIDs
known from the box's Editor.log: builder.lua `3f26ff7e45c24334d8b35648839dabb3`, Placements.lua
`ca070319c01bb9041a2f1da17758f282`).

**Option B — scene-YAML surgery (bulk, proven pattern on this project).**
The live scene file on the box contains real LuaBehaviour blocks (the two WorldBuilder components) to
clone. The discipline is documented: "Clone, don't create: duplicate an existing GameObject/
PrefabInstance block wholesale; change only name + Transform values + scalar serialized fields; mint
fresh, unused fileIDs … keep the GameObject↔component lists and Transform parent/children links
consistent in *both* directions" (`phone-routes/ROUTE_09_TEXT_AUTHORED_PROJECT.md` §6; scene contents
are YAML "if Force Text", §4). This project's probe-removal surgery already proved block-level YAML
editing of this exact scene file is safe when verified by counts. Colliders and TapHandler are native
components whose YAML blocks can likewise be cloned from existing scene examples (the template stock
and placed objects carry colliders already — **verify a TapHandler YAML example exists in the scene
before relying on this for TapHandler; UNKNOWN until inspected**). Downside: Unity must be closed
during edits, and every clone must be verified (guid counts, component-list integrity) before reopening.

**Option C — manual Inspector (slow, proven).**
The drag-attach route used for builder/Placements works for every row, and Add Component covers
Collider/TapHandler. ~35 individual operations through the Fleet Manager RDP client, whose clicks and
saves have repeatedly proven flaky (two failed scene saves this project). Reliable per-step, expensive
in wall-clock, and each save must be verified by scene-file mtime + GUID counts.

**Recommendation:** spike Option A on one table (10 minutes, decisive). If the Lua AddComponent works,
bulk everything with an editor script and verify by GUID counts in the saved scene + the Play checks in
§5. If it doesn't, use Option B (YAML cloning) for the Lua components and Colliders, reserving Option C
for the 3 UI documents (their world-space setup is the least mechanical part and the sources leave the
host-object detail partially UNKNOWN anyway, §1c).

**What no option can bulk away:** creating `TeleportDoor_Yard` / `PartyGameBridge` / `PartyGameStations`
(they are new objects — trivial in any route), sizing the ring/anchor/podium triggers (sizes are
UNKNOWN in the sources; they need Play validation, §5), and the PartyGameCommon coordinate fix (a code
edit, §0.3).

---

## 5. Recommended order of work + Play check per step

### Step 0 — Pre-wiring fixes (no Play yet)
1. **Fix `PartyGameCommon.lua`**: update `ANCHOR_POS` (`:30-34`) and `PODIUM_POS` (`:46-49`) to the
   built interior coordinates — BotStation_TriviaHost (220.5, 0.6, 26.5), BotStation_RPS
   (207.5, 0, 13.5), BotStation_Radio (234, 0, 27.8), RPSPodium_A (205.5, 0, 10), RPSPodium_B
   (209.5, 0, 10). (CardStationShared needs no equivalent fix — §0.3. TeleportDoor's table is already
   correct — §2.) Redeploy the script to the project and re-verify syntax via the pipeline checker.
2. **Create the 3 missing objects**: `TeleportDoor_Yard` (20, 0, 22.6), `PartyGameBridge`,
   `PartyGameStations` (placement UNKNOWN — scene root is fine).
3. **Attach the modules to the carrier**: CardStationShared + PartyGameCommon onto WorldBuilder (§3).
4. Spike the bulk-attach route (§4, Option A) on PokerTable_Main.
   *Check:* scene saves and reopens with all of the above present; GUID/count verification in the
   scene file, not just the Inspector.

### Step 1 — Teleport spine (do first; everything else is reached through the door)
Attach per §2 to both doors (script + trigger Collider + TapHandler).
*Play check:* spawn in yard → walk into the front-door trigger → avatar lands at (220, 0, 3) facing
north; tap the door from just outside the trigger also works; walk into the interior exit → lands at
(20, 0, 21.5) facing south; no bounce-back on either landing; a second use inside 4 s is refused
(cooldown). **If the avatar doesn't move, stop — that's the §2 unverified risk; research before
touching anything else.**

### Step 2 — One card station end-to-end: PokerTable_Main
Attach PokerStation + Collider + TapHandler + ring trigger (§1b).
*Play check (the README's own test, `03-README.md:80-81`):* walk into the ring → prompt prints; tap
from far away → refused; tap at the table → seated; tap again → stand; no ServerAwake complaint about
a missing `BotStation_Poker` or unreachable CardStationShared (either would expose a §0.4 problem —
if the module isn't found, the carrier attach is the first suspect).

### Step 3 — Remaining card tables
Same recipe on PokerTable_Overflow, BlackjackTable_Main, PvPBlackjackTable.
*Play check:* repeat the Step-2 tap test at each table; confirm the two blackjack tables hand out
player seats only (dealer spot never seated, `BlackjackStation.lua:20-24`); confirm each table's
identity is its own (config keyed by exact name — a misnamed clone would warn per
`PokerStation.lua:57-59` / `BlackjackStation.lua:64-66`).

### Step 4 — Party spine: presence + chat bridge
Attach StationPresence → PartyGameStations, PartyGameChatHook → PartyGameBridge, StationSpotTrigger +
trigger Colliders → BotStation_TriviaHost, BotStation_RPS, BotStation_Radio (§1c).
*Play check:* stand on each anchor → claim is validated server-side (this is where the Step-0
coordinate fix proves itself — a rejected claim at the correct spot means the tables are still wrong);
step off → release fires. No Lua errors from the ChatHook on ordinary chat messages.

### Step 5 — RPS full
RPSArena + TapHandler → RPSCircle; RPSPodiumTrigger + trigger Colliders → both podiums; RPSArenaUI +
RPSArena.uxml world-space document → RPSSign.
*Play check:* step onto Podium A / B → occupancy registers under the exact podium names; tap the
circle → banner re-displays; the RPSSign banner label renders (bind `rpsBannerLabel`).

### Step 6 — Trivia + radio surfaces
TriviaStage + TapHandler → StageScreen; TriviaScreenUI + TriviaScreen.uxml → StageScreen surface;
RadioBooth + TapHandler → DJBooth; RadioBoothUI + RadioBooth.uxml → RadioSign.
*Play check:* tap StageScreen and DJBooth → current display re-renders on the bound labels
(`triviaScreenLabel`, `radioSignLabel`); host/booth presence notices appear when the matching
BotStation anchor is occupied (depends on Step 4).

### Step 7 — Lightning
Attach Lightning.lua → LightningController (§1d).
*Play check:* stay in the yard up to ~20 s (strike cycle is 7–18 s, `Lightning.lua:48-50`) →
LightningSkyFlash pulses and LightningFlashLight peaks together; interior is NOT lit by the flash
(`ATMOSPHERE.md:57-58`); rest state returns to invisible / 0.

### Step 8 — Full verification pass
- INTERIOR.md checklist: search the scene for every §5 anchor name — exactly one hit each, inside the
  interior (`INTERIOR.md:249-250`).
- Every station's README play-test repeated once, end to end, walking the player loop: yard → door →
  each interior station → exit door (`DESIGN.md` §4).
- Save, verify scene-file mtime + per-script GUID counts, and only then treat wiring as done.
  (Upload/publish remains a separate, later step.)

---

## UNKNOWN register (consolidated — do not guess past these)

1. Whether the table TapHandler Collider is solid or a trigger (`03-README.md:76`; only the ring is
   specified as a trigger, `:77`).
2. Exact sizes for the seat-ring triggers and the anchor/podium triggers (only door volumes and the
   4-unit seat distance are specified).
3. Placement/coordinates for `PartyGameBridge` and `PartyGameStations` — no manifest entry exists.
4. Whether a C# editor script can add a LuaBehaviour component (§4 Option A spike decides).
5. Whether multiple Lua components of mixed types can share one carrier object (§3 fallback noted).
6. The exact host object for each UI script component vs. its UXML document surface (§1c).
7. Whether the character position-write actually teleports an avatar (§2 — the phase's #1 Play test).
8. A TapHandler YAML example in the scene file for Option B cloning — to be confirmed on the box.
9. PvP sign wiring — scripts define no sign name for PvPBlackjackTable (`CardStationShared.lua:86`).
10. Sign UILabel updates for PokerSign/BlackjackSign — unimplemented TODO in the scripts themselves.
