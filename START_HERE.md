# START HERE — pickup guide for any AI continuing this project

**Owner:** Faceless — called **LJ** (spelled L-J-A-Y), Highrise username
LJAAYY. GitHub account: lawrencej2423-bot.
**Project:** a Highrise **WORLD** (a Studio world project — NOT a regular
room) built as a **99% replica** (owner's target, raised 2026-12-06) of
the house from the 2006 animated film *Monster House*, matched against
the reference picture in `00-reference/`. Playable area = the front yard;
the game floor (poker, blackjack, trivia, RPS, radio) is INSIDE the
house, reached through the front-door teleport. One world, two areas.
Storm night sky, lightning, moonlight as the key light; the only warm
glow comes from the house itself (orange eye windows, yellow door).

**CURRENT ORDER OF WORK (owner, 2026-12-06 — supersedes everything
below it in older files):**
1. Build the house **SHELL first, in sections** (see "Sectional shell
   build" below). Doors/teleport, games wiring, upload and publish
   ALL come after the shell.
2. Facade photo gate after the shell (hard gate — no upload without it).
3. Only then: door revert, remaining wiring, Upload, Publish v1.0.0.

## Read in this order
1. This file, then `PASS_OFF.txt` (plain-text twin: `PASS_OFF.md`) —
   the current-state supplement. NOTE: PASS_OFF is dated 2026-11-24;
   where it conflicts with this file's Dec 5–6 status, THIS file wins.
2. `00-reference/REFERENCE.md` — film-accuracy source of truth.
3. `design-docs/DESIGN.md` — full design spec. Its "original in that
   style" wording is SUPERSEDED by the 99% replica brief; games are
   INSIDE the house, not in the yard.
4. Section folders `01-layout` … `13-build-department` — manifests,
   guides, scripts. `13-build-department/BUILD_ORDER.md` is the build
   sequence, BUT its door/publish steps are superseded by the
   shell-first sectional order in this file.
5. The sectional shell plan: `14-ec2-setup/shell-extension/sections/
   SECTION_PLAN.md`. Cumulative files cum0…cum6 + generate_sections.py
   live there. The rest of `14-ec2-setup/` holds the EC2 run sheets,
   the editor builder, the shell audit, the door-revert pack, the
   publish packet, and the wiring run sheets.
6. `08-qa/SWEEP_REPORT.md` — QA state (data checks only; data-green is
   NOT visual verification — see the screenshot rule below).
7. `UPDATE_LOG.md` + `updates/` — version history. Every finished
   update is versioned V1, V2, … and DM'd to the owner by his bot
   (V1 note still queued — bots are down, see Status).

## Standing rules from the owner (do not break)
- **Free only.** No paid services, no credit card, no paywalls. The
  interactive build runs on the owner's free-plan AWS EC2 box (see
  Status); GitHub Actions free runners run the departments and the
  finisher staging pipeline.
- **Master files live HERE, in this repo** — never only on a cloud
  machine. If a session wipes, re-open these files and re-upload.
- **The final upload is pre-approved** (owner, 2026-11-22): when the
  build is finished and verified, start the Highrise upload without
  asking again. The owner then visits the world in-game himself.
  NOTE: under the 2026-12-06 order, "finished" means shell built +
  facade photo gate passed first.
- **Bug Department** (`.github/workflows/bug-department.yml` +
  `09-bug-department/`): runs on GitHub alone — every push + every
  6 hours — auto-fixes safe mechanical issues and opens/closes its
  own issue for the rest. It needs no AI session.
- **Never put secrets in this repo.** No bot tokens, no API keys, no
  password values, ever. (Operational IDs, the instance's public IP,
  and SSM parameter PATHS are in `14-ec2-setup/` with the owner's
  explicit approval, 2026-12-06 — paths and IDs only, never values.)
- The owner's two Highrise bots are currently DOWN (host restart
  2026-11-02); relaunching them needs the owner to supply each bot's
  Highrise token once, in person. That is also why the V1 DM hasn't
  been sent yet.
- Verify bot presence in a room by WHISPER, not DM. Settle any
  running game before switching bot modes (gold safety).
- **Shell-first (owner, 2026-12-06):** the house shell is built and
  verified before ANY door/teleport work, games wiring, upload, or
  publish. The door revert is deferred, not cancelled.
- **Sectional build (owner, 2026-12-06):** build the shell in
  sections, one at a time, each section verified before the next
  starts. Never one all-at-once build — mistakes compound.
- **99% piece-by-piece (owner, 2026-12-05/06):** the house is built
  from separate pieces (77 facade pieces + shell extension), matched
  against the reference picture. Never drop in a whole-object house
  model; downloaded models are dressing only.
- **Screenshot checker rule (owner, 2026-11-23):** visual work is
  NEVER "done" on numbers, counts, or logs alone. Every visual
  milestone needs a real screenshot captured in the working session
  and actually VIEWED, described honestly, before it is reported
  done. No viewed picture = UNVERIFIED. A mislabeled screenshot is
  its own defect.
- **No-checklist-talk (owner, 2026-12-06):** once the desktop session
  is in, start building immediately; run sections back-to-back;
  report only when a section is actually built/saved or a step fails.
- **Sign-ins are the owner's alone:** Jett never holds or types the
  owner's Unity, Highrise, or Google passwords. The owner's Highrise
  sign-in happens FIRST in a desktop session, while he is present;
  after that Jett finishes alone.
- **Build Department** (`13-build-department/` +
  `.github/workflows/build-department.yml`): sister to the Bug
  Department; assembles the world piece by piece in order. Like the
  Bug Department it cannot see inside Unity and cannot sign in as
  the owner — visual verdicts come only from viewed screenshots.
