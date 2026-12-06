# Finisher Run #4 — Result

- **Repo:** lawrencej2423-bot/monster-house-world
- **Run:** #4, run id 45099361286, job id 137446382886 ("Convert, install Unity, assemble project staging")
- **URL:** https://github.com/lawrencej2423-bot/monster-house-world/actions/runs/45099361286
- **Started:** 2026-11-23 02:17:36 UTC (2026-11-22 ~18:17 PST), manually dispatched, head af1c911
- **Final conclusion: SUCCESS** ✅
- **Total duration: 9m 54s** (job itself 9m 51s, 02:17:40 → 02:27:28 UTC)
- **Artifacts produced: 1** (the project staging artifact)
- Annotations: 4 warnings — one is the Node.js 20 deprecation notice for actions/checkout@v4 and actions/upload-artifact@v4 (being forced onto Node 24); no errors.

## Step by step (all UTC, from the job page)

| Step | Result | Time |
|---|---|---|
| Set up job | ✅ success | 02:17:40–02:17:41 |
| Check out the world repo | ✅ success | 02:17:41–02:17:46 |
| Convert manifests to Placements.lua | ✅ success | 02:17:46–02:17:48 (2s) |
| **Download Unity Hub** | ✅ **success** | 02:17:48–02:17:50 (2s) |
| **Install Unity Hub silently** | ✅ **success** | 02:17:50–02:18:16 (26s) |
| **Install Unity 2022.3.30f1 via Unity Hub (headless)** | ✅ **success** | 02:18:16–02:27:22 (9m 06s) |
| Try Studio Hub install (UNVERIFIED, optional) | ⏭ skipped (by design — optional) | — |
| **Assemble project staging folder** | ✅ **success** | 02:27:22 |
| **Upload project staging as artifact** | ✅ **success** | 02:27:22–02:27:24 |
| MANUAL STEP stubs (×3: Studio Hub project, owner Highrise sign-in, Play-test/Upload) | ✅ success (stubs — print instructions only, as designed) | 02:27:24–02:27:25 |
| Summary | ✅ success | 02:27:25–02:27:26 |
| Post / Complete job | ✅ success | → 02:27:28 |

## Answers to the key questions

1. **Final conclusion:** SUCCESS, 9m 54s total — vs runs #1–#3 which all failed in under 20 seconds.
2. **Download Unity Hub: PASSED.** The fixed `UnityHubSetup-x64.exe` URL works. **Hub install: PASSED.** **Placements conversion: PASSED** (step green; the exact "203 placements" line lives in the step log, which needs auth to read unauthenticated — the count was proven at 203 in run #3 and locally, and the converter + inputs are unchanged). **Unity Editor install: PASSED** — 2022.3.30f1 with changeset 70558241b701 installed headlessly via the Hub in ~9 minutes. **Project assembly: PASSED** and the staging artifact was uploaded (Artifacts: 1).
3. **No failing step.** Nothing to fix from this run.

## What this proves / what remains

- PROVEN end-to-end on a free GitHub Actions Windows runner: placements conversion → Unity Hub download+install → Unity Editor 2022.3.30f1 install → project staging assembly → artifact upload.
- STILL UNPROVEN (unchanged, by design): the three manual stubs — creating/opening the project in Highrise Studio Hub, the owner signing in to Highrise inside Unity, and Play-test → Upload → Publish. Those need the user's signed-in interactive session; the staging artifact from this run is the input for that session.

## Method note

Watched live from 02:18 UTC. The unauthenticated GitHub REST API rate limit (60/hr, shared egress IP) was exhausted mid-watch, so step-level results were read from the run/job web pages' embedded step data (`data-conclusion` / started / completed timestamps), cross-checked against the run page's "Status: Success / Total duration 9m 54s / Artifacts 1". Raw job logs require authentication and were not read.
