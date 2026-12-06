# POST-SIGN-IN EXECUTION ORDER — Monster House Publish Session
**Date:** 2026-12-05 · **Prep Crew B re-verification — no browser / AWS / Unity touched**
**Premise:** EC2 Fleet Manager desktop is live, MonsterHouse is open in Unity 6000.0.67f1
(scene `Assets\Template\Scenes\Room.unity`), and the owner has JUST completed the
Highrise sign-in himself (HR Sign in, as LJAAYY — Door Run Sheet Step 3A). Start here.

## Verification verdict (2026-12-05)
- **Publish packet ↔ PORTAL_METADATA: CONSISTENT — GO.** Every field matches verbatim:
  name, intro, description, category, tags, visitors, subscription, version, release notes,
  thumbnail/gallery. Paste portal fields **from the packet** (§2/§3/§5).
- **Facade photo gate: CONSISTENT** across `13-build-department/BUILD_ORDER.md` Step 4 and
  the Bug Department Screenshot Checker rule (`09-bug-department/DEPARTMENT.md`).
  It is a **HARD GATE — no Upload on a fail, no exceptions.**

## Execution order

### 1. Door revert — restore the exact arrangement that FIRED 2026-11-23 ~17:10 PST
Per `door-revert/DOOR_REVERT_RUNSHEET.md` (script diff-verified SAFE TO DEPLOY):
back up on-box script → transfer reverted `TeleportDoor.lua` (contains
`TeleportDoor_InteriorExit = {`, **zero** `ExitDoor_Trigger`) → rename scene-ROOT
`ExitDoor_Trigger` → `TeleportDoor_InteriorExit` → rename BuiltWorld visual clone
`TeleportDoor_InteriorExit` → `TeleportDoor_InteriorExit_Visual` → save (close-Unity route
only) → test: SpawnPoint **(220, 0, 0.9) READ BACK** → Play → **FIRED = character in yard
~(20, 0, 21.5)** (judge by location, never Lua logs) → restore SpawnPoint **(20, 0, 3)**,
read back, save → verify saved scene via SSM (new mtime; `m_Name:` counts:
`TeleportDoor_InteriorExit` ×2, `TeleportDoor_InteriorExit_Visual` ×1, `ExitDoor_Trigger` ×0).
**If the test does not fire: STOP, restore spawn, save, report — do not improvise.**

### 2. Facade photo gate — HARD GATE before any Upload
- Capture: **Unity Play, Game view ONLY, yard level at/near SpawnPoint (20, 0, 3),
  facing the house head-on, full facade centred and uncropped.** No Scene view,
  no top-down/interior shot counts.
- Must show: two **non-twin** eye windows (left flat in wall, right in dormer box),
  furrowed brow roofline / sagging eave, siding wrinkling to a nose point, open
  mouth porch with **jagged splintered grey-blue teeth (never white/even)**, crooked
  smoking chimney, **KEEP AWAY / BEWARE** signs, gnarled bare trees, **no tree-limb arms**.
- Colours/glow: **orange** glowing eyes, yellow door light only, **cold moonlight
  ~#B9CFEA** on yard/players, **zero other warm light outdoors**, storm sky behind
  the house — not washed-out grey/daylight.
- Reviewer must **actually VIEW the capture and describe it honestly** (Screenshot
  Checker rule: no viewed picture = UNVERIFIED; a mislabelled screenshot is a defect).
- **FAIL on any missing/misplaced feature or wrong colour → fix that piece, retake, re-check.**

### 3. Clean check
Builder: `0 placed, 203 skipped, 0 errors` · Console: **0 errors / 0 warnings** ·
SpawnPoint confirmed at **(20, 0, 3)** in the saved scene.

### 4. Upload (pre-approved 2026-11-22 — do not ask again)
Run Upload in Studio. If Project Validator lists issues, fix each, re-run until clean —
never bypass/force a failing validator.

### 5. Creator Portal — paste verbatim from `publish-packet/PUBLISH_PACKET.md` §2
- **Name:** `REAL GAMBLERS` · **Category:** `Games` · **Max visitors:** `20`
- **Room subscription:** `Off`
- **Tags (10, in order):** casino, poker, blackjack, trivia, rps, radio,
  haunted house, monster house, hangout, games
  *(if multi-word tags rejected: `hauntedhouse`, `monsterhouse`)*
- **Intro / Description:** packet §2 verbatim (no-games wording — games switch on
  in the next update). **Thumbnail:** §5 front-yard Highrise-style WebP
  (520,932 B, verified on disk); other two previews as gallery, in §5 order.
  → Save world settings.

### 6. Release → Publish
Builds tab → Release the Private build as **Version `1.0.0`** with packet §3 release
notes verbatim → **Publish** (Upload ≠ Publish; world is public only at this click).

### 7. Close out (after Publish)
Append V2 entry to repo `UPDATE_LOG.md` (packet §4a) · update `PASS_OFF.txt` +
`PASS_OFF.md` to final truth and **give PASS_OFF.txt to the owner as a chat attachment** ·
V1+V2 bot DMs stay queued until a bot relaunch · stop the EC2 instance when idle.

## 🛑 Stop conditions — stop and report, do not work around
- **A — Name clash:** Upload/portal says `REAL GAMBLERS` is taken → owner's call on any variant.
- **B — Terms/payment:** any payment, paid plan, or new permission demanded (free-only rule);
  a publish-time terms click is the owner's personally.
- **C — Sign-in resurfaces:** any HR Sign in button / Highrise login prompt → hand the
  session to the owner; nobody else types his password.
- Plus: door test fails in the reverted arrangement, or the facade photo gate fails.