- **EC2 box:** stop the "Monster House Studio" instance when idle.
  It burns ~$0.18316/hr from a finite free-plan credit ($59 left on
  2026-12-05). Files on the box survive a stop; nothing is deleted.

## Status — 2026-12-06 (read this, not the V1 status)

**The world is NOT published, NOT uploaded, and the house shell is
NOT built yet.** Publish is on hold by the owner's order until the
shell is built and the facade photo gate passes.

What IS verified:
- Editor build (2026-11-23): 202 objects placed in the scene on the
  EC2 box (skipped=1 SpawnPoint, missing=0), 77 of them facade pieces;
  storm atmosphere standing; Play-verified geometry. This is DATA
  verification only — the facade's look from the yard is UNVERIFIED.
- Shell audit (2026-12-06): the existing build is a facade ~3 units
  deep. Missing: side walls, back wall, rear roof slope, house floor,
  second-storey structure; chimney is straight, not crooked; 6 legacy
  whole-object pieces overlap the replica and must be deactivated in
  their sections.
- Sectional shell plan READY (in this repo under
  `14-ec2-setup/shell-extension/`): 29 new shell placements designed;
  merged set = 231 entries; 6 cumulative section files generated and
  verified; builder tilt patch (full rx/ry/rz) verified — required
  before Section 5 only. Expected final build line:
  placed=230, skipped=1, missing=0.
- PokerTable_Main wiring is saved in the scene, but a shell rebuild
  wipes clone wiring — it will be re-done in the games phase, after
  the shell. Tap behaviour on clones is still UNTESTED fairly.
- Teleport: Leg 1 (yard→interior) fired; Leg 2 fired once, then
  regressed after a rename. Door revert is prepped/verified SAFE and
  DEFERRED until after the shell.
- Assets: OpenGameArt 6/6 downloaded with licenses. Sketchfab 15
  must-have models previewed; downloads await the owner's own free
  sign-in. The shell needs no downloaded models.
- Access: EC2 Administrator password was reset 2026-12-05 via
  EC2Rescue ResetAccess (owner ordered: log everything out first).
  Current password is in SSM at /EC2Rescue/Passwords/
  i-05a00e41468f1f56b (version 5) — read it there, use the Fleet
  Manager FILL method, never record the value. Login verified first
  try Dec 5 and Dec 6. The old /MonsterHouse/AdminPassword is dead.
- AWS credits: $59 remaining on 2026-12-05; free plan ends ~May 23,
  2027 or when credits run out. Stop the box when idle.
- Bots: LJAAYYBot and LJAAYY2 are both DOWN (since 2026-11-02).
  Relaunch needs the owner to supply each token once; the full staged
  update stack (!online/!offline, !bank fix, cashout rules) goes in
  on that same relaunch, verified in-room by whisper.
- Highrise sign-in inside Unity has NEVER been completed. It is the
  owner's step, first in the session, when he is present.

## Sectional shell build (the current job)

Build with cumulative files — the builder rebuilds from ONE file, so
each step loads all verified sections plus the new one. Never load a
section-only file alone (it would wipe the rest). SpawnPoint (20, 0, 3)
is in every cumulative file and is always the skipped=1.

| Section | Content | Expected line |
|---|---|---|
| 1 | Foundation, floor, side + back walls (shell depth) | placed=125 |
| 2 | Siding + wrinkles / nose point | placed=137 |
| 3 | Porch / mouth (teeth: 9 upper + 7 lower, never white/even) | placed=171 |
| 4 | Eyes + dormer + brow | placed=189 |
| 5 | Roof + crooked chimney + smoke (tilt patch required first) | placed=209 |
| 6 | Yard framing (trees, KEEP AWAY / BEWARE signs) | placed=230 |

Every step: skipped=1, missing=0, Console 0 errors, spot-check in
scene data, save, verify scene write time via SSM. A section that
fails its check is fixed in that section before the next one starts.

After Section 6: the **facade photo gate** — Unity Play, Game view,
yard level at spawn (20, 0, 3), head-on, full facade centered. Must
show two non-twin orange-glowing eyes (left flat, right in a dormer),
furrowed brow, siding wrinkling to a nose point, open mouth porch
with jagged splintered grey-blue teeth, crooked smoking chimney,
gnarled bare trees, KEEP AWAY/BEWARE signs, storm sky, cold moonlight
(~#B9CFEA), zero warm light outdoors, and real depth at both edges.
The reviewer must actually VIEW it. FAIL = fix, retake, re-check.
No Upload on a fail. (A head-on photo cannot prove back wall / floor
/ second storey — those are verified in scene data / angled view.)

Only after the gate passes: door revert → clean check → Upload →
portal metadata from the publish packet (REAL GAMBLERS / Games /
20 visitors / subscription Off / v1.0.0) → Release → Publish.
STOP conditions: owner's Highrise sign-in, a REAL GAMBLERS name
clash, or any terms/payment demand (free-only stands).

## Where everything lives
- This repo (GitHub): master project files — design, manifests,
  scripts, departments, logs, and (under `14-ec2-setup/`) the EC2
  run sheets, sectional shell plan, editor builder, and publish
  packet. If it is not in this repo, it is not backed up.
- EC2 box "Monster House Studio" (i-05a00e41468f1f56b, us-east-2):
  the Unity project MonsterHouse (Unity 6000.0.67f1) where the world
  is actually built. Access: AWS console (Builder ID) → SSM for the
  password → Fleet Manager Remote Desktop (fill method).
- GitHub Actions: Bug Department (push + 6h), Build Department,
  finisher staging pipeline. Actions cannot see inside Unity and
  cannot sign in as the owner.
