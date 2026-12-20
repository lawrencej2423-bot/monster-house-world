# GRAY 2 + UNITY HIGHRISE RE-LOGIN — 2026-12-20 05:07 PST

LJ 2026-12-20 05:07 PST: "Still gray log back In to hr on untiy".
Iteration 3 + gray fix privately uploaded ~23:18 PST 2026-12-19 to
original world `6b1a1dc49e1d7fd48f621a9d` "Monster House", nothing
published, EC2 stopped/verified. Camera fix is IN that upload
(RTSCamera m_zoom 15->35, m_fov 38->46, pitch 38.675->32,
yaw 45.034->0, zoomMin14/max70, Gate G projection+raycast pass,
editor render gray pixels 6.7%). LJ still sees uniform gray ~6 h
later. **Camera framing alone did not explain it. Do not re-tune
camera blind. This session: prove which layer is gray — server
build, app cache, runtime scene load, or geometry — then re-login
to Highrise inside Unity (LJ's own instruction) and re-upload.**

## What iteration-3 upload evidence does / does not prove

Proven: worlds list count=2, original entry found + selected,
guard Label exact ID+name, "Change world?" &Yes, OnUpload ran,
"Upload Successful" dialog, BM_CLICK &Not Now only,
ProjectSettings/WorldSettings.asset `_publishedId` now original
(iteration-2 upload had written `6b273843425d66824c84b169` there).
NOT proven: server-side build processing succeeded, bundle was
associated/deployed to the draft LJ opens, app downloaded the new
build. Upload window STILL showed generic "errors in your project"
help label + ClothingDescriptor AsyncTask exception in log during
that upload. "Upload Successful" = bundle accepted client-side;
it is not a portal build-succeeded verdict.

## Diagnosis ranked

1. **Server build processing failed / never deployed.** Expired or
   half-expired Highrise session (Login button seen 22:57, Clothing
   catalog fetch failing unauthenticated) can let the client bundle
   + "succeed" locally while server validation/asset conversion
   fails or the build never attaches to the draft. App then serves
   the previous gray build (iteration 2) or a gray placeholder.
   ~6 h elapsed rules out normal processing delay. **Portal builds
   tab is the first check — before touching EC2.**
2. **Session half-valid.** Worlds list populated (count=2) yet
   Clothing fetch unauthenticated = cached world list + dead token
   for other endpoints. Same root cause as WORLDID sheet; LJ's
   05:07 instruction authorizes the re-login step he typed himself
   2026-12-09. Fresh session + re-upload is the fix if portal
   shows failed/stale build.
3. **Runtime scene-load failure.** Lua error on load, template
   Room.unity missing from build scenes, or worldSettingsTarget
   pointing at wrong/empty scene -> world never activates, app
   shows flat gray clear screen with UI. Editor Gate G cannot see
   this; only Play-mode log + build-scene readback can.
4. **Avatar/spawn failure via ClothingDescriptor.** If avatar
   clothing/avatar asset fetch fails at runtime, avatar may not
   spawn; RTSCamera centre-on-spawn/target then sits at origin or
   under apron -> gray. Check RTSCamera target fields + spawn
   capsule + Play log for avatar/clothing exceptions.
5. **Materials/shader stripping.** Missing shader usually renders
   magenta/pink, not gray; uniform gray = default Lit everywhere
   or unlit gray. Lower probability, cheap to count: renderers
   with null material / default Lit / error shader.
6. **App cache.** LJ rejoining a cached iteration-2 build. Force-
   close + fresh join after portal confirms new build deployed;
   do not ask LJ to test again until portal timestamp is new.

## Phase 0 — Portal build status FIRST (browser, stored web login, ~10 min)

1. create.highrise.game (stored Secure Vault web login; never ask
   LJ) -> creations -> Monster House -> builds tab:
   `https://create.highrise.game/dashboard/creations/worlds/6b1a1dc49e1d7fd48f621a9d?tab=builds`
2. Record: latest build timestamp, status
   (succeeded/failed/processing), size (expect ~23.1 MB for
   iteration 3), any error text verbatim. Screenshot/readback.
3. Branch:
   - Latest build FAILED or timestamp pre-23:18 -> diagnosis 1/2
     confirmed enough: proceed Phase 1 re-login + re-upload.
   - Latest build SUCCEEDED ~23:18, 23.1 MB -> server deployed;
     gray is runtime/app-side: still do Phase 1 login (LJ ordered
     it, Clothing error must clear) + Phase 2 runtime checks,
     decisive test Phase 3 before re-upload.
   - Second "MonsterHouse" draft exists (6b2738) -> report only,
     never upload/delete it without LJ word.
4. Checkpoint report portal verdict before starting EC2.

## Phase 1 — Unity Highrise re-login (LJ types himself, ~20 min)

Route: aws.amazon.com/free Builder ID stored Google login, start
EC2 i-05a00e41468f1f56b us-east-2, admin password on-box SSM
latest only, never output. GUI Unity console session (autologon
route per UPLOAD_RETRY preflight). Project
`C:\Users\Administrator\Documents\Highrise Studio\Projects\MonsterHouse`.

1. Open Unity, read chip/Login state, console errors verbatim
   (ClothingAsset/ClothingDescriptor lines), worlds count.
2. Try crew-side first, in order: (a) restart Unity GUI, wait 60 s,
   recheck chip + worlds; (b) Studio Hub signed-in launch path.
   Chip LJAAYY + Login gone + Clothing error gone = session
   restored, skip to Phase 2.
3. If still signed out: **prepare the login form for LJ takeover**
   (his 05:07 instruction; same as 2026-12-09 when he typed it
   himself):
   - Bring the desktop/Unity tab down into chat so LJ sees it
     there; do not make him switch tabs hunt.
   - Open Highrise menu -> Login inside Unity; leave the form
     open, username field focused, nothing typed by crew.
   - Hand control to LJ: he types his own Highrise username +
     password himself. **Never ask password in chat, never type
     vault login into Unity canvas (proven impossible 12-09),
     never record/screenshot the filled form.**
   - When LJ returns control: verify chip LJAAYY, Login button
     gone. Restart Unity once; confirm session persists, worlds
     list populates count>=1 with original entry, Clothing
     exception absent from fresh log. If Clothing error persists
     signed-in, log verbatim and continue Phase 2 check 5.
4. If LJ unavailable for takeover: save nothing changed, cleanup,
   stop EC2 verified, report blocker plainly. Never idle box
   waiting.

## Phase 2 — Runtime/scene readbacks (batchmode-as-Administrator OK for reads, ~20 min)

Log, change nothing yet:
1. WorldSettings.asset `_publishedId` == original exact; grep both
   IDs in Assets/ProjectSettings (6b2738 must not be the target).
2. Build scenes list includes Assets/Template/Scenes/Room.unity;
   worldSettingsTarget non-null, points at that scene/settings.
3. RTSCamera all fields: m_zoom35 zoomMin14 zoomMax70 m_fov46
   pitch32 yaw0, target/centre fields + target object name;
   Unity Camera near0.2 far160 bg #0B1622 culling Everything.
4. Both SpawnPoints (20,0.1,3) facing house, capsule overlap none.
5. Clothing/avatar: any ClothingDescriptor/ClothingAsset
   components in scene (template leftovers?) — list objects;
   package version; console error count by type. Template
   clothing objects not part of design -> deactivate (never
   delete), log names.
6. Materials: count active renderers null-material / default Lit /
   error shader; sentinel materials (siding/eye/door/sign) intact.
7. Play mode (editor, 60 s): console Lua/runtime errors verbatim,
   avatar spawns at spawn, camera frames house. Editor render is
   NOT visual verdict (no GPU) — log errors only.
8. Backdrop/apron/treeline/storm banks: transform/material/
   collider readback vs gray-fix values; fog false.

## Phase 3 — Decisive test if portal build had succeeded (~15 min)

If Phase 0 showed deployed build yet LJ gray: remove every
scene-side gray suspect in one reversible pass before re-upload:
deactivate MH_SkyBackdrop, MH_GroundApron, treelines, storm banks
(ceiling edge returning is acceptable, gray is not); camera bg
stays #0B1622. NavMesh rebake last + 5 path gates PathComplete.
If LJ still gray after this upload + portal success, scene is
exonerated: fault is app/account/build pipeline — escalate with
portal build id + LJ gray screenshot (UI visible or not), do not
keep rebuilding geometry.
If Phase 0 showed failed/stale build: skip deactivation, keep
backdrop/apron, fresh-session re-upload is the test.

## Phase 4 — Re-upload + portal verification (~30 min)

1. Proven GUI route only (UPLOAD_RETRY 10-item preflight):
   UploadFallback dropped pre-reboot, sentinel/status deleted,
   logs dir exists, /IT highest task, autologon on-box SSM.
2. Guard: selected-world entry id exact
   `6b1a1dc49e1d7fd48f621a9d`, Label.text exact + name
   "Monster House" (space), worlds count logged. Mismatch = abort,
   never fake Label, never upload 6b2738, never batchmode.
3. OnUpload -> "Upload Successful" -> BM_CLICK "&Not Now" only.
   Nothing Released/published.
4. **Portal verify before telling LJ to rejoin:** builds tab shows
   NEW build timestamp, status succeeded (wait processing to
   terminal state, check every few min, cap 30 min then report),
   size logged. Upload dialog alone is not done.
5. Cleanup verified: Unity 0, UploadFallback/sentinel/status
   removed, MH tasks 0, autologon off DefaultPassword deleted,
   scene saved. EC2 stop + verify Stopped. Never idle.
6. Report: portal old vs new build verdict, login route used
   (crew-restored vs LJ takeover), Clothing error cleared or not,
   Phase 2/3 findings, new build timestamp/size. LJ then force-
   closes app, rejoins fresh, screenshots head-on/zoomed-out/
   sign/tree + walk spawn->porch->street. Visual UNVERIFIED
   until viewed screenshots; Bug rescore vs 37.3% after.

Estimate: Phase 0 10m + Phase 1 20m + Phase 2 20m + Phase 3 15m
(if needed) + Phase 4 30m + cleanup/stop 10m = ~1.5-2 h desktop.
Checkpoint each phase; slip reported before estimate expires.
