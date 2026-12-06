# Editor-side static build — Monster House world

The platform-correct way to build a Highrise world: clone the stocked
templates into the scene **in the editor**, then save the scene. (The
runtime Lua builder can load all 203 placements, but Highrise Lua's
`Object.Instantiate` only accepts Prefabs — it cannot clone scene-resident
templates at runtime. The project's other editor scripts,
TemplateStocker/AtmosphereSetup, already proved this editor path works.)

## Files

| File | What it is |
|---|---|
| `placements.json` | All 203 placements as flat JSON: `{"entries": [...]}` with `name`, `asset` (template key), `x/y/z`, `ry` (yaw), `hasScale` + `sx/sy/sz`, `active`. Generated from the repo manifests — identical data to the Lua `Placements` module. |
| `make_placements_json.py` | The generator. Imports `load_placements` from `repo/12-finisher/convert_placements.py` (interior-wins) so the JSON can never drift from the Lua module. Re-run it if the manifests change, then re-copy `placements.json` to the box. It prints a verification summary (203 entries, PokerTable_Main x=207.5, SpawnPoint present) and fails loudly if a check misses. |
| `WorldBuilderEditor.cs` | Unity 6 C# **editor** script. Adds a menu item that reads `placements.json`, finds the 132 templates under the (inactive) `BuilderTemplates` root, clones one object per entry under a `BuiltWorld` root at the entry's position/yaw/scale, and marks the scene dirty. Menu-triggered only — it never runs during Play. Re-running it deletes the previous `BuiltWorld` children first, so rebuilds are clean and idempotent. |

## Deploy (on the EC2 box)

Project: `C:\Users\Administrator\Documents\Highrise Studio\Projects\MonsterHouse`

| File | Copy to |
|---|---|
| `placements.json` | `…\MonsterHouse\Assets\Scripts\placements.json` |
| `WorldBuilderEditor.cs` | `…\MonsterHouse\Assets\Editor\WorldBuilderEditor.cs` (create the `Editor` folder if it doesn't exist) |

Let Unity finish importing/compiling (Console: 0 errors) before running it.

## Run it

In Unity, with the Room scene open:

**Menu: `Monster House` → `Build World (Static)`**

Then **save the scene** (Ctrl+S) — the build marks the scene dirty but
does not save for you.

## Expected log output

One warning per missing template (none expected), then:

```
[WorldBuilderEditor] placed=202 skipped=1 missing=0
[WorldBuilderEditor] Scene marked dirty -- save the scene (Ctrl+S) to persist the build.
```

- `skipped=1` is `SpawnPoint` — it already exists in the world by design.
- Every other entry clones its template: the 126 name-keyed templates plus
  the 6 primitive keys (`UnityBox` ×25, `UnityThinBox` ×37,
  `UnityCylinder` ×8, `UnityPointLight` ×4, `UnityPrism` ×2,
  `UnityCone` ×1 facade placements).
- If `missing` is not 0, each warning names the template key and the
  placement that needed it — restock that key under `BuilderTemplates`
  and run the menu item again.
