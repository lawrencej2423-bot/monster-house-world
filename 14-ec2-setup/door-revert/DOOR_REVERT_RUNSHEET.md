# DOOR REVERT — run sheet for the desktop session

**Purpose:** restore the exit-door naming arrangement that FIRED on
2026-11-23 ~17:10 PST. After the cleanup rename (trigger object +
DOORS key → `ExitDoor_Trigger`), Leg 2 failed twice — the second time
with the spawn position read back and confirmed at (220, 0, 0.9), so
the rename is the prime suspect. This run sheet restores the exact
firing arrangement and retests it identically. Pure execution: if a
step's expected check fails, stop, restore SpawnPoint (Step 9), save,
and report — do not improvise new theories in-session.

**Prepared files (this folder):**
- `TeleportDoor.lua` — the current script with ONLY the naming
  reverted: DOORS key `ExitDoor_Trigger` → `TeleportDoor_InteriorExit`,
  the ResolveDoor warning text and the header comment restored to
  match. Diff-verified against the live script: positions,
  destinations, facing, cooldown (4s), MAX_DOOR_DISTANCE (3), and all
  logic are byte-identical. `ExitDoor_Trigger` appears 0 times in it.

**Standing quirks for this box (do not relearn these):**
- Fleet Manager RDP: **TYPE the Administrator password character by
  character — pasting corrupts it.** Password lives in SSM Parameter
  Store at `/EC2Rescue/Passwords/i-05a00e41468f1f56b` (read it there;
  never write it into any file or chat).
- The "6" key types "2" in Unity Transform fields; Backspace
  occasionally drops; Ctrl+key combos are unreliable. **Read back
  every numeric field** (click another object, click back, confirm
  the Inspector shows the intended values) before Play and before
  saving.
- **File > Save does NOT persist through Fleet Manager RDP.** The
  only reliable save: close Unity via its X → "Scene(s) Have Been
  Modified" dialog → **Save**.
- TeleportDoor Lua prints do NOT reach the Unity Console. Judge the
  test by where the character ends up, never by logs.
- Never leave SpawnPoint displaced in a saved scene.

---

## Steps

### 1. Connect
- AWS console (Builder ID route) → EC2 → instance
  `i-05a00e41468f1f56b` → Fleet Manager remote desktop.
- Log in as Administrator, **typing** the password from Parameter
  Store `/EC2Rescue/Passwords/i-05a00e41468f1f56b`.

### 2. Put the reverted script on the box (backup first)
- Back up the current on-box script: copy
  `C:\Users\Administrator\Documents\Highrise Studio\Projects\MonsterHouse\Assets\Scripts\TeleportDoor.lua`
  to `C:\MonsterHouse\backups\TeleportDoor.lua.pre-revert.bak`.
- Transfer this folder's `TeleportDoor.lua` to the box by the proven
  route (upload to the GitHub repo, download on the box), then copy
  it over `Assets\Scripts\TeleportDoor.lua`, replacing the current
  one.
- Verify on the box (SSM Run Command or local check) before opening
  Unity: the file contains `TeleportDoor_InteriorExit = {` and
  contains **zero** occurrences of `ExitDoor_Trigger`.

### 3. Open the project
- Open **MonsterHouse** in Unity **6000.0.67f1** (Studio Hub).
- Scene: `Assets\Template\Scenes\Room.unity`. Let it compile; Console
  must show 0 errors and TeleportDoor.lua must import clean
  (ClientAndServer).

### 3A. OWNER SIGN-IN — do this NOW, while the owner is present
- Tonight's combined flow does the Highrise sign-in FIRST, not at
  Upload: with the project open, click the **HR Sign in** button in
  the Unity toolbar and hand the session to the owner. He signs in
  as **LJAAYY** with his own password (never typed or stored by
  anyone else), then hands control back.
- The owner is out of usage once he hangs up, so this moment cannot
  be deferred. If the sign-in does not persist across the Unity
  close/reopen cycles in Steps 6/9, the publish run will surface it
  again at Upload — the owner must be reachable then (publish
  packet Stop Condition C is the safety net, not the plan).

### 4. Rename the scene-root trigger object
- In the Hierarchy, select the object at **scene ROOT** named
  `ExitDoor_Trigger` (Position (220, 0, 1), Scale (3, 3, 2),
  MeshRenderer OFF, Box Collider Is Trigger ON, TeleportDoor script +
  TapHandler attached).
- Rename it to **`TeleportDoor_InteriorExit`**.
- Caution: until Step 5 there are two objects with this name — the
  one you just renamed sits at scene ROOT; the other is the visual
  clone under **BuiltWorld**. Check the Hierarchy parent before the
  next rename.
- After renaming, confirm in the Inspector that this object still
  carries the TeleportDoor (ClientAndServer) component and the
  TapHandler, and that nothing else about it changed.

### 5. Rename the visual clone
- Under **BuiltWorld**, select the clone named
  `TeleportDoor_InteriorExit` (the visible door; MeshRenderer ON; it
  must carry **no** TeleportDoor script and **no** TapHandler).
- Rename it to **`TeleportDoor_InteriorExit_Visual`**.
- Confirm it still has no TeleportDoor script component. It is
  visuals only.

### 6. Save (close-Unity route)
- Close Unity via its X → "Scene(s) Have Been Modified" → **Save**.

### 7. Spawn-overlap test — set up
- Reopen the project/scene.
- Select **SpawnPoint**. Set Position to exactly **(220, 0, 0.9)**.
- **READ BACK:** click a different object, click SpawnPoint again;
  the Inspector must show X 220, Y 0, Z 0.9 exactly. Fix and re-check
  if any digit is off (remember: "6" types "2").

### 8. Play and judge by character location
- Press Play. If the "Untitled / No cameras rendering" glitch
  appears, wait ~20 seconds for the Game view to settle.
- **FIRED:** the character is in the **yard** at about
  **(20, 0, 21.5)** — outside, on/near the yard in front of the
  porch (light-blue spawn platform area visible).
- **DID NOT FIRE:** the character is still **inside** the house on
  the dark interior floor.
- Note the runtime builder line for the record (expected:
  "0 placed, 203 skipped, 0 missing-template, 0 invalid, 0 errors")
  and the Console error count (expected 0).
- Exit Play.

### 9. Restore SpawnPoint and save
- Set SpawnPoint back to exactly **(20, 0, 3)**.
- **READ BACK** the same way: Inspector must show X 20, Y 0, Z 3.
- Close Unity via its X → "Scene(s) Have Been Modified" → **Save**.

### 10. Verify the saved scene (SSM Run Command)
Check `Assets\Template\Scenes\Room.unity` on the box:
- Scene-file mtime is new (this session).
- Exact name-field counts (`m_Name:` exact matches):
  - `TeleportDoor_InteriorExit` × **2** (BuilderTemplates template +
    scene-root trigger)
  - `TeleportDoor_InteriorExit_Visual` × **1** (BuiltWorld clone)
  - `ExitDoor_Trigger` × **0** (anywhere in the file)
  (Count exact `m_Name:` values — a raw substring count overcounts,
  because the `_Visual` name contains the base name.)
- On-box `Assets\Scripts\TeleportDoor.lua` still contains
  `TeleportDoor_InteriorExit = {` and zero `ExitDoor_Trigger`.

### 11. Report
- Leg 2 verdict in the restored arrangement (FIRED / DID NOT FIRE),
  judged by character location.
- Builder grand total + Console error count from the test Play.
- Scene mtime + the three name counts from Step 10.
- No upload in this run.
