# BUILDER_FIX_NOTES.md — builder.lua Play-test failure: code review + draft patches

**Failure under review (live, Unity 6000.0.67f1 / Highrise Studio package
com.pz.studio 0.29.15):** builder.lua (Server script on WorldBuilder) logged
`placements source: embedded fallback (no usable Placements module)`, then
`GameObject.new("BuiltWorld")` returned nil inside its pcall, then
`GameObject.Instantiate(...)` returned nil inside its pcall
(`could not clone template 'WelcomeSign'`). 0 objects placed.

**Evidence rule for this document:** every claim is quoted from code in this
repo (paths + line numbers). Where the codebase offers no precedent for a
call, the notes say so instead of guessing at Highrise internals. Patches in
section (b) are **probe-gated**: each one names the live observation that
confirms it before it is applied.

**Files reviewed:**
- `repo/05-builder/builder.lua` (the only copy in the workspace; staging
  copies it verbatim — `ec2-setup/stage_project.ps1` line 100)
- `repo/03-scripts-card-games/*.lua`, `repo/04-scripts-party-games/**/*.lua`,
  `repo/10-interior/TeleportDoor.lua`, `repo/11-atmosphere/Lightning.lua`
  (the staged Scripts set)
- `repo/12-finisher/convert_placements.py`,
  `finisher-prep/convert_placements.py`,
  `finisher-prep/test-output/Placements.lua`,
  `finisher-prep/test-output/Placements-interior-wins.lua`,
  `ec2-setup/stage_project.ps1`

---

## (a) Type-mixing catalogue — builder.lua

`placeOne` (L330) is written entirely against the **GameObject** surface:
it writes `obj.name` (L371), `obj.transform.position` (L372),
`obj.transform.rotation` (L373), `obj.transform.localScale` (L375),
`obj.transform.parent` (L378), and calls `obj:SetActive(...)` (L381/L383).
Every helper feeding it must therefore hand it a GameObject. Where a
**Transform** can leak into that chain — or a conversion can silently
produce nil — is catalogued below.

### findTemplate (L243–255) — returns to placeOne L~375 caller chain

| Path | Code | Raw type | Returned type |
|---|---|---|---|
| Primary | `templatesRoot.transform:Find(assetName)` (L246), then `return child.gameObject` (L249) | Transform (`child`) | GameObject — **if** `.gameObject` evaluates non-nil |
| Fallback | `return GameObject.Find(assetName)` (L254) | GameObject | GameObject |

Hazards:

- **H1 — nil conversion swallows the fallback.** L247–250:
  `if ok and child ~= nil then return child.gameObject end`. If
  `.gameObject` on a `Transform:Find` result is nil in this binding, the
  function returns nil *immediately* — the `GameObject.Find` fallback at
  L254 is never reached. Our codebase corroborates `.gameObject` only on a
  **Collider** parameter (`other.gameObject:GetComponent(Character)` —
  PokerStation.lua:91, StationSpotTrigger.lua:16, RPSPodiumTrigger.lua:12),
  never on a `Transform:Find` result. This is the one place where the
  primary path can produce a different *effective* result than the fallback
  path despite both being written to return a GameObject.
- **H2 — the identity comparison downstream.** `findExisting` compares
  `found == templateObj` (L277), where `found` is a GameObject from
  `GameObject.Find`. The comparison is only meaningful if `templateObj`
  is also a GameObject; a Transform leaking out of findTemplate would make
  it silently never match (no error, wrong behaviour).

### findExisting (L257–285)

| Path | Code | Raw type | Returned type |
|---|---|---|---|
| Under-root | `root.transform:Find(name)` (L265), then `return child.gameObject` (L268) | Transform | GameObject — same H1 caveat |
| Scene-wide | `GameObject.Find(name)` (L273) | GameObject | GameObject |

- **H1 applies again at L268:** a nil `.gameObject` makes findExisting
  return nil at once ("not placed yet"), so placeOne proceeds to clone —
  a duplicate-placement risk rather than a hard failure.
- The under-root lookup exists because of a documented name-collision:
  BUILDER.md L229–233 — when a placement's name equals its template's name
  (e.g. `WelcomeSign`), scene-wide `GameObject.Find` returns the *template*,
  so the builder checks under its own root first.

### isUnderTemplates (L226–243)

