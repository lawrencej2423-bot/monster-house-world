# Texture Section 5 — Gaps Run Sheet (Monster House)

Written 2026-12-17. Execute as-is; do not re-plan on the box.

## Owner order (LJ, 2026-12-17 voice call, verbatim intent)

> "Don't shut it down. Use the remaining 10 to keep fucking working on the
> Monster House. And start adding the shit. I'm tired of just talking about
> it. Like we get it. This shit needs textures. The trees should have
> textures by now. Everything should have textures by now."

- Do **NOT** shut down the EC2 box to save credits. Use the remaining
  credits to keep working: texture **everything** remaining — trees,
  chimney, gables, side/back walls, dormer roof, ridge, skirt/scatter,
  fence, front door, signs — plus the camera zoom test, save, and private
  re-upload.
- Credit state: AWS emailed **$10 remaining 2026-12-16 01:45 PT**;
  estimated **~$4.50 on 2026-12-17**, i.e. **~24 hours of runtime
  (estimate)** at $0.18316/hr (~$4.40/day). Plenty for this session,
  fatal if left idling again. This session is timeboxed to **~2 hours
  max (estimate)**.
- **STANDING RULE (LJ, 2026-12-17): never use his credits with the box
  idle / not doing a task without shutting it down.** The box only runs
  while actively building. The Dec 10–17 idle burn after the texture
  pass is the failure this rule exists to prevent; it must not repeat.
  When work pauses with nothing queued, stop the box and verify stopped.

## State going in (verified through 2026-12-10)

- Texture pass S1–S4 done and privately re-uploaded: siding
  (MH_Siding / MH_SidingDark), slate shingles (MH_Shingles), porch wood
  (MH_PorchWood), trim wood (MH_TrimWood), ambient intensity 0.37 →
  0.555. Nothing Released/published; private draft **Monster House**,
  world ID `6b1a1dc49e1d7fd48f621a9d`.
- Gaps with no texture set: chimney, gables, side/back walls, trees.
  Front-door material undecided in prior docs; signs unreadable from
  spawn; camera zoom-out roof peak blocked by Highrise app buttons.
- Facade gate still UNVERIFIED pending LJ's head-on in-app screenshot
  from spawn (see HR_VIEW_CHECKLIST.md). No viewed picture = UNVERIFIED.
- BuiltWorld count unreconciled (230/231/234 on record). Report the
  count observed; do not "fix" it.

## Proven methods ONLY (do not retry failed methods)

- **AWS sign-in:** Builder ID route — aws.amazon.com/free → "Start
  building in console" → new sign-in experience → Continue with Google,
  using the **saved Google login** for lawrence.j2423@gmail.com in
  Secure Vault. **Never** the old IAM/root sign-in page (proven wrong
  route for this account), never ask LJ for a password that is saved.
- **Admin password:** SSM `/EC2Rescue/Passwords/i-05a00e41468f1f56b`
  (plural, latest version, with decryption), typed into Fleet Manager
  RDP as **literal keys, character by character**. Pasting corrupts it,
  browser fill truncates it, Shift-modified presses do not register.
  Never use `/MonsterHouse/AdminPassword` (old dead value). Never
  record or report the password value.
- **Unity:** 6000.0.67f1, project MonsterHouse at
  `C:\Users\Administrator\Documents\Highrise Studio\Projects\MonsterHouse`,
  scene `Assets\Template\Scenes\Room.unity`. If the
  externally-modified-scene dialog appears, click **RELOAD**; never save
  stale in-memory values over disk. Highrise sign-in inside Unity: the
  vault cannot fill that dialog (no DOM fields, proven 2026-12-09) —
  if signed out, LJ types his Highrise password himself; that is the
  only LJ step.
- **Materials: GUI / Object Picker only.** Hand-written `.mat` files
  are a proven failure (texture link does not connect; Unity wiped the
  normal-map link on restart). Drag-and-drop is unreliable over RDP;
  Object Picker search + double-click is the proven assignment path.
  Read back Element 0 on every assigned piece in the Inspector.
- **File/git/backup work on the box:** SSM Run Command (RDP character
  typing does not reach on-box PowerShell). Python is
  `C:\Program Files\Python312\python.exe` (bare `python` not on PATH).
  Repo clone on box: `C:\MonsterHouse\repo\monster-house-world`
  (`monster-house-world-main` is a ZIP extract, not a clone).
