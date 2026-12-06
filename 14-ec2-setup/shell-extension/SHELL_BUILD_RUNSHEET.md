# SHELL BUILD RUN SHEET — merge the shell extension and rebuild in the editor

Written 2026-12-06 by Shell Build Crew 2 (prep only — no browser, no EC2 touched).
Order in force (LJ, 2026-12-06): **house SHELL first, piece by piece.** Door/teleport
is deferred until after the shell. This run sheet covers ONE thing: getting the new
shell-extension placements (side/back walls, rear roof, floor, ceiling, chimney
crook — designed by the shell-extension crew in `ec2-setup/shell-extension/`)
into the Unity scene using the EXISTING editor builder, and hiding the 7 legacy
pieces (6 Zone-H pieces + Chimney_Small), without disturbing the 202 placements
already built.

Companion file: `merge_shell_extension.py` (same folder) — the merge tool,
tested 2026-12-06 (good merge + duplicate-name and unknown-template rejection
both verified). Design input: `shell_extension_placements.json` (same folder,
from the design crew — this run sheet assumes it exists and is final).

---

## 0. How the existing builder actually works (read first — it decides everything)

Source: `ec2-setup/editor-build/WorldBuilderEditor.cs` (already deployed on the
box at `Assets/Editor/WorldBuilderEditor.cs`; no C# change is needed or allowed
for this run).

- Menu: **Monster House → Build World (Static)**. Menu-triggered only; never
  runs during Play.
- It reads ONE fixed file: `Assets/Scripts/placements.json`, format
  `{"entries": [ {name, asset, x, y, z, ry, hasScale, sx, sy, sz, active} ]}`.
- Templates = the DIRECT children of the scene's `BuilderTemplates` object
  (132 stocked; the root is inactive by design and the script finds it anyway).
  Each entry clones the template named by its `asset` key.
- **It is a CLEAN REBUILD, not an append.** Before placing anything, the script
  deletes EVERY child of the `BuiltWorld` root, then clones one object per
  entry under `BuiltWorld` at the entry's position / yaw / scale / active flag.
  It skips the entry named `SpawnPoint` (the scene's own SpawnPoint is used).
- It logs exactly one summary line:
  `[WorldBuilderEditor] placed=<P> skipped=<S> missing=<M>`

### What that means for "don't disturb the 202"

- **Geometry is safe IF AND ONLY IF the merged placements.json still contains
  all 203 original entries with identical data.** The rebuild then recreates
  every one of the 202 at the same name/position/rotation/scale/active as
  today. The merge script in Step 1 guarantees this (it appends; it never
  edits base data — its only base change is the legacy `active` flags in
  Step 3, which is deliberate).
- **Hand-added components on BuiltWorld clones DO NOT survive a rebuild.**
  Known casualty: `PokerTable_Main`'s wiring (PokerStation script + TapHandler
  + presence-ring collider) was attached to the BuiltWorld clone and will be
  destroyed and recreated as a bare clone. That is ACCEPTABLE in this phase —
  games wiring is Phase 4 in `SHELL_FIRST_ORDER.md`, after the shell and the
  door — but it must be re-done then (see `WIRING_RUNSHEET.md`). Do not let
  anyone call this run "wiring-safe."
- **Scene-ROOT objects are untouched**: `WorldBuilder`, the scene's own
  `SpawnPoint`, and the fresh scene-root `ExitDoor_Trigger` are not under
  `BuiltWorld`, so the rebuild cannot delete or move them.
- The `TeleportDoor_InteriorExit` VISUAL clone under BuiltWorld is a plain
  placement entry — it is recreated identical. No door work happens in this
  run; this is only noting it isn't harmed.

### The count formula (verified 2026-12-06 after the SmokeWisp fix)

The extension file has **N = 29** entries, but one of them — `SmokeWisp` —
is a REPLACE-in-place override of the base SmokeWisp (moved to
(17.9, 25.6, 28.7), above the crooked chimney), not an addition. So:

- Merged file entries: **203 + 29 − 1 (SmokeWisp replacement) = 231**
- Expected build log: **`placed=230 skipped=1 missing=0`**
  (skipped=1 is always SpawnPoint; missing must be 0 — any missing>0 means an
  extension entry named a template key that isn't stocked; stop and restock.)
- Expected `BuiltWorld` child count after the build: **230**
  (the 7 hidden legacy pieces are INSIDE this count — they clone inactive).

---

## 1. Merge the extension into placements.json (local, on Jett's machine)

Do NOT hand-edit placements.json and do NOT re-run `make_placements_json.py`
(it regenerates from the repo manifests and knows nothing about the extension).

1. Confirm the design crew's file is present and final:
   `ec2-setup/shell-extension/shell_extension_placements.json`
   It must use the SAME flat schema as `editor-build/placements.json`:
   `name, asset, x, y, z, ry, hasScale, sx, sy, sz, active` inside
   `{"entries": [...]}`. If the design crew delivered manifest-style entries
   (`rotation`, `scale` as a table, etc.), convert them to this schema first —
   the merge script rejects wrong/missing fields loudly, by entry number.
2. Back up the base file:
   copy `ec2-setup/editor-build/placements.json`
   → `ec2-setup/editor-build/placements.json.pre-shell.bak`
3. Run the merge:
   `python3 ec2-setup/shell-extension/merge_shell_extension.py`
   (defaults: reads `./shell_extension_placements.json`, writes
   `./placements_merged.json`; the base file is never modified.)
   The script FAILS and writes nothing if: an extension name duplicates a base
   name or another extension name, an entry is named `SpawnPoint`, a field is
   missing/mistyped, or an `asset` key is not one of the 132 stocked template
   keys. Fix the extension file (or restock the template in the editor first)
   and re-run — never bypass a failure by editing the script's checks out.
4. Read the script's printed summary and confirm, before going further:
   - `merged entries: 231` (203 base + 29 extension − 1 SmokeWisp replacement),
   - `replaced in place: 1` (SmokeWisp),
   - `legacy hidden: 7 of 7`,
   - the printed `expected build log` line — write it down; Step 4 checks the
     real Console line against it word for word.
5. Sanity-diff the merged file against the backup: the ONLY differences in the
   first 203 entries may be `active: true → false` on the 7 legacy names
   (Step 2, incl. Chimney_Small) and the SmokeWisp position change
   (18.6, 22.3, 28.7) → (17.9, 25.6, 28.7) from the REPLACE-in-place override.
   Any other difference = stop, the merge is wrong.

## 2. The 7 legacy pieces — how they are removed (and how they are NOT)

The 6 Zone-H pieces — `MonsterHouse_Facade`, `MonsterHouse_Roof`, `HousePorch`,
`EyeWindow_L`, `EyeWindow_R`, `DoorMouth` — plus `Chimney_Small`, the old
straight chimney (hidden so it does not overlap `ChimneyCrook_Base`, which
sits at the same spot, (18.6, 20.3, 28.7)) — are NOT scene-only objects. Each
is a base placements entry (name = asset, e.g. MonsterHouse_Facade at
(20, 0, 27.5); EyeWindow_L/R at X 14/27, Y 5.5 — the wrong spots vs the
replica eyes at X 17/23, Y 7.6). Their BuiltWorld clones exist because
placements.json says so. Consequences:

- **Durable method (used by this run): `active=false` in the merged JSON.**
  The merge script already does it. The rebuild clones all 7 INACTIVE —
  present under BuiltWorld, greyed out in the Hierarchy, invisible in the
  world, zero overlap with the replica. Fully reversible: flip `active` back
  to `true` in the JSON and rebuild.
- **Deleting the BuiltWorld children in the Hierarchy does NOT work** as a
  removal: the next rebuild recreates them from the JSON. Same for unticking
  their active checkbox by hand — a rebuild overwrites it from the JSON.
  Hierarchy edits are fine as a temporary visual check, never as the fix.
- **Do NOT delete their templates under `BuilderTemplates`.** The templates
  stay stocked and harmless; deleting one while its entry still exists would
  turn the next build into `missing>0`.
- Full deletion of the 7 entries from placements.json is possible but NOT
  this run: it changes every count in §0 (placed drops by 7) and throws away
  the easy undo. Deactivation first; deletion is a later, separate decision.

## 3. Get the merged file onto the box

Project: `C:\Users\Administrator\Documents\Highrise Studio\Projects\MonsterHouse`
Target: `…\MonsterHouse\Assets\Scripts\placements.json`
(WorldBuilderEditor.cs is already at `Assets\Editor\` from the original build —
do not re-copy it; if the menu in Step 4 is missing, THEN re-check this file.)

1. First, back up the on-box file: copy the box's current
   `Assets\Scripts\placements.json` → `Assets\Scripts\placements.json.pre-shell.bak`
   (File Explorer copy/paste in the same folder is fine).
2. Transfer `placements_merged.json` to the box by the same GitHub → box route
   used for earlier project files (push the shell-extension folder to the
   repo, pull on the box into `C:\MonsterHouse\repo\...`), then copy it over
   the target above, RENAMED to exactly `placements.json`.
3. Verify the on-box file BEFORE opening Unity: via SSM Run Command with the
   box's Python (`C:\Program Files\Python312\python.exe`), load the JSON and
   print the entry count — it must read **231**. A wrong count means the
   transfer copied the wrong file; stop here, not in Unity.

## 4. Run the build in Unity (click level)

Prereqs: Fleet Manager session connected (fill-method password, plural SSM
path — see READY_CHECK_LIVE.md), Unity 6000.0.67f1 open on the MonsterHouse
project, Room scene open. LJ's Highrise sign-in is NOT needed for this run
(it gates Upload, not building).

1. Wait for Unity to finish importing the new placements.json. Open the
   **Console** — must show **0 errors** before continuing. (If WorldBuilderEditor
   fails to compile, the menu item won't exist; stop and report the error.)
2. In the **Hierarchy**, expand **BuiltWorld** and note the child count
   (expect **202** before the run). Also confirm **SpawnPoint** sits at
   **(20, 0, 3)** in the Inspector — the rebuild never touches it, this is
   your pre-run baseline.
3. Click the menu: **Monster House → Build World (Static)**.
4. Read the Console summary line. It must match the merge script's prediction
   EXACTLY: **`[WorldBuilderEditor] placed=230 skipped=1 missing=0`**.
   - `missing` > 0 → each warning above the summary names the template key
     and placement. Stop: restock that key under BuilderTemplates (or fix the
     extension entry's `asset`), then re-run the menu. Do not save a
     missing>0 build as the shell.
   - `placed` lower than predicted with missing=0 → stop and report; do not
     improvise.
5. Verify in the Hierarchy (click each, read the Inspector):
   - **BuiltWorld child count = 230.**
   - Every NEW shell piece name from the extension file is present under
     BuiltWorld, at its designed position (spot-check at least: one side
     wall, the back wall, the rear roof piece, the chimney crook piece).
     `SmokeWisp` appears exactly once, at its new position (17.9, 25.6, 28.7).
   - The 7 legacy names are present but **greyed out / inactive**
     (Inspector checkbox unticked): MonsterHouse_Facade, MonsterHouse_Roof,
     HousePorch, EyeWindow_L, EyeWindow_R, DoorMouth, Chimney_Small.
   - Spot-check two ORIGINALS are unmoved: **PokerTable_Main at
     (207.5, 0, 18)** and one facade piece (e.g. `MouthInterior_Black`).
   - **SpawnPoint still (20, 0, 3).**
   - ⚠️ RDP quirk: the "6" key types "2" in Unity numeric fields — if you
     type any number during checks, READ IT BACK in the Inspector before
     trusting it. Prefer not typing numbers at all in this run.
6. **Save**: close Unity and take the **Save** prompt (the proven route from
   the original build; Ctrl+S also works — the build only marks the scene
   dirty). Reopen or verify via SSM Run Command that the scene file
   `Assets\Template\Scenes\Room.unity` has a NEW write time after the build.

## 5. After the build — what this run does NOT do

- **Facade photo gate is next and is a HARD GATE** (SHELL_FIRST_ORDER Phase 2):
  Play, Game view, camera at yard level at/near SpawnPoint (20, 0, 3) facing
  the house head-on, full facade centered; the capture must be ACTUALLY
  VIEWED and honestly described before anyone calls the shell done
  (screenshot-checker rule — no viewed picture = UNVERIFIED). The new side/
  back walls should now read from oblique angles too; check one angled view
  as well as the head-on shot.
- No door/teleport work, no games wiring, no Upload in this run. PokerTable_Main
  re-wiring belongs to the later wiring phase (§0 explains why it's bare now).
- Stop the EC2 instance when the session goes idle (credit burn ~$5/day).

## 6. Rollback (if anything in Step 4 mismatches)

1. On the box, restore `Assets\Scripts\placements.json.pre-shell.bak`
   → `placements.json`.
2. Re-run **Monster House → Build World (Static)**; expect the ORIGINAL line
   `[WorldBuilderEditor] placed=202 skipped=1 missing=0` and BuiltWorld
   child count back to 202 (legacy 6 active again — that's the old truth,
   not a new problem).
3. Save the scene the same way as Step 4.6. Report what mismatched, with the
   exact Console line — do not retry with edited numbers.