- Expects GameObjects in: reads `obj.transform` (L230) and
  `templatesRoot.transform` (L231 area), then walks the `Transform.parent`
  chain comparing Transform identity. Both call sites pass GameObject.Find
  results — type-consistent as written. (A Transform input would also
  survive, since it only ever touches `.transform` and `.parent`; no call
  site passes one.)

### getOrCreateRoot (L286–298)

- `GameObject.Find(CONFIG.ROOT_NAME)` (L287) → GameObject.
- `pcall(function() return GameObject.new(CONFIG.ROOT_NAME) end)` (L291–293)
  → expected GameObject; `placeOne` uses `ctx.root.transform` (L378).
- **H3 — `GameObject.new` is uncorroborated and failed live.** No other
  staged script calls `GameObject.new` (grep across 03/04/10/11: zero
  hits). builder.lua's own header (L50–52) lists it among the calls "the
  checked docs did NOT explicitly show". The live run returned nil here.
  Impact is bounded by design: the code's own fallback comment (L297) —
  "parenting is cosmetic; the build continues unparented". **This failure
  alone does not explain 0 placements.**

### instantiate (L300–308)

- `pcall(function() return GameObject.Instantiate(templateObj) end)`
  (L301–303). The result is handed to placeOne, which requires the
  GameObject surface (`obj.name`, `obj:SetActive` — a Transform has no
  `SetActive`, which is the usable discriminator in patch P2).
