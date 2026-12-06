# DOOR REVERT — Ready Check 2026-12-05

**Verdict: READY TO EXECUTE** the moment LJ finishes his Highrise sign-in in Unity.
No browser, AWS, or Unity session was touched for this check.

## Verified 2026-12-05

- Run sheet present and complete: `DOOR_REVERT_RUNSHEET.md` (11 steps, Steps 1–11 incl. 3A sign-in).
- Reverted script present: `door-revert/TeleportDoor.lua`
  - Size: 10,514 bytes
  - MD5: `a3bcccb5352a1a7d6ba117b865215018`
  - Contains `TeleportDoor_InteriorExit = {` — YES, line 82
  - `ExitDoor_Trigger` occurrences: **0**
  - `TeleportDoor_InteriorExit` occurrences: 4
  - Constants intact: `MAX_DOOR_DISTANCE = 3`, `TELEPORT_COOLDOWN_SECONDS = 4`
- Repo copy is byte-identical: `repo/10-interior/TeleportDoor.lua` — same MD5 `a3bcccb5352a1a7d6ba117b865215018`, so the proven GitHub → box transfer route (Run Sheet Step 2) will fetch the correct reverted file.
- Cleanup baseline preserved alongside: `repo-TeleportDoor.lua.pre-revert.bak` (10,457 bytes).

## Exact next steps IN ORDER after LJ's Highrise sign-in (Step 3A)

Sign-in is Step 3A in the run sheet — project open, Console 0 errors, LJ signs in as LJAAYY via HR Sign in, hands control back. Then, with no gap:

1. **Step 2 script swap (if not already done before opening Unity):** back up on-box script to `C:\MonsterHouse\backups\TeleportDoor.lua.pre-revert.bak`, transfer reverted `TeleportDoor.lua` via GitHub → box over `Assets\Scripts\TeleportDoor.lua`, verify on-box file contains `TeleportDoor_InteriorExit = {` and zero `ExitDoor_Trigger`.
   - Note: run sheet orders Step 2 before Step 3/3A; if the session opens Unity first for sign-in, do the swap immediately after sign-in and let Unity recompile to 0 errors before proceeding.
2. **Step 4:** Rename scene-ROOT `ExitDoor_Trigger` → `TeleportDoor_InteriorExit`. Confirm it still carries TeleportDoor (ClientAndServer) + TapHandler.
3. **Step 5:** Rename BuiltWorld visual clone `TeleportDoor_InteriorExit` → `TeleportDoor_InteriorExit_Visual`. Confirm it carries NO script / NO TapHandler.
4. **Step 6:** Save via close-Unity route only (X → Save). File > Save does NOT persist.
5. **Step 7:** Reopen, set SpawnPoint to exactly (220, 0, 0.9), READ BACK in Inspector.
6. **Step 8:** Play. FIRED = character in yard at ~(20, 0, 21.5). NOT FIRED = still inside. Judge by character location, never logs. Note builder line (expected "0 placed, 203 skipped, 0 errors") + Console errors (expected 0).
7. **Step 9:** Restore SpawnPoint to exactly (20, 0, 3), READ BACK, save via close-Unity route.
8. **Step 10:** Verify saved scene via SSM: new mtime; exact `m_Name:` counts — `TeleportDoor_InteriorExit` ×2, `TeleportDoor_InteriorExit_Visual` ×1, `ExitDoor_Trigger` ×0; on-box script still clean.
9. **Step 11:** Report Leg 2 verdict + builder total + Console count + mtime + name counts. No upload in this run.

## Standing cautions (from run sheet)

- TYPE the Fleet Manager password character-by-character; never write it to any file/chat.
- "6" types "2" in Unity Transform fields — read back every numeric field.
- If any step's expected check fails: STOP, restore SpawnPoint (Step 9), save, report — do not improvise.
