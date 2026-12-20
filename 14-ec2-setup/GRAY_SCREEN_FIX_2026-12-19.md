# GRAY SCREEN FIX — 2026-12-19 22:27 PST (URGENT)

LJ opened the room (iteration-2 build, privately uploaded ~18:07 PST)
and got a uniform GRAY screen. Iteration-3 desktop session started
~21:29 PST concurrently — FIRST confirm whether it has uploaded
anything since 18:07; if it uploaded an intermediate build, that
build, not iteration 2, is what LJ saw. Either way fix in the live
scene before next upload; do NOT upload again until Gate G passes.

## Why gray is diagnostic (not "too dark")
Iteration-2 values are all DARK blue: camera bg #0B1622, backdrop
#16222F + emission (0.030,0.040,0.055), apron emission
(0.018,0.020,0.024), ambient #3D5A78 x1.15. None renders uniform
mid-gray. A full-screen flat gray means ONE of:
1. **Camera inside / behind a big lit surface** — sky backdrop plane
   (200x80 @ (20,26,78)) or ground apron (220x220 @ (20,-0.06,30))
   created with wrong rotation/position (e.g. backdrop left in XZ
   plane = gray ceiling over camera; apron rotated vertical = gray
   wall filling frame; backdrop z sign flipped to in FRONT of spawn).
   Default Lit material (gray, no MH_ material assigned) on either
   plane + new bright ambient/fill = exactly uniform gray.
2. **Camera under the apron / pitch sign flipped** — Pitch set -32
   (or Yaw 180 off) puts RTS camera below ground looking up at apron
   underside, or facing away from house at backdrop/apron only.
3. **RTSCamera Zoom initial = 0 / below near plane, or target lost** —
   camera inside avatar/ground slab; near-clip fills frame gray.
   ZoomMin was raised to 14 in YF5; if Zoom field itself was left
   < ZoomMin or 0, first-frame camera can sit inside geometry.
4. **Fog ON with gray fog colour / high density** — RenderSettings
   fog default colour is gray; FACADE_FIX2 said fog OFF if on. If
   fog got enabled (or density raised) everything past a few units
   fogs to flat gray, UI still visible. Matches "just a gray screen"
   with no silhouettes at all.
5. **Spawn/camera target moved** — both spawns set (20,0.1,3) in
   walkability pass; if a spawn ended inside walkway slab, a tree
   trunk, or facing -Z (street/backdrop only) the frame is one
   surface. Less likely full-gray unless inside geometry.
6. **Build still processing / asset download in app** — gray loading
   screen if LJ entered while a fresh upload (iteration 3
   intermediate?) was processing. Check build timestamps before
   assuming scene fault; ask LJ if UI/buttons/avatar visible and
   whether gray persists >60s and after rejoin. Do not stop there —
   verify scene anyway.
7. Far plane: far 160 with backdrop z78 is fine; far set SMALL
   (e.g. 16 typo) would clip house to bg colour #0B1622 = dark
   blue-black, NOT gray. Low probability, still read back.

## Gate 0 — read back, log, change nothing yet (~10 min)
From scene file / batchmode-as-Administrator editor script, log:
- RTSCamera: Pitch, Yaw, Zoom, ZoomMin, ZoomMax, Fov, target/offset
  fields, target object name. Expect Pitch +32, Fov 46, Zoom 14-70.
- Unity Camera: near, far (expect >=160), clear flags, bg #0B1622,
  culling mask (must include Default + house layers).
- RenderSettings: fog on/off, fog colour, mode, density/start/end;
  ambient mode/colour/intensity (expect Flat #3D5A78 x1.15);
  skybox material name.
- Sky backdrop + ground apron + treelines: name, position, rotation
  euler, scale, material name + base colour + emission, collider
  presence. Expect backdrop (20,26,78) rot facing -Z (plane normal
  toward spawn), apron (20,-0.06,30) flat XZ, NO colliders.
- Both SpawnPoints: position (20,0.1,3), rotation facing +Z/house.
- Any object with bounds covering spawn camera volume: list active
  renderers whose world AABB contains (20,8,-10) or (20,2,3) and
  scale >20 on any axis (backdrop/apron/storm/neighbour suspects).
- Build/upload timestamps: last successful upload time vs 18:07.

## Fix order (stop at first that explains gray; reversible)
G1. FOG: if fog on -> OFF. (One-line, most uniform-gray cause.)
G2. BACKDROP/APRON: if rotation/position/material wrong -> set
    backdrop (20,26,78) facing -Z, MH_StormBackdrop #16222F
    emission (0.030,0.040,0.055); apron (20,-0.06,30) flat,
    emission (0.018,0.020,0.024); strip colliders both. If either
    still suspect, DEACTIVATE both and upload-test: ceiling edge
    returning is acceptable, gray screen is not. Re-add correctly
    after.
G3. CAMERA: Pitch +32 (sign!), Yaw facing house (+Z view dir),
    Zoom initial 35 (mid-range, inside 14-70), ZoomMin 14,
    ZoomMax 70, Fov 46, near 0.1-0.3, far 160, bg #0B1622,
    culling mask Everything. Target = avatar/spawn, offset y+3 max.
G4. SPAWN: both (20,0.1,3) facing house; no collider overlap
    capsule r0.35 h1.8; NavMesh rebake LAST if anything moved,
    path gates spawn->porch/street/mid/both lawns PathComplete.
G5. If all readbacks were already correct: suspect app-side
    processing/cache — re-upload same scene via proven GUI route
    (UPLOAD_RETRY preflight, _worldId Label.text guard exact
    6b1a1dc49e1d7fd48f621a9d, BM_CLICK "&Not Now" only, never
    batchmode PublishWorld, nothing published), then LJ rejoins
    fresh. Log build id/time so LJ's rejoin tests the new build.

## Gate G — before upload
- Projection log: house centre, roof peak, moon, both tree bases
  project inside viewport x0.05-0.95 / y0.10-0.92 at Zoom 35 and 70.
- Raycast from computed spawn camera position toward house centre:
  first hit must be house/yard geometry, NOT backdrop/apron/fog
  volume; camera position must be above apron (y>1) and z<20.
- Sentinel sweep unchanged: ambient #3D5A78 x1.15, Moonlight 2.3,
  FacadeFill 220/range36, eye emission, door glow z25.15, signs.
- Upload proven GUI route only; cleanup verified; EC2 stop/verify.
- Visual verdict UNVERIFIED until LJ rejoins and screenshots:
  head-on spawn, zoomed out, sign close-up, tree close-up + walk
  spawn->porch->street. Gray persisting after G1-G5 = escalate
  with LJ screenshot of the gray screen itself (UI visible or not
  splits scene fault vs app loading).

Estimate: Gate 0 10m + fix 10-20m + upload/cleanup/stop 25m.