- **H4 — `GameObject.Instantiate` is uncorroborated and failed live.** No
  other staged script calls `GameObject.Instantiate` anywhere (grep across
  03/04/10/11: zero hits); no script in the codebase clones or creates an
  object at runtime at all — they all operate on pre-placed scene objects
  via `self.gameObject`. The live log's `could not clone template
  'WelcomeSign'` (placeOne's error branch) proves `templateObj ~= nil`
  for that entry — a template *was* located — and the clone call itself
  returned nil. Whether the binding's `Instantiate` rejects a GameObject
  argument, expects a Transform, or is absent under that name is exactly
  what the live probe must confirm; the codebase contains no second
  example to settle it.

### Destroy path (placeOne, L341–343)

- `pcall(function() GameObject.Destroy(existing) end)` — `existing` is a
  GameObject out of findExisting. Type-consistent as written.
  `GameObject.Destroy` is likewise uncorroborated elsewhere, but this path
  only runs under `CONFIG.FORCE_REBUILD` (L58, default `false`) — **not
  implicated** in the failed run.

### createPrimitiveFallback (L310–323)

- Guarded: returns nil unless `GameObject.CreatePrimitive` and
  `PrimitiveType.Cube` exist (L311–316); call at L318. Uncorroborated
  elsewhere, but **not reached** for WelcomeSign in the live run (the
  template branch was taken, per the clone error).

### BuildWorld context (L425–426) — the inactive-root hazard

- `templatesRoot = GameObject.Find(CONFIG.TEMPLATES_NAME)` (L425),
  `root = getOrCreateRoot()` (L426).
- **H5 — the design requires finding an INACTIVE object with
  GameObject.Find.** `BuilderTemplates` is kept inactive by design
  (BUILDER.md L35: "keep it **inactive**"; L153; builder.lua header
  L24–25). In Unity semantics `GameObject.Find` returns only *active*
  objects; if this binding follows Unity, `templatesRoot` is nil on every
  run, findTemplate degenerates to its `GameObject.Find` fallback — which
  likewise cannot see the inactive template children — and every entry
  falls through to the primitive fallback / MISSING TEMPLATE. The design's
  reliance on `Transform:Find` under the root (BUILDER.md L229–233) only
  works if the root itself is found first. Counter-evidence from the live
  run: a template *was* located for WelcomeSign (see H4), so at least one
  lookup path returned non-nil live. Which one is a probe question; no
  patch is drafted for H5 because the codebase contains no
  inactive-aware find idiom to substitute (see "not drafted", below).

### loadPlacements (L97–110) — the require path

- `local ok, mod = pcall(require, "Placements")` (L98); accepts
  `mod.placements` table or a bare array; otherwise falls back to
  `EMBEDDED_PLACEMENTS` with the exact log line seen live.
- The fallback firing means the require raised, or returned a non-table,
  or a table with neither `.placements` nor `[1]`. Section (c) shows the
  generated module's *shape* is not the problem.

### Next-in-line risk (not reached in the failed run)

- **H6 — `Vector3.new` form.** placeOne writes
  `obj.transform.position = Vector3.new(e.x, e.y, e.z)` (L372) and
  `obj.transform.localScale = Vector3.new(...)` (L375). The only other
  Vector3 *construction* in the codebase is TeleportDoor.lua:198:
  `player.character.transform.position = Vector3(dest.x, dest.y, dest.z)`
  — plain-call form, no `.new`. (`Vector3.Distance`, PokerStation.lua:154,
  corroborates Vector3 statics only.) The failed run never reached L372
  (it died at Instantiate), so this is the next unverified call in line
  once cloning works. `Quaternion.Euler` (L373) **is** corroborated:
  TeleportDoor.lua:212, `Quaternion.Euler(0, config.facingYawDeg, 0)`.

---

## Codebase idiom cross-check (what the working scripts actually do)

Quoted from the staged 03/04/10/11 scripts — the patterns written against
the Highrise docs (SCRIPTS.md, design-docs):

- **Object access:** scripts never create or clone objects. They work on
  the object they are attached to — `self.gameObject.name`
  (PokerStation.lua:54), `self.gameObject:GetComponent(TapHandler)`
  (PokerStation.lua:102) — or on a trigger's Collider:
  `other.gameObject:GetComponent(Character)` (PokerStation.lua:91).
- **Find:** the only `GameObject.Find` uses outside builder.lua are
  existence checks — `if GameObject.Find(myConfig.botAnchor) == nil then`
  (PokerStation.lua:134, BlackjackStation.lua:143).
- **Transform:Find:** used *nowhere* outside builder.lua.
- **Instantiate / GameObject.new / CreatePrimitive / Destroy:** used
  *nowhere* outside builder.lua.
- **require:** always a direct top-level call, never pcall-wrapped —
  `local Shared = require("CardStationShared")` (PokerStation.lua:30),
  `local Common = require("PartyGameCommon")` (StationPresence.lua:14,
  PartyGameChatHook.lua:24, RPSArena.lua:17). (builder.lua's pcall wrap is
  a deliberate deviation so a missing module degrades to the smoke list
  instead of killing the script — it is also what made the require failure
  *visible* in the log.)
- **Module shape:** two corroborated export styles, both yielding a table
  from require — explicit return (PartyGameCommon.lua:15 `local M = {}`,
  L90 `return M`) and globals export (CardStationShared.lua defines
  globals such as `SEAT_MAX_DISTANCE` and `CardStations_*` functions,
  consumed as `Shared.CardStations_GetConfig(...)`,
  PokerStation.lua:55). Placements' `return { placements = {...} }`
  matches the explicit-return style exactly. SCRIPTS.md L21/L105 confirm
  the pattern: a `--!Type(Module)` script exports via
  `require("ModuleName")`, and "name must match the `require(...)`".

---

## (b) Recommended minimal patches (probe-gated)

Apply in order; each patch names the probe observation that unlocks it.
Do not batch P5 into the same test run as P1/P2 — the probe would not be
able to attribute the fix.

### P1 — findTemplate / findExisting: a nil `.gameObject` must not swallow the fallback

*Unlocks on:* probe shows `Transform:Find` returns a child but
`child.gameObject` is nil (H1), **or** apply unconditionally — it is a
strict improvement with no behaviour change when `.gameObject` works.

builder.lua L247–250, change:

```lua
        if ok and child ~= nil then
            return child.gameObject
        end
```

to:

```lua
        if ok and child ~= nil and child.gameObject ~= nil then
            return child.gameObject
        end
```

Same change at findExisting L267–270 (`return child.gameObject` →
guard with `child.gameObject ~= nil`).

### P2 — instantiate: try the Transform form, normalize the result to a GameObject

*Unlocks on:* probe shows a template is located (templateObj ~= nil) but
`GameObject.Instantiate(templateObj)` returns nil (H4 — the exact live
symptom for WelcomeSign).

builder.lua L300–308, change:

```lua
local function instantiate(templateObj)
    local ok, obj = pcall(function()
        return GameObject.Instantiate(templateObj)
    end)
    if ok and obj ~= nil then
        return obj
    end
    return nil
