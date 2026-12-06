# PASS_OFF — Monster House World: full handoff for the next AI

_Written 2026-11-23 ~18:20 PST by Jett (the owner's Muse) at the owner's
request. The owner is out of usage tonight. **Deployment of the world is
Jett's job tonight** (owner's standing order, re-confirmed 2026-11-23
18:19 PST: deploy "not on my command, on your command, as soon as
everything is done"). This file lets any other AI get oriented, get into
GitHub, and pick up everything else. Read `START_HERE.md` in this repo
too — it is the standing pickup guide; this file is the urgent,
current-state supplement._

## The owner
- Goes by **LJ** (spelled L-J-A-Y). Direct, short instructions; corrects
  mistakes immediately; wants action over explanation and honest
  verified-or-not status. Give an ETA (marked as an estimate) per task.
- Standing rules: **free only — no paywall, no credit card, ever.**
  Jett does the work himself; the owner's ONLY jobs are typing his own
  passwords (Unity ID, Highrise) when prompted. He enters the world
  in-game only once it is finished and published.

## The project in one paragraph
A Highrise **World** (not a room) for highrise.game: a ~95% replica of
the Monster House from the 2006 film. Playable area is the front yard;
the house stands mad in the background (glowing orange eye windows,
monster-mouth porch, crooked smoking chimney, storm sky with lightning,
cold moonlight). The front door is a **teleport** into the house
interior, where the game floor lives (poker, blackjack, RPS, trivia,
radio booth); an exit door teleports back out. "Two rooms but one."

## Where everything lives
- **GitHub (source of truth for files):** repo
  `lawrencej2423-bot/monster-house-world` (public) —
  https://github.com/lawrencej2423-bot/monster-house-world
  Sign-in: "Sign in with Google" using **lawrence.j2423@gmail.com**.
  The owner enters his own Google password — no password is stored
  anywhere in this project, and none may be written into any file.
- **The build machine:** AWS EC2 **"Monster House Studio"**,
  instance `i-05a00e41468f1f56b`, Windows Server 2022, us-east-2,
  public IPv4 **3.20.221.183**, AWS account 092338123520 (sign in via
  aws.amazon.com/free → "Start building in console", Builder ID for
  lawrence.j2423@gmail.com — root-email sign-in does NOT work).
  $100 free credit, ~$0.183/hr while running — **stop the instance when
  idle** (storage still accrues).
- **Desktop access:** AWS Fleet Manager remote desktop (RDP in the
  browser). Username `Administrator`. The password was generated on the
  box and stored in AWS SSM Parameter Store at
  `/EC2Rescue/Passwords/i-05a00e41468f1f56b` (read it there; never copy
  it into a file or chat). **TYPE the password character by character —
  pasting into Fleet Manager corrupts it.** Sessions last ~60 min and
  evict if a second driver connects; the Windows session survives.
- **Unity project on the box:**
  `C:\Users\Administrator\Documents\Highrise Studio\Projects\MonsterHouse`
  Unity **6000.0.67f1** (the pin — the published Highrise guide saying
  2022.3.30f1 is stale). Scene: `Assets\Template\Scenes\Room.unity`.
  Repo mirror on the box: `C:\MonsterHouse\repo\monster-house-world-main`;
  backups in `C:\MonsterHouse\backups\`.
- **Master files on Jett's side:** `~/workspace/highrise-bot/world-building/`
  (design docs, `ec2-setup/` working papers incl. `WIRING_PLAN.md`,
  `PORTAL_METADATA.md`, the publish packet). The repo is the handoff
  copy; keep both in sync on every push.

## Verified state as of this writing (2026-11-23 evening)
- **World BUILT:** editor-side static build placed **202** objects,
  1 skipped (SpawnPoint), 0 missing; saved in the scene under a
  `BuiltWorld` root (202 children); Play-verified standing (yard,
  facade, interior game floor, storm sky/moon/lightning rig).
- **SpawnPoint** is at the designed yard spawn **(20, 0, 3)** (it had
  been the template default (0,0,0) — fixed and saved).
- **Teleport spine BIDIRECTIONAL and proven** by character location in
  Play (the editor preview character cannot be driven; tests use the
  spawn-overlap method — move SpawnPoint into a trigger, Play, observe,
  restore, and NEVER save while SpawnPoint is displaced):
  - Yard door `TeleportDoor_Yard` (fresh scene-root object, invisible,
    (20, 0, 22.6)) → lands inside at (220, 0, 3). FIRED repeatedly.
  - Exit: a fresh scene-root trigger object now named
    **`ExitDoor_Trigger`** at (220, 0, 1.0), scale (3,3,2), invisible,
    carries the TeleportDoor script + TapHandler → lands in the yard
    at (20, 0, 21.5). FIRED.
  - The placed clone named `TeleportDoor_InteriorExit` is VISUAL ONLY
    (no script). `TeleportDoor.lua`'s DOORS table keys on
    `TeleportDoor_Yard` and `ExitDoor_Trigger` (patched + deployed).
  - Runtime builder is vestigial (the static build placed everything);
    a clean Play shows "0 placed, 203 skipped, 0 errors".
- **In flight right now** (desktop run, started before this file was
  written): a corrected Leg-2 retest with read-back-verified spawn
  (the previous retest was invalid — the Inspector Z edit didn't
  commit), plus wiring **PokerTable_Main** (PokerStation script +
  TapHandler + a second, trigger Box Collider as the presence ring)
  and a Game-view click test to learn whether scripts on BuiltWorld
  clones receive taps. **Check the scene file and the latest repo
  commits for the outcome before assuming either way.**
- **Shared modules attached** to the `WorldBuilder` object:
  builder (Server), Placements (Module), CardStationShared (Module),
  PartyGameCommon (Module — its anchor tables were fixed to interior
  coordinates, +200 X; deployed).

## Hard-won lessons (do not relearn these)
- **Interaction scripts go on FRESH scene-root objects; clones are
  visuals.** A TeleportDoor script on a build-stamped clone never fired
  its client trigger; the identical script on a fresh editor object
  fires. Layer/active/enabled were identical — the cause is empirical.
- **Object.Instantiate takes Prefabs only**, not scene GameObjects;
  `GameObject.new` is nil in this runtime; `require()` only finds a
  Module script **attached to an active scene object**, and module
  fields are read as globals on the behaviour (Placements exposes
  `PlacementList`). That is why the world was built into the scene by
  an editor script instead of at runtime.
- **Saving:** File → Save does NOT persist through Fleet Manager RDP.
  Close Unity via its X → "Scene(s) Have Been Modified" → **Save**.
  Verify by scene-file mtime + content checks via SSM Run Command.
- **RDP input quirks:** the "6" key types "2" in Unity Transform
  fields; Backspace occasionally drops; Ctrl+key combos are
  unreliable. **Read back every numeric field** in the Inspector
  before Play, and verify final values in the scene file.
- Lua `print()` from ClientAndServer scripts (e.g. TeleportDoor) does
  NOT reach the Unity Console — judge teleports by where the character
  ends up, not by logs. Server-script prints (builder) do reach it.
- No script in this project uses SerializeFields — everything
  self-configures from its GameObject's exact name. Wiring = attach
  components only (script + Collider(s) + TapHandler + UI document).

## Remaining work, in order
1. Finish the in-flight run's verdicts (above), then wire the rest of
   the stations per `ec2-setup/WIRING_PLAN.md`:
   - Cards (script + TapHandler + ring trigger each):
     PokerTable_Overflow (207.5, 0, 11), BlackjackTable_Main
     (219, 0, 18), PvPBlackjackTable (219, 0, 11) — same
     BlackjackStation script; partners BotStation_Poker /
     BotStation_Blackjack must merely exist (they are placed).
     If clone taps don't register (the click test decides), use the
     door pattern: fresh root trigger/interaction objects.
   - Party games: PartyGameChatHook on a new `PartyGameBridge` object;
     StationPresence on a new `PartyGameStations` object;
     StationSpotTrigger + trigger colliders on BotStation_TriviaHost /
     BotStation_RPS / BotStation_Radio; RPSPodiumTrigger on
     RPSPodium_A/B; RPSArena + TapHandler on RPSCircle; TriviaStage +
     TapHandler on StageScreen; RadioBooth + TapHandler on DJBooth;
     UI documents (UXML) on RPSSign, StageScreen, RadioSign.
   - Lightning.lua is already on LightningController; verify a strike
     cycle (~7–18 s) in Play.
   - Final verification: every anchor name exactly once; full player
     loop (spawn → yard → door in → stations → door out).
2. **DEPLOY (pre-approved twice — do not ask again):** Upload from
   Unity/Studio → fix any Project Validator issues → Creator Portal
   metadata from `ec2-setup/PORTAL_METADATA.md`: name **REAL
   GAMBLERS**, category **Games**, max visitors **20**, room
   subscription **Off**, the 10 listed tags, thumbnail = the
   Highrise-style front-yard preview image → Builds → Release →
   **Publish v1.0.0**.
   **STOP conditions (only these):** (a) the **Highrise sign-in** —
   the "HR Sign in" button in the Unity toolbar; the OWNER types his
   own Highrise password as LJAAYY; this has never been done yet and
   no AI may do it for him; (b) the name REAL GAMBLERS is taken —
   stop and report, naming a variant is the owner's decision;
   (c) any terms agreement or payment demand — free-only stands.
3. After publish: append the **V2** entry to `repo/UPDATE_LOG.md`
   (draft in `ec2-setup/deploy-announce/`); world-update DMs (V1 is
   written and queued in `repo/updates/`) go out through the owner's
   bot **only after a bot relaunch** — both Highrise bots (LJAAYYBot,
   LJAAYY2) are down since 2026-11-02 and their tokens are not stored
   anywhere, so DMs cannot be sent until the owner supplies a token
   again. Do not promise the DM as sent.
4. Housekeeping: stop the EC2 instance when idle; consider deleting
   the SSM password parameters once access is fully established;
   keep the repo in sync (the Bug Department workflow audits every
   push and runs 6-hourly sweeps on its own).

## Secrets discipline (absolute)
No password, token, or API key value appears in this file or anywhere
in the repo, and none may be added. Secrets the owner pastes in chat
count as exposed. Bot tokens live only in a bot process's memory at
launch — that is why the bots cannot auto-restart.