- **Upload:** green Unity toolbar button, tooltip **"Upload World to
  Highrise"** (hover and read the tooltip; icon alone misled a crew
  before). Highrise > Tools > Build > Server Bundle is a proven no-op.
  Upload targets the **existing** Monster House world
  `6b1a1dc49e1d7fd48f621a9d`, never a new world. Clear Project
  Validator items with its own **Fix** buttons. On "Upload Successful"
  click **"Not Now"** — no Create Portal, no Release, no Publish.
- **Editor rendering proves nothing:** the box has no GPU; Unity
  software rendering shows materials flat. Texture verdicts come from
  in-app screenshots only (screenshot checker rule).

## Phase 0 — Offline prep, zero box time

Do all of this before touching the instance (it is already running per
LJ's order; prep in parallel, never let it sit idle waiting on prep).

1. **Download exactly 2 new texture sets at 1K** (validator limit is
   1024; 1K avoids the shrink step), diffuse + NormalGL only:
   - **Chimney brick:** ambientCG **Bricks073C** — dark grey, seamless,
     CC0, no attribution.
   - **Tree bark:** Poly Haven **tree_bark_03** — fissured bark,
     diffuse + NormalGL, CC0, no attribution. Apply with a dark tint
     (~0.5×); near-black silhouettes, no green.
   - Fallback if a download fails: OpenGameArt "Seamless Brick
     Textures" by athile, 512×512, CC0, diffuse only.
   - Sketchfab: skip this session (0/47 downloaded, needs LJ's own
     sign-in, 3 must-have licenses unverified). Not worth credit time.
   - ambientCG / Poly Haven are the same CC0 sources S1–S4 used —
     proven import path.
2. Stage the 4 files into the repo texture folder
   (`15-texture-phase/textures/chimney-brick/` + `tree-bark/`) and
   push, so the box only runs the proven `git pull`.
3. Decisions, with defaults so the session never waits:
   - **Front door:** `MH_DoorWood` = duplicate of MH_TrimWood with a
     dark red-brown tint on FrontDoor_Open.
   - **Signs:** `MH_SignWood` (Planks039, lighter tint) on the sign
     boards. Do NOT enlarge sign text without LJ's explicit say-so;
     texture only this session unless he approves bigger/brighter.

## Phase 1 — Box setup (~15 min estimate)

1. Fleet Manager RDP to instance `i-05a00e41468f1f56b`
   (Monster House Studio, us-east-2); admin password per proven
   method above. Fleet Manager sessions last ~60 min and evict a
   second driver — one driver only; if it drops, reconnect the same
   way and resume (cloud-session persistence rule).
2. Unity open, MonsterHouse / Room.unity. RELOAD if prompted.
   Confirm Highrise toolbar chip = LJAAYY.
3. `git pull` in `C:\MonsterHouse\repo\monster-house-world`; copy the
   4 texture files into `Assets\Textures\`; Assets → Refresh.
   Import settings: diffuse Default / sRGB / Wrap Repeat; normal =
   Texture Type Normal map / Wrap Repeat.
4. **Backup scene first** → `Room.unity.pre-gaps.bak` via Run Command.
   Record BuiltWorld direct-child count observed.

## Phase 2 — Materials + assignments (~45–60 min estimate)

GUI / Object Picker ONLY. Settings mirror S1–S4: URP Lit, white base
(except noted tints), Metallic 0, Smoothness 0.5, tiling (1,1).
Read back Element 0 on every piece.

**Create:** `MH_BrickChimney` (Bricks073C), `MH_Bark` (tree_bark_03,
base tint ~0.5× dark), `MH_DoorWood` (trim-wood duplicate, dark
red-brown tint), `MH_SignWood` (Planks039, lighter tint).

**Assign — mostly reuse of existing materials, zero new downloads:**

| Pieces | Material |
|---|---|
| GableEnd_West/East, side/back walls, LowerWall/UpperWall, EyeDormerBox_Right | MH_Siding (MH_SidingDark on back wall) |
| DormerRoof_Right, RidgeCap, ShingleSkirtBand, SkirtShard_1/2/3/5/6, ShingleScatter_1–4 | MH_Shingles |
| ChimneyCrook_Base/Band/Elbow/Top/Cap, Chimney_Small | MH_BrickChimney |
| GnarledTree_*, GnarledBranch_*, TwistedTree, GroveSilhouette_* | MH_Bark |
| Fence_* | MH_PorchWood |
| LawnSign_KeepAway / LawnSign_Beware | MH_SignWood |
| FrontDoor_Open | MH_DoorWood |

**Do not touch:** eyeorange eye panes, toothgrey teeth,
MouthInterior_Black, door-glow pieces, S1–S4 assignments, inactive
BuilderTemplates. Nothing moved, deleted, or added.

**Abort rule:** any piece not found by exact name in Hierarchy → skip
it and log it. Never guess-assign, never hunt.

## Phase 3 — Camera test (~10 min estimate)

Set RTSCamera **zoomMax 50 → 70 only**. Do not touch FOV/pitch this
session unless the in-app shot still clips — one variable, reversible,
spawn framing (Zoom 15) unchanged. Record old/new values. (The
zoomed-out roof-peak blocker is Highrise's own app buttons, not a
world object; this only moves the peak clear of them.)

## Phase 4 — Save + private re-upload (~15 min estimate)

1. File > Save; confirm scene timestamp updated; verify material GUID
   reference counts in the scene file via Run Command (e.g. brick = 6,
   bark = tree/branch count assigned) and diff against the backup —
   only intended material GUIDs should change.
2. Exit Play. Green "Upload World to Highrise" toolbar button →
   existing world **Monster House** (`6b1a1dc49e1d7fd48f621a9d`).
3. Project Validator: click its Fix buttons until clean (1K textures
   should pass clean).
4. "Upload Successful" → **"Not Now" → STOP.** No Create Portal, no
   Release, no Publish. Stop conditions unchanged: name clash (variant
   naming is LJ's decision), terms/payment demand, lost sign-in.

## Phase 5 — Screenshot evidence

- **On box (record only):** one Play Game-view facade shot saved to
  `C:\monster-house\walk\Texture_S5_Gaps.PNG`. Short camera drags
  (<100px) with pauses; long drags have killed the browser session.
  Editor view cannot prove rendering (no GPU).
- **In-app (the real verdict, LJ's phone, after upload):** (1) head-on
  facade from spawn — the facade-gate shot; (2) signs close-up;
  (3) fully zoomed-out — roof peak clear of the app buttons?;
  (4) chimney/trees closer shot. Judge against HR_VIEW_CHECKLIST.md:
  siding planks/grain, wrinkles-as-folds, orange non-twin eyes,
  grey-blue jagged teeth (never white/even), sign text (spawn vs
  close-up), crooked smoking chimney, storm sky / cold moonlight.
  No viewed picture = UNVERIFIED; never report visual work done on
  counts or logs alone.

## Phase 6 — Report, and the never-idle rule

Report to LJ: pieces assigned per material (counts), camera change,
upload result, BuiltWorld count observed, remaining credit estimate,
and the in-app shots needed.

Per LJ's 2026-12-17 order the box is **not** shut down while there is
queued Monster House work — keep working through the remaining queue
(door/teleport after facade verification, games wiring, publish
packet) while credits last. But the standing rule is absolute:
**never burn his credits with the box idle.** The moment work pauses
with nothing queued — waiting on a screenshot, a sign-in, a decision,
or a blocker that cannot be worked around in ~20 minutes (estimate) —
save what's done, upload if possible, stop the instance, verify state
reads **Stopped**, and report the blocker. The box never waits on a
human again.

## Credit recovery (parallel, no box time)

AWS offers $20 per activity, $100 cap; LJ's email ("up to $80 / 6
activities") implies one activity already credited, ~$80 still
earnable from 4 more. Fastest four (estimates): AWS Budgets cost
budget (~5 min), DynamoDB table then delete (~5–10 min), Bedrock
playground prompt (~5 min), Lambda web app then delete (~10–20 min).
No card needed on the Free plan; never upgrade to Paid, never activate
advanced features / Organizations / Control Tower (eligibility
killers), delete every activity resource immediately after, and never
terminate the Monster House box for the EC2 activity. Activities must
complete before the balance hits zero and by ~2027-05-23. Verify which
activity is already complete in Console Home → Explore AWS widget
before starting.
