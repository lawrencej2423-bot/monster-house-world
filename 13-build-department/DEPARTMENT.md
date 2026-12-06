# 🏗️ The Build Department

**This department's whole job is building the Monster House world, piece by piece. Nothing else.**

Created 2026-12-05 at the owner's request, as the sister department to
`09-bug-department/` (errors). The Bug Department guards the files.
The Build Department assembles the world from those files — in order,
verified at each step, and never claiming a step is done on counts
alone.

## What "building" means here (the owner's rule)

The house is **not** one downloaded object. It is a ~95% replica of
the house from *Monster House* (2006), built **piece by piece**:

- 202 placements in the saved Unity scene (verified 2026-11-23)
- 77 of those are facade pieces alone — eyes, brow, mouth-porch,
  chimney are separate pieces, not a single house model
- The two eye windows are **not twins**: left is flat in the wall,
  right pokes out of the roof in a dormer box
- The mouth is the porch: jagged, splintered grey-blue boards,
  never white or even
- No tree-limb arms (that is climax-only in the film)

Downloaded assets (Sketchfab / OpenGameArt, free only) are
**materials and props** — trees, signs, tables, chips, speakers.
They are never substituted for the facade structure.

## Where it lives

- **Charter, build order, and checker live in this repo**, in
  `13-build-department/`, so any AI can pick the build up from
  `START_HERE.md` + this folder (GitHub-as-handoff rule).
- **The actual scene assembly happens in Unity** on the EC2 box
  "Monster House Studio" (i-05a00e41468f1f56b) — the only place
  Highrise Studio runs. GitHub machinery cannot place objects in
  a live Unity scene; it prepares, converts, and checks everything
  around that step (same honest limit as the Bug Department).
- Its GitHub workflow is `.github/workflows/build-department.yml`:
  runs on every push + manual dispatch, validates all manifests,
  runs `build_check.py`, and opens/updates one issue titled
  "🏗️ Build Department: build not ready" when the build packet
  is incomplete — never duplicate issues.

## Build order (summary — full sheet in BUILD_ORDER.md)

1. **Assets first.** Every asset downloaded and licensed BEFORE
   building continues (owner's order, 2026-12-05). OpenGameArt:
   6/6 downloaded. Sketchfab: 15 must-haves listed, downloads wait
   on the owner's own free Sketchfab sign-in.
2. **Access.** EC2 Fleet Manager login must be working (password
   reset route is in `../ec2-setup/PASSWORD_RECOVERY.md` — note:
   that folder lives outside this repo copy, in world-building/).
3. **Owner sign-in first in the session.** Highrise sign-in inside
   Unity is the owner's alone — he does it, nobody else types it.
4. **Door revert.** Exit-door trigger + script names restored to
   the exact arrangement that FIRED on 2026-11-23 (see the door
   revert run sheet). Test by character location, not logs.
5. **Facade photo gate — HARD GATE.** Yard-level front capture in
   Play / Game view, viewed by the reviewer and described honestly.
   No viewed picture = UNVERIFIED. No Upload until the photo
   passes. (Screenshot Checker rule, owned by the Bug Department,
   binds this department too.)
6. **Clean check.** Builder line "0 placed, 203 skipped, 0 errors",
   Console 0 errors, SpawnPoint restored to (20, 0, 3) with read-back.
7. **Upload → Publish v1.0.0, no games.** Per the owner's
   2026-11-23 decision: REAL GAMBLERS / Games / 20 visitors,
   fields pasted from the publish packet. Games wiring is the
   next update (V2), nothing rebuilt.
8. **Handoff.** Update PASS_OFF.txt / PASS_OFF.md to the final
   truth and give PASS_OFF.txt to the owner as a chat attachment.

## What it can NOT do (honest limits)

- It cannot see inside Unity from GitHub. Visual verdicts come
  only from screenshots taken in the live desktop session and
  actually viewed.
- It cannot sign in as the owner — not to Unity, not to Highrise,
  not to Sketchfab. It brings him to each screen and waits.
- It cannot invent completion. A step is done only when its
  verification in BUILD_ORDER.md has actually happened.
- Free only: no paid assets, no card, no paywall, ever.

## The files

| File | What it is |
|---|---|
| `13-build-department/DEPARTMENT.md` | This charter. |
| `13-build-department/BUILD_ORDER.md` | The piece-by-piece build sequence with the verification for each step. |
| `13-build-department/build_check.py` | Mechanical readiness check: manifests parse, placement counts, facade piece count, door-revert file clean. Reports PASS/FAIL, fixes nothing. |
| `.github/workflows/build-department.yml` | The department on GitHub: runs the checker on push + dispatch, reports via one issue. |