end
```

to:

```lua
local function instantiate(templateObj)
    local ok, obj = pcall(function()
        return GameObject.Instantiate(templateObj)
    end)
    if ok and obj ~= nil then
        return obj
    end
    -- Fallback form: instantiate from the Transform, then normalize a
    -- Transform result back to its GameObject (placeOne requires the
    -- GameObject surface: obj.name / obj:SetActive).
    local ok2, obj2 = pcall(function()
        return GameObject.Instantiate(templateObj.transform)
    end)
    if ok2 and obj2 ~= nil then
        if obj2.SetActive == nil and obj2.gameObject ~= nil then
            return obj2.gameObject
        end
        return obj2
    end
    return nil
end
```

The discriminator is placeOne's own usage: a Transform has no
`SetActive`; a GameObject does.

### P3 — (alternative to P1, not both) findTemplate returns the Transform when `.gameObject` is the broken link

*Unlocks on:* probe shows `Transform:Find` works and `.gameObject` on its
result is nil, **and** `GameObject.Find` cannot see the inactive template
stock (H5 confirmed) — in that world P1 alone leaves every template
unfound, so findTemplate must hand the Transform through and let P2's
Instantiate(Transform) + normalization carry it.

builder.lua L249, change `return child.gameObject` to:

```lua
            return child.gameObject or child
```

⚠️ Only valid together with P2. Note the side effect: `findExisting`'s
`found == templateObj` comparison (L277) then compares a GameObject
against a Transform and never matches — acceptable in that probe world
(the `isUnderTemplates` check at L280 still excludes template stock),
but it is why P3 is the fallback branch, not the default.

### P4 — getOrCreateRoot: no patch drafted (accept the designed degradation for the first re-test)

*Probe outcome already known:* `GameObject.new("BuiltWorld")` returned
nil live (H3). No other creation call exists anywhere in the codebase to
substitute, and inventing one (e.g. a no-arg `GameObject.new()` variant)
would be speculation, not a code-reviewed fix. The builder already
degrades by design — root nil → warning logged, objects placed
unparented, positions unaffected (L294–297). Recommendation: re-test with
P1/P2 (+ section (c)) while BuiltWorld parenting is still broken; draft
the root fix only after the probe shows what creation call, if any, this
binding accepts.

### P5 — Vector3.new → Vector3(...) at the position/scale writes

*Unlocks on:* after P1/P2, probe shows placement now reaching L372 and
failing there (H6).

builder.lua L372, change:

```lua
    obj.transform.position = Vector3.new(e.x, e.y, e.z)
```

to the codebase-corroborated form (TeleportDoor.lua:198):

```lua
    obj.transform.position = Vector3(e.x, e.y, e.z)
```

and L375 likewise:

```lua
        obj.transform.localScale = Vector3(e.scale.x, e.scale.y, e.scale.z)
