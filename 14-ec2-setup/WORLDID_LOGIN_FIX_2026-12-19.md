# WORLD ID + LOGIN FIX — 2026-12-19 22:57 PST (URGENT)

State: gray fix + iteration 3 saved, Gate G pass. UIWorldUpload Id
Label reads `6b273843425d66824c84b169`, name `MonsterHouse` — NOT
original `6b1a1dc49e1d7fd48f621a9d` / "Monster House". Login button
visible, project errors, ClothingAsset/ClothingDescriptor AsyncTask
exception. **DO NOT upload. Guard did its job.**

## Diagnosis (ranked)

1. **Expired Highrise session in Unity (most likely, explains all
   three signs at once).** Login button = signed out. Signed out →
   `_worlds` list never fetched (proven empty-list failure mode
   2026-12-18/19) → upload window cannot offer/select the existing
   world → it defaults to the "create new" entry: name from project
   folder (`MonsterHouse`, no space — original world name is
   "Monster House" with space) and a freshly generated local ID
   (`6b2738...`). ClothingAsset/ClothingDescriptor AsyncTask =
   catalog/avatar fetch failing unauthenticated — same root cause,
   not a scene fault.
2. **`6b273843425d66824c84b169` is almost certainly NOT a created
   draft.** A world ID only becomes real server-side when OnUpload
   succeeds. Guard aborted before invoke, so nothing was created.
   Verify (read-only, stored web login): Creator Portal creations
   list — expect only `6b1a1dc49e1d7fd48f621a9d` "Monster House".
   If a second "MonsterHouse" draft DOES exist, an earlier invoke
   created it: do not upload to it, do not delete without LJ word,
   report it.
3. Project-side ID drift (settings asset overwritten) — possible but
   secondary; check by grep below before assuming.

## How the ID is stored / where to look (on-box, read-only first)

- Scene: `worldSettingsTarget` component reference in Room.unity
  (verified True in iteration-2 cleanup) points at a WorldSettings
  asset; the ID itself lives in that asset / ProjectSettings, not
  the scene.
- Grep the whole project as text for BOTH ids, excluding Library:
  `findstr /S /I /C:"6b1a1dc49e1d7fd48f621a9d" /C:"6b273843425d66824c84b169" Assets\*.asset Assets\*.unity ProjectSettings\*`
  plus any `*.json` under Assets/ProjectSettings.
- Outcomes:
  a. Original ID found in settings asset, `6b2738` nowhere on disk →
     ID is session/UI-generated only. Fix = re-login + select
     existing world (below). **Edit nothing.**
  b. `6b2738` found in a settings asset → back that file up beside
     itself (`.pre-worldid.bak`), restore original ID string only,
     re-grep verify, then still re-login + select-world before
     upload. Never hand-edit Library/ or binary .asset files; if
     the asset is binary, restore from the pre-iteration backup
     instead and report.
  c. Neither ID on disk → selection is purely server-list driven;
     re-login + select-world is the only correct path.

## Restore original ID — correct sequence

Per Highrise docs (publishing-world / lecture-fourteen): Upload
window → **select world** updates an existing world; plain Upload
World creates a new one. So:

1. Restore signed-in state (next section). Confirm chip shows
   LJAAYY, Login button gone.
2. Reopen UIWorldUpload, wait for worlds list to populate
   (`_worlds` count > 0 logged via reflection readback).
3. Select existing "Monster House" entry — programmatically set the
   window's selected-world field by reflection to the entry whose
   id == `6b1a1dc49e1d7fd48f621a9d`; do NOT just set the `_worldId`
   Label text (cosmetic, fakes the guard, upload would still go to
   the new entry).
4. Guard readback: Label.text exact original ID + name
   "Monster House" (with space). Mismatch → abort, report.
5. Only then OnUpload via proven GUI route (UPLOAD_RETRY preflight,
   BM_CLICK "&Not Now" only, nothing published).

## Clearing Clothing error / expired session without LJ password

Stored Secure Vault Highrise login works on web only; proven
2026-12-09 it cannot be typed into the Unity dialog inside the
remote-desktop canvas. LJ standing rule: never ask sign-in again.
Try in order, stop at first success:

1. **Restart Unity GUI in console session** (kill, relaunch per
   preflight) — token may still be valid and only the catalog fetch
   wedged; reopen upload window, wait 60 s, check chip/Login and
   `_worlds` count. Clothing exception alone, with chip signed in
   and worlds populated, is non-blocking noise — log and proceed.
2. **Studio Hub session check** — open Studio Hub on-box; if Hub is
   still signed in as LJAAYY, use its launch/open-project path into
   Unity (Hub may hand Unity a fresh session). Verify chip after.
3. **Web session refresh** — sign in at create.highrise.game with
   stored vault login in the browser (proven route), confirm
   creations list shows only original world; this does NOT fix
   Unity session by itself, but confirms account/world state and
   rules out a created `6b2738` draft.
4. If chip still signed out after 1–2: session truly expired and
   **no crew-side fix exists** — Unity canvas cannot receive the
   vault login. Do NOT ask LJ for password, do NOT create new
   world, do NOT upload. Save scene, cleanup, stop EC2 verified,
   report exact blocker: "Unity Highrise session expired; upload
   held; scene saved safe on box." LJ typed Unity sign-in himself
   2026-12-09; whether to repeat is his call, raised once plainly
   by parent, not by crew mid-session.

## Never

- Upload while Label != `6b1a1dc49e1d7fd48f621a9d` exact.
- Fake guard by setting Label text only.
- Batchmode OnUpload / PublishWorld direct (proven NRE).
- Delete any `6b2738` draft if found, without LJ word.
- Ask LJ sign-in/password; type vault login into Unity canvas.

Estimate: grep+portal check 10m, restart/Hub 15m, select+guard+
upload 25m if session restores; else cleanup/stop 10m.
