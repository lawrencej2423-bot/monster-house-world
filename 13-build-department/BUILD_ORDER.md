# Build Order — Monster House, piece by piece

Verified baseline (2026-11-23, data only — NOT visually verified):
202 placements in the saved scene, 77 facade pieces, 203 placement
entries in Placements data (1 SpawnPoint skipped by the builder).

## Step 0 — Assets first (owner's order, 2026-12-05)
- [ ] OpenGameArt: 6/6 downloaded, licenses saved alongside
      (Poker Pack, Spooky Forest, dead trees, fence, sign, speaker)
- [ ] Sketchfab: 15 must-have models listed with previews;
      downloads require the owner's free Sketchfab sign-in
- [ ] No asset is used as the house structure — facade is built
      from its 77 pieces; assets are props/materials only

## Step 1 — Access to the box
- [ ] Fleet Manager login works on i-05a00e41468f1f56b
      (if the stored password is rejected: EC2Rescue ResetAccess
      route — never guess, never brute-force)

## Step 2 — Owner Highrise sign-in (FIRST in the session)
- [ ] Owner signs in inside Unity himself, while present
- [ ] After that, he can leave; the rest is Jett's

## Step 3 — Door revert (exact firing arrangement)
- [ ] On-box TeleportDoor.lua backed up first
- [ ] Scene-root trigger named TeleportDoor_InteriorExit
- [ ] BuiltWorld visual clone named TeleportDoor_InteriorExit_Visual
- [ ] Zero ExitDoor_Trigger anywhere
- [ ] Leg 2 test: SpawnPoint (220, 0, 0.9) read back before Play;
      FIRED = character lands in yard ~(20, 0, 21.5)
- [ ] SpawnPoint restored to (20, 0, 3), read back, saved

## Step 4 — Facade photo gate (HARD GATE, no exceptions)
- [ ] Unity Play, Game view only, yard level at/near (20, 0, 3),
      facing the house head-on, full facade centered, uncropped
- [ ] Must show: two non-twin eyes (left flat, right dormer),
      furrowed brow, siding wrinkling to a nose point, open mouth
      porch with jagged splintered grey-blue teeth, crooked smoking
      chimney, KEEP AWAY / BEWARE signs, gnarled bare trees,
      no tree-limb arms
- [ ] Colors: orange eye glow, yellow door light only, cold
      moonlight ~#B9CFEA outdoors, storm sky — not grey/daylight
- [ ] Reviewer actually VIEWS it and describes it honestly
- [ ] FAIL = fix, retake, re-check. No Upload on a fail.

## Step 5 — Clean check
- [ ] Builder: "0 placed, 203 skipped, 0 errors"
- [ ] Console: 0 errors / 0 warnings

## Step 6 — Upload and Publish v1.0.0 (no games)
- [ ] Upload from Unity
- [ ] Portal fields pasted from the publish packet:
      REAL GAMBLERS / Games / 20 visitors / subscription Off /
      v1.0.0 / packet tags, description, release notes
- [ ] STOP on: name clash, terms/payment demand
- [ ] Release → Publish

## Step 7 — Close out
- [ ] V2 entry appended to UPDATE_LOG.md
- [ ] PASS_OFF.txt + PASS_OFF.md updated to final truth;
      PASS_OFF.txt given to the owner as a chat attachment
- [ ] EC2 instance stopped when idle (credits burn while running)
