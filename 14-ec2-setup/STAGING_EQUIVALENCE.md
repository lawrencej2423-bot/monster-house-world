# Staging Equivalence — on-box stage_project.ps1 vs GitHub finisher run #4

Verified 2026-11-22 by line-by-line comparison of:

- `.github/workflows/finisher.yml` Step 1 (Convert) + Step 5 (Assemble) —
  local repo copy at `~/workspace/highrise-bot/world-building/repo/`
- `ec2-setup/stage_project.ps1` (runs on the EC2 box)
- Run #4 record: `unity-hunt/RUN4_RESULT.md` + `unity-hunt/run4_watch.log`
  (run id 45099361286, head af1c911, SUCCESS, staging artifact uploaded)

## Verdict

**Equivalent in file set, counts, and assembly — with ONE conditional
difference in the converter flag (Difference 1 below) that means
"byte-identical to run #4's artifact" cannot be claimed from local
records. That difference, if it applies, is also the one case where the
box's output is the intended one and run #4's artifact would be the odd
one out.**

## Step 5 — Assemble project staging folder: IDENTICAL

Every copy operation in `stage_project.ps1` matches finisher.yml Step 5
verbatim — same sources, same destinations, same order:

| Source | Destination | Both |
|---|---|---|
| `05-builder/builder.lua` | `Assets/Scripts/` | ✅ |
| `03-scripts-card-games/*.lua` | `Assets/Scripts/` | ✅ |
| `04-scripts-party-games/**/*.lua` (recurse) | `Assets/Scripts/` | ✅ |
| `04-scripts-party-games/**/*.uxml` (recurse) | `Assets/UI/` | ✅ |
| `10-interior/*.lua` | `Assets/Scripts/` | ✅ |
| `11-atmosphere/*.lua` | `Assets/Scripts/` | ✅ |
| `staging/Placements.lua` (generated) | `Assets/Scripts/Placements.lua` | ✅ |
| 5 manifests (layout, facade, interior, atmosphere, assets) | `Manifests/` | ✅ |

Counts verified against the actual repo files on disk (not just the
notes): builder 1 + card-games 3 + party-games 11 + interior 1 +
atmosphere 1 + generated Placements.lua 1 = **18 .lua**; party-games
**.uxml = 3**; **manifests = 5**. Total 26 files. Agrees with both
scripts' expectations (18 / 3 / 5).

Both paths produce the same tree: `staging/Placements.lua` plus
`staging/project/{Assets/Scripts, Assets/UI, Manifests}`. The only
Step 5-area differences are cosmetic/transport, not content:

- finisher.yml additionally uploads `staging/` as a run artifact;
  the .ps1 leaves it on the box (which is where it's needed).
- The .ps1 adds a pre-flight existence check, a sorted listing, and a
  counts pass/warn check. finisher.yml's listing is unsorted, no counts.

## Step 1 — Convert manifests to Placements.lua: ONE REAL DIFFERENCE

### Difference 1 (material, conditional): the `--interior-wins` flag

- **finisher.yml:** the flag is *conditional* — appended only when the
  `workflow_dispatch` input `interior_wins` is `"true"`. The input's
  default in the workflow is **false**.
- **stage_project.ps1:** the flag is *hardcoded* — always passed.

Both variants produce 203 placements, so counts do not distinguish
them. The content does (locally verified, see STAGING_NOTES.md):

| Variant | Placements.lua size | Split (interior / layout / facade) |
|---|---|---|
| layout-wins (no flag) | 74,634 bytes | 29 / 97 / 77 |
| interior-wins (flag) | 76,818 bytes | 79 / 47 / 77 |

50 station names exist in both the layout and interior manifests. The
flag decides which copy's coordinates land in Placements.lua — e.g.
`PokerTable_Main` at x=7.5 (yard) vs x=207.5 (inside the house).

**Why this cannot be resolved from local records:** neither
`RUN4_RESULT.md` nor `run4_watch.log` records run #4's dispatch inputs.
They record the run id, head (af1c911), the Unity changeset
(70558241b701, from the result summary), and step conclusions — but not
the `interior_wins` input value, and not the artifact's Placements.lua
byte size, which would have settled it (74,634 vs 76,818).

**Consequence, stated both ways:**

- If run #4 was dispatched with `interior_wins=true`: the two paths are
  fully equivalent, Placements.lua included.
- If run #4 used the default (`false`): run #4's artifact holds the
  layout-wins Placements.lua and the box's staging holds the
  interior-wins one. The staged file *set* is still identical; only
  Placements.lua's content differs, and it changes where the 50
  duplicated game stations land — yard vs inside the house.
  Per the current design (games moved inside the house) and
  FINISHER_RUNBOOK §7 ("the finisher must run the converter with
  `--interior-wins`"), **the box's version is the intended one** — in
  that case run #4's artifact should not be treated as the gold copy
  for Placements.lua.

### Immaterial Step 1 differences (no effect on output)

- **Argument order:** finisher.yml runs `python conv . -o out
  [--interior-wins]`; the .ps1 runs `python conv . --interior-wins -o
  out`. argparse is order-insensitive here.
- **Converter path fallback:** finisher.yml falls back to
  `finisher-prep/convert_placements.py` if `12-finisher/` is missing;
  the .ps1 hardcodes `12-finisher\` and pre-flights it. `12-finisher/`
  exists in the repo, so both use the same copy. (The two converter
  copies do differ by hash, but the diff is only the known output-dir
  fix: the 12-finisher copy creates the output parent directory before
  writing. Conversion logic is identical, and both callers create
  `staging/` beforehand anyway.)

## Manifest hash check against run #4: NO RECORD EXISTS

Run #4 checked out the GitHub repo at head **af1c911**. There is no
local record of that commit's manifest hashes, and the local repo copy
has **no `.git` metadata**, so its manifests cannot be diffed against
af1c911 locally. The hash-match the task asked for therefore cannot be
performed — stated plainly rather than assumed.

For future comparison, SHA-256 of the local repo copy's manifests +
converter as they stand now (2026-11-22):

```
9b5323493b1a92d136c6aca05ffdc50d7417099500f8f87c8817c0da279d7294  01-layout/layout_manifest.json
8f0796153f47884aee9cb4a9188d4c49fc90bbe3ad60e1c48b564f76c115db81  02-house-facade/facade_manifest.json
7146d0521d82b8841ddee898e8e19c084c693b92b07346513e46ed4316db97fc  10-interior/interior_manifest.json
48418906fda456a7c2dacc47151a9f2d9c0676e3963ab9529e183420c4ac70e7  11-atmosphere/atmosphere_manifest.json
f721a244a533b421000dea6e3faf632d361f703e673a2692e1817f1efcc84515  06-assets/assets_manifest.json
ce326beea2461e8ea2a64fbd82ef1770d37cbad4a3fbd48bbad68ffb83355675  12-finisher/convert_placements.py
```

## Bottom line for the box

What lands on the EC2 box from `stage_project.ps1` is the same 26-file
staging tree run #4 assembled, with the same counts. The single open
item is Placements.lua's duplicate-resolution variant — and on that
item the box deliberately follows the runbook's required
`--interior-wins`, whether or not run #4's dispatch did.
