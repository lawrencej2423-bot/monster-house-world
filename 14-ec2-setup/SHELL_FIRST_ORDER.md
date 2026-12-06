# SHELL-FIRST ORDER — Monster House Build (revised)

**Date:** 2026-12-06 · **Supersedes:** the step order in
`repo/13-build-department/BUILD_ORDER.md` and
`ec2-setup/POST_SIGNIN_ORDER_2026-12-05.md` wherever they conflict.
**Owner's order (LJ, 2026-12-06):** Build the shell of the house FIRST.
Door teleport and ALL other wiring come AFTER the whole shell is created.
No door fix, no teleport test, no game wiring until the shell is built
and the facade photo gate has passed.

**Honest baseline (unchanged):** 202 placements / 77 facade pieces are in
the saved scene by data (verified 2026-11-23), but what the facade
actually looks like from the yard has NEVER been visually verified.
Placements in a scene file are not a built, seen house.

---

## Phase 0 — Prerequisites (unchanged, not build work)
- [ ] Assets first: OpenGameArt 6/6 downloaded with licenses; Sketchfab
      downloads still need the owner's free sign-in. No downloaded asset
      is the house structure — the shell is built from its own pieces.
- [ ] Fleet Manager login works on i-05a00e41468f1f56b (current password
      at the plural SSM path `/EC2Rescue/Passwords/i-05a00e41468f1f56b`,
      fill method; never the old `/MonsterHouse/AdminPassword`).
- [ ] Owner Highrise sign-in happens FIRST in the desktop session,
      by the owner himself, while present. After that he can leave.

## Phase 1 — SHELL BUILD, piece by piece in Unity
Build / verify the shell as separate pieces, in order. If a piece reads
wrong, fix that piece — never swap in a single whole-object house model.
- [ ] Foundation / footprint and floor slab
- [ ] Walls and siding (weathered; siding wrinkles toward the nose point)
- [ ] Roofline: furrowed brow / sagging eave over the face
- [ ] Eye windows — NOT twins: left eye flat in the wall, right eye
      poking out of the roof in a dormer box
- [ ] Mouth porch: open mouth, jagged splintered grey-blue teeth
      (never white, never even), yellow door light inside the mouth
- [ ] Crooked smoking chimney
- [ ] Yard shell: gnarled bare trees (NO tree-limb arms), KEEP AWAY /
      BEWARE signs, fence, spawn platform at (20, 0, 3)
- [ ] Interior shell (empty rooms/floor only — no stations wired yet)
- [ ] Atmosphere: storm sky, lightning rig, cold moonlight
      (#B9CFEA) on yard/players, orange eye glow; zero warm light
      outdoors except the house itself (eyes + door)
- [ ] Save the scene (close-Unity → Save route). Clean check at this
      stage: Builder "0 placed, 203 skipped, 0 errors", Console
      0 errors / 0 warnings — data check only, NOT visual proof.

## Phase 2 — FACADE PHOTO GATE (HARD GATE, no exceptions)
Screenshot Checker rule stands in full: visual work is NEVER "done" on
numbers, counts, or logs alone. No viewed picture = UNVERIFIED.
A mislabeled screenshot is its own defect.
- [ ] Capture: Unity Play, Game view ONLY, yard level at/near spawn
      (20, 0, 3), facing the house head-on, full facade centered
      and uncropped. Scene view, top-down, or interior shots do not count.
- [ ] Reviewer actually VIEWS the capture and describes it honestly.
- [ ] Must show: two non-twin eyes (left flat, right dormer), furrowed
      brow, siding wrinkling to a nose point, open mouth porch with
      jagged splintered grey-blue teeth, crooked smoking chimney,
      KEEP AWAY / BEWARE signs, gnarled bare trees, no tree-limb arms.
- [ ] Colors: orange glowing eyes, yellow door light only, cold
      moonlight ~#B9CFEA outdoors, storm sky — not grey/daylight.
- [ ] FAIL on any missing/misplaced feature or wrong color → back to
      Phase 1, fix that piece, retake, re-check.
- [ ] **No door work, no wiring, no Upload until this gate passes.**

## Phase 3 — Door / teleport wiring (ONLY after Phases 1–2 pass)
- [ ] Door revert per `door-revert/DOOR_REVERT_RUNSHEET.md`: back up
      on-box TeleportDoor.lua first; reverted script in place
      (`TeleportDoor_InteriorExit = {` present, zero `ExitDoor_Trigger`);
      scene-root trigger named `TeleportDoor_InteriorExit`; BuiltWorld
      visual clone renamed `TeleportDoor_InteriorExit_Visual`.
- [ ] Leg 1 test (yard → interior) and Leg 2 test (interior → yard):
      SpawnPoint moved into the trigger, READ BACK before Play, judge
      by character location (never Lua logs). Leg 2 FIRED = character
      lands in yard ~(20, 0, 21.5).
- [ ] SpawnPoint restored to (20, 0, 3), read back, saved.
- [ ] If a leg does not fire: STOP, restore spawn, save, report —
      do not improvise.

## Phase 4 — Games wiring (ONLY after Phase 3)
- [ ] Interior stations per WIRING_PLAN.md / WIRING_RUNSHEET.md
      (poker, blackjack, PvP blackjack, party games, UI documents),
      using fresh scene-root objects for interaction scripts —
      clones are visuals only.
- [ ] Fair tap test with spawn set next to the station.
- [ ] NOTE: publish-no-games (owner decision 2026-11-23) is still on
      file — if the owner keeps it, Phase 4 moves to the V2 update
      and Phase 5 proceeds after Phase 3. Owner's call at the time.

## Phase 5 — Clean check, Upload, Publish v1.0.0
- [ ] Clean check: Builder "0 placed, 203 skipped, 0 errors";
      Console 0 errors / 0 warnings; SpawnPoint (20, 0, 3) in saved scene.
- [ ] Upload from Unity (pre-approved; validator issues fixed, never bypassed).
- [ ] Portal fields pasted from `publish-packet/PUBLISH_PACKET.md`:
      REAL GAMBLERS / Games / 20 visitors / subscription Off /
      v1.0.0 / packet tags, description, release notes, thumbnail.
- [ ] Release → Publish.
- [ ] STOP on: name clash (owner's call), terms/payment demand
      (free-only rule), any Highrise sign-in prompt (owner only).

## Phase 6 — Close out
- [ ] V2 entry appended to repo UPDATE_LOG.md.
- [ ] PASS_OFF.txt + PASS_OFF.md updated to final truth; PASS_OFF.txt
      given to the owner as a chat attachment.
- [ ] EC2 instance stopped when idle (credits burn ~$5/day running).
