# DOOR REVERT — Live Execution Checklist
**Re-verified: 2026-12-06 (Prep Crew A) — READY TO EXECUTE**
No EC2 box or browser was touched for this check. Execute the moment LJ finishes his Highrise sign-in in Unity (Run Sheet Step 3A).

## File verification — live on disk today
- `door-revert/TeleportDoor.lua`: **10,514 bytes**
- MD5: **`a3bcccb5352a1a7d6ba117b865215018`** — matches 2026-12-05 check
- Repo copy `repo/10-interior/TeleportDoor.lua`: **byte-identical, same MD5** — GitHub → box transfer will fetch the correct file
- `TeleportDoor_InteriorExit = {` — **YES, line 82**
- `TeleportDoor_InteriorExit` occurrences: **4**
- `ExitDoor_Trigger` occurrences: **0**
- Constants intact: `MAX_DOOR_DISTANCE = 3` (line 94), `TELEPORT_COOLDOWN_SECONDS = 4` (line 103)

## Before you start
- [ ] Fleet Manager reconnect if the 60-min session expired: AWS Builder ID console → SSM plural path `/EC2Rescue/Passwords/i-05a00e41468f1f56b` — **current version is v5 (reset 2026-12-05)**. Do NOT use the old `/MonsterHouse/AdminPassword`. Fill method verified first-try on 2026-12-05 and 2026-12-06.
- [ ] Unity 6000.0.67f1 open, MonsterHouse, scene `Assets\Template\Scenes\Room.unity`, Console 0 errors.
- [ ] **Step 3A done:** LJ signed in himself via **HR Sign in** (right of "Asset Store") as LJAAYY. Nobody else types his password.

## Execute in order — no gap after sign-in
1. [ ] **Script swap:** back up on-box script to `C:\MonsterHouse\backups\TeleportDoor.lua.pre-revert.bak` → transfer reverted `TeleportDoor.lua` via GitHub → box over `Assets\Scripts\TeleportDoor.lua` → verify on-box: contains `TeleportDoor_InteriorExit = {`, zero `ExitDoor_Trigger`. Let Unity recompile to 0 errors.
2. [ ] **Rename scene-ROOT** `ExitDoor_Trigger` → `TeleportDoor_InteriorExit`. Confirm TeleportDoor (ClientAndServer) + TapHandler still attached.
3. [ ] **Rename BuiltWorld visual clone** `TeleportDoor_InteriorExit` → `TeleportDoor_InteriorExit_Visual`. Confirm NO script / NO TapHandler.
4. [ ] **Save:** close Unity via X → Save. (File > Save does NOT persist.)
5. [ ] **Test setup:** reopen, SpawnPoint to exactly **(220, 0, 0.9)**, READ BACK in Inspector. ("6" types "2" — verify every digit.)
6. [ ] **Play:** FIRED = character in yard at ~(20, 0, 21.5). NOT FIRED = still inside. Judge by character location, never Lua logs. Note builder line (expected "0 placed, 203 skipped, 0 errors") + Console errors (expected 0).
7. [ ] **Restore:** SpawnPoint back to exactly **(20, 0, 3)**, READ BACK, save via close-Unity route.
8. [ ] **Verify via SSM:** new scene mtime; exact `m_Name:` counts — `TeleportDoor_InteriorExit` ×2, `TeleportDoor_InteriorExit_Visual` ×1, `ExitDoor_Trigger` ×0; on-box script still clean.
9. [ ] **Report:** Leg 2 verdict + builder total + Console count + mtime + name counts.

## Then (per POST_SIGNIN_ORDER_2026-12-05.md)
Facade photo gate (HARD GATE — yard-level front Game view, viewed honestly, no Upload on fail) → clean check → Upload → portal fields pasted from publish packet → Release v1.0.0 → Publish.

## Stop conditions
- Any expected check fails → STOP, restore SpawnPoint (20, 0, 3), save, report. Do not improvise.
- HR sign-in resurfaces → hand session back to LJ.
- `REAL GAMBLERS` name clash, or any terms/payment demand → stop and report.