```

### Not drafted — H5 (inactive-root find)

If the probe confirms `GameObject.Find("BuilderTemplates")` returns nil
*because the root is inactive*, there is no evidenced in-codebase
alternative lookup to patch in. The fix then belongs to the scene/staging
side (how the root is presented to the builder), not to a guessed API
call. Recorded here so the probe result has a home; do not invent a
patch for it from this review.

---

## (c) Placements generation path — findings and fix

### The converter emits exactly the known-good shape

- `finisher-prep/convert_placements.py` (13,735 B) vs
  `repo/12-finisher/convert_placements.py` (13,822 B): `diff` shows
  **exactly one hunk**, at the write step. finisher-prep L331:
  `Path(args.out).write_text(module, encoding="utf-8")`; repo L331–333
  adds `out_path.parent.mkdir(parents=True, exist_ok=True)` before the
  identical `write_text`. The emitted module string is built identically
  in both (repo converter L292–299: `"--!Type(Module)"`, `"return {"`,
  `"    placements = {"`, …).
- Both known outputs match that shape and each other structurally:
  `finisher-prep/test-output/Placements.lua` (74,634 B) and
  `Placements-interior-wins.lua` (76,818 B) — both 213 lines, both 203
  entries (`grep -c 'name = "'` = 203), both opening `--!Type(Module)` /
  `return {` / `placements = {` and closing `}, }`. Both are valid
  instances of the shape `loadPlacements` accepts
  (`type(mod.placements) == "table"`).
- Yard vs interior-wins is a *content* difference only — duplicate
  resolution. `PokerTable_Main`: `x = 7.5` in Placements.lua (default:
  layout wins) vs `x = 207.5` in Placements-interior-wins.lua
  (`--interior-wins`). Both files are valid Lua table returns; neither is
  malformed.

### The on-box file differs in exactly one structural way: CRLF line endings

- On-box path: `ec2-setup/stage_project.ps1` L95 runs the **repo**
  converter **on Windows** —
  `python "12-finisher\convert_placements.py" . --interior-wins -o "staging\Placements.lua"`
  — and L113 copies the result to `staging\project\Assets\Scripts\Placements.lua`.
- Both converters write with Python `Path.write_text(module,
  encoding="utf-8")` and no `newline=` argument. With the default
  `newline=None`, Python text-mode writing translates `\n` to the
  platform line separator — `\r\n` on Windows. The local test outputs
  were generated on Linux (LF only).
- Byte arithmetic confirms it precisely: on-box file **77,031 B** −
  local interior-wins output **76,818 B** = **213** = exactly the file's
  line count (213). Every line gained one `\r`; nothing else differs.
  Content, entry count, coordinates (interior-wins, PokerTable_Main
  x=207.5), and module shape are identical to the locally verified
  output.

### Placements-side fix (evidence-supported)

1. **Immediate:** replace the on-box staged `Placements.lua` with the LF
   original — `finisher-prep/test-output/Placements-interior-wins.lua`
   (76,818 B) — byte-identical content without the CRs, then re-run the
   Play test. If the log then reads `placements source: Placements
   module (.placements table) (203 entries)`, the CRLF difference was
   the load failure and the matter is closed.
2. **Durable:** pin LF in the converter so Windows runs emit the same
   bytes as Linux runs. In `repo/12-finisher/convert_placements.py`
   L333 (and the finisher-prep copy, L331), change
   `write_text(module, encoding="utf-8")` to
   `write_text(module, encoding="utf-8", newline="\n")`.
3. **Honesty note:** CRLF is legal whitespace in stock Lua, and nothing
   in this repo proves Highrise's typed-Lua module loader rejects it.
   It is, however, the *only* structural difference between the file
   that failed to load and the verified-good output, and it costs one
   file copy to eliminate. If the LF file *still* falls back, the next
   suspect is not the file content but the in-project module name —
   SCRIPTS.md L105: the module's name "must match the
   `require("Placements")`" — i.e. verify in Studio that the script
   asset is named exactly `Placements` (staging copied it to
   `Assets\Scripts\Placements.lua`, stage_project.ps1 L113).

---

## (d) What NOT to change

- **Placements module shape, header, or entries.** `return { placements =
  {...} }` under `--!Type(Module)` is the corroborated module idiom
  (PartyGameCommon.lua L15/L90); both converter outputs are valid; the
  yard/interior-wins difference is intended duplicate resolution, not a
  defect.
- **loadPlacements' acceptance logic** (builder.lua L97–110). It already
  accepts both module shapes and logs precisely which path was taken —
  that logging is what separated the require failure from the clone
  failure in the live run.
- **The pcall armour** around engine calls (L246, L265, L291, L301, L341).
  It converted three separate failures into three separate log lines
  instead of one dead script. Patches above extend it; do not strip it.
- **normalize(), zone grouping, BuildWorld's totals** (L124–224,
  L397+). Not implicated: the embedded fallback list normalized and
  grouped correctly — the build reached the placement stage.
- **Quaternion.Euler** (L373). Corroborated verbatim by
  TeleportDoor.lua:212.
- **The destroy path / FORCE_REBUILD** (L58, L341–343). Default off; not
  implicated; type-consistent as written.
- **Template stocking or template names.** The live clone error proves
  the WelcomeSign template was *located*; the failure was the clone
  call, not the stock.
- **EMBEDDED_PLACEMENTS** (L68–73). The smoke list did its diagnostic
  job — it made the require failure independently visible from the real
  203-entry list.

---

## Probe → patch map (one-glance summary)

| Live probe observation | Then apply |
|---|---|
| `Transform:Find` child non-nil, `child.gameObject` nil | P1 (or P3 if GameObject.Find also can't see the inactive stock) |
| Template located, `GameObject.Instantiate(GameObject)` nil | P2 |
| `GameObject.Find("BuilderTemplates")` nil (inactive root) | No code patch drafted — scene/staging-side fix (H5) |
| `GameObject.new("BuiltWorld")` nil | Nothing yet — designed degradation; revisit after clone works (P4) |
| Placement reaches position write and fails | P5 |
| LF Placements.lua swapped in | Log line should read `Placements module (.placements table) (203 entries)`; if fallback persists, check the in-Studio asset name is exactly `Placements` |
