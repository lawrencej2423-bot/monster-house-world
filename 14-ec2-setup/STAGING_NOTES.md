# Staging Notes — EC2 on-box staging prep

Local verification run 2026-11-22 against the local repo copy at
`~/workspace/highrise-bot/world-building/repo/` (same content as the public
github.com/lawrencej2423-bot/monster-house-world repo the EC2 box downloads).
Purpose: prove the finisher's staging steps work before the AWS console
chain runs them on the box, so nothing waits on the console.

## 1. Converter — PASS, no errors

Command (from repo root):

```
python3 12-finisher/convert_placements.py . -o Placements.lua
python3 12-finisher/convert_placements.py . --interior-wins -o Placements.lua
```

| Run | Exit | Placements | Size | Breakdown |
|---|---|---|---|---|
| default (layout wins) | 0 | 203 | 74,634 bytes | layout 97, facade 77, interior 29 |
| `--interior-wins` | 0 | 203 | 76,818 bytes | interior 79, layout 47, facade 77 |

- Both runs completed with no errors and no invalid/dropped entries.
- 50 names exist in both the layout and interior manifests (the game
  stations the interior crew re-declared at interior coordinates when the
  games moved inside the house). The converter skips the losing copy of
  each and logs it as `DUPLICATE skipped` on stderr — expected behavior,
  not an error. `--interior-wins` (what `stage_project.ps1` uses) keeps
  the interior coordinates; the default keeps the yard coordinates.
- No facade entries fell back to the generic UnityBox asset.

## 2. Finisher Step 5 source paths — ALL PRESENT, none missing

Every path `.github/workflows/finisher.yml` Step 5 copies was checked:

| Source | Status |
|---|---|
| `05-builder/builder.lua` | ✅ present |
| `03-scripts-card-games/*.lua` | ✅ 3 files: BlackjackStation.lua, CardStationShared.lua, PokerStation.lua |
| `04-scripts-party-games/**/*.lua` | ✅ 11 files (radio 2, rps 3, shared 4, trivia 2) |
| `04-scripts-party-games/**/*.uxml` | ✅ 3 files: RadioBooth.uxml, RPSArena.uxml, TriviaScreen.uxml |
| `10-interior/*.lua` | ✅ 1 file: TeleportDoor.lua |
| `11-atmosphere/*.lua` | ✅ 1 file: Lightning.lua |
| `01-layout/layout_manifest.json` | ✅ present |
| `02-house-facade/facade_manifest.json` | ✅ present |
| `10-interior/interior_manifest.json` | ✅ present |
| `11-atmosphere/atmosphere_manifest.json` | ✅ present |
| `06-assets/assets_manifest.json` | ✅ present |
| `12-finisher/convert_placements.py` | ✅ present |

**Missing paths: none.**

Expected staged totals (what `stage_project.ps1` verifies on the box):
18 `.lua` in `Assets/Scripts` (1 builder + 3 card + 11 party + 1 interior
+ 1 atmosphere + generated Placements.lua), 3 `.uxml` in `Assets/UI`,
5 `.json` in `Manifests` — 26 files total.

## 3. Files written by this prep

- `stage_project.ps1` (this folder) — ready-to-run on the EC2 box.
  Assumes the repo zip is extracted at
  `C:\MonsterHouse\repo\monster-house-world-main` and Python is installed.
  It pre-flights every source above, runs the converter with
  `--interior-wins`, assembles `staging\project` exactly like finisher
  Step 5, and prints a verification listing with the expected counts.

Note: the SSM setup script currently being run on the box installs
Python and extracts the repo but does not itself run the converter or
assemble `staging\project` — `stage_project.ps1` is that missing step,
ready to run (via SSM Run Command or in the interactive session) as soon
as the box is up.
